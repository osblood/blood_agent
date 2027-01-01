#!/usr/bin/env python3
"""Writes the api.blood of models, office and messenger: only the calls we make to hero_router, blood_office and blood_communicator, from what
`oschema` makes of their schemas in the checkouts beside this one. `make clients` runs it. A call or a type that is gone stops it."""
import json, re, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CODE = HERE.parent
OSCHEMA = CODE / "blood_oschema/target/bin/oschema"
CLIENTS = {
    "models": ("hero_router/services/hero_router/oschemas", "hero_router", {
        "aimodels": ["ai_chat", "ai_role_list", "ai_web_search", "ai_web_fetch"],
    }),
    "keys": ("hero_router/services/hero_router/oschemas", "hero_router", {"secrets": ["secret_get_by_key"]}),
    "office": ("blood_office/services/blood_office/oschemas", "blood_office", {
        "document": ["document_open", "document_list", "document_outline", "document_markdown", "document_find", "document_create", "document_save"],
    }),
    "messenger": ("blood_communicator/services/blood_communicator/oschemas", "blood_communicator", {
        "contacts": ["contact_search", "contact_get"],
        "messages": ["conversation_inbox", "conversation_get", "message_thread", "message_send"],
        "mail": ["mail_box", "mail_thread", "mail_get", "mail_draft_save", "mail_send"],
    }),
    "reflex": ("hero_reflex/services/hero_reflex/oschemas", "hero_reflex", {
        "schedule": ["schedule_save", "schedule_remove"],
        "define": ["flow_convert", "flow_import"],
        "run": ["run_flow", "run_find", "run_inspect", "run_cancel"],
    }),
}
# Calls that a model may ask for, when a right names them. Their description and JSON schema go in the program too.
TOOLS = ["ai_web_search", "ai_web_fetch", "document_open", "document_list", "document_outline", "document_markdown", "document_find", "document_create", "document_save",
         "contact_search", "conversation_inbox", "message_thread", "message_send", "mail_box", "mail_thread", "mail_draft_save", "mail_send"]
# A live stream: only its id is needed.
STREAMS = {"models": ("aimodels", "ai_chat_follow")}


def flat(schema, types, depth=0):
    """A schema that stands alone: a model gets no `$ref`."""
    if depth > 8: sys.exit("clients: a type is nested too deep for a tool")
    if "$ref" in schema: return flat(types[schema["$ref"].rsplit("/", 1)[1]], types, depth + 1)
    out = {k: v for k, v in schema.items() if not k.startswith("x-") and k not in ("title", "format", "properties", "items", "additionalProperties")}
    if "properties" in schema: out["properties"] = {k: flat(v, types, depth + 1) for k, v in schema["properties"].items()}
    if "items" in schema: out["items"] = flat(schema["items"], types, depth + 1)
    if isinstance(schema.get("additionalProperties"), dict): out["additionalProperties"] = flat(schema["additionalProperties"], types, depth + 1)
    return out


def quoted(text): return '"' + text.replace("\\", "\\\\").replace('"', '\\"').replace("$", "$$").replace("\n", "\\n") + '"'


def tools_of(schemas, service, domains):
    docs = json.loads(subprocess.run([OSCHEMA, "docs", CODE / schemas, service], check=True, capture_output=True, text=True).stdout)
    for domain, calls in domains.items():
        types = docs[domain].get("components", {}).get("schemas", {})
        for m in docs[domain]["methods"]:
            if m["name"] not in calls or m["name"] not in TOOLS: continue
            shape = {"type": "object", "properties": {p["name"]: flat(p["schema"], types) for p in m["params"]}, "required": [p["name"] for p in m["params"] if p.get("required")]}
            yield f"{service}.{domain}.{m['name']}", m.get("description", ""), json.dumps(shape, ensure_ascii=False, separators=(",", ":"))


def main():
    for package, (schemas, service, domains) in CLIENTS.items():
        made = HERE / "target/clients" / package
        shutil.rmtree(made, ignore_errors=True)
        made.mkdir(parents=True)
        subprocess.run([OSCHEMA, "gen", CODE / schemas, service, made, package], check=True, stdout=subprocess.DEVNULL)
        text = {f.name[:-len("_api.blood")]: f.read_text() for f in (made / "gen").glob("*_api.blood")}
        known = {(d, m[3]): m[0] for d, t in text.items()
                 for m in re.finditer(r"((?:^///.*\n|^@.*\n)*)^pub (struct|enum) (\w+) \{\n(?:.*\n)*?^\}\n", t, re.M)}
        types, traits, ids = {}, [], []
        for domain, calls in domains.items():
            body = text[domain][text[domain].index("pub service "):]
            lines, asked = [], []
            for call in calls:
                m = re.search(rf"(    @rpcbin\.Op\(.*\n)?    fn {call}\(.*\n", body)
                if not m: sys.exit(f"clients: {service}.{domain} has no {call} any more")
                lines.append(m[0])
                asked.append((domain, m[0].split(f"fn {call}")[1]))
                ids.append((domain, call, re.search(rf"^// ([0-9a-f]+) {call}$", text[domain], re.M)[1]))
            while asked:
                d, said = asked.pop()
                for other, name in re.findall(rf"(?:{package}\.(\w+)\.)?\b([A-Z]\w+)", re.sub(r"^\s*///.*$", "", said, flags=re.M)):
                    key = (other or d, name)
                    if key in known and key not in types:
                        types[key] = known[key]
                        asked.append((key[0], known[key]))
            traits.append(f'@derive(rpcbin.Api)\n@rpcbin.Api(domain: "{domain}")\npub shareable service {domain.capitalize()}Calls {{\n{"".join(lines)}}}\n')
        if package in STREAMS:
            domain, call = STREAMS[package]
            ids.append((domain, call, re.search(rf"^// ([0-9a-f]+) {call}$", text[domain], re.M)[1]))
        names = [n for _, n in types]
        twice = {n for n in names if names.count(n) > 1}
        if twice: sys.exit(f"clients: two domains of {service} have a type {twice}")
        out = [f"/// The calls to {service} that we make. Written by `scripts/clients.py`. Do not edit: it is written again.", f"namespace {package}", ""]
        for key in sorted(types):
            t = re.sub(rf"\b{package}\.\w+\.(?=[A-Z])", "", types[key])
            # They are only sent, never stored.
            t = re.sub(r"store\.Obin, |, store\.Obin\b", "", re.sub(r"@store\.Obin\([^)]*\) ?", "", t))
            # Only flags in it: then the linter wants it to say that it copies.
            if re.search(r"pub struct \w+ \{(\s*(///.*|pub \w+: (bool|[uif]\d+)( = [\w.]+)?,))+\s*\}", t) and "Copy" not in t: t = t.replace("@derive(", "@derive(std.Copy, ", 1)
            out.append(t)
        out += [re.sub(rf"\b{package}\.\w+\.(?=[A-Z])", "", t) for t in traits]
        out.append(f"/// What each call is known by at a service named `{service}`: a test holds ours against it.")
        out.append(f"pub const IDS: [(str, str, str); {len(ids)}] = [" + ", ".join(f'("{a}", "{b}", "{c}")' for a, b, c in ids) + "]")
        out.append("\n/// What a model is told of the calls that it may ask for: the method, what it does, and the JSON schema of its arguments.")
        told = list(tools_of(schemas, service, domains))
        out.append(f"pub const TOOLS: [(str, str, str); {len(told)}] = [\n" + "".join(f"    ({quoted(a)}, {quoted(b)}, {quoted(c)}),\n" for a, b, c in told) + "]")
        (HERE / package / "api.blood").write_text("\n".join(out) + "\n")
        print(f"{package}/api.blood: {len(ids)} calls, {len(types)} types")


main()
