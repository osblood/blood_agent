#!/usr/bin/env python3
"""Checks the flows of blood_agent with the running hero_reflex. Nothing is stored or started.

Most methods that they call are not made yet, so nothing can be run. Each call to blood_agent is replaced
by a sub-flow with exactly the types of our own schema (from `oschema docs`). All other calls are
checked against the services that run on this Hero.
"""
import json, os, re, socket, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CODE = REPO.parent
SOCK = Path(os.environ.get("PATH_SOCKETS", Path.home() / "hero/var/sockets")) / "local/hero_router/rpc.sock"  # hero_reflex speaks binary only: hero_router translates
RESERVED = {"flow", "input", "output", "branch", "join", "each", "loop", "validate"}
CALL = re.compile(r"\bblood_agent\.([a-z_]+)\.([a-z_0-9]+)\(")


def contract():
    tool = CODE / "blood_oschema/target/bin/oschema"
    out = subprocess.run([tool, "docs", REPO / "services/blood_agent/oschemas", "blood_agent"], check=True, capture_output=True, text=True)
    return json.loads(out.stdout)


def hflow_type(schema, types, depth=0):
    if depth > 8:
        raise SystemExit("a type is nested too deep for a stand-in")
    if "$ref" in schema:
        return hflow_type(types[schema["$ref"].rsplit("/", 1)[1]], types, depth + 1)
    if "enum" in schema:
        return " | ".join(f"'{x}'" for x in schema["enum"])
    kind = schema.get("type")
    if schema.get("format") == "otime":
        return "int"
    if kind == "array":
        inner = hflow_type(schema["items"], types, depth + 1)
        return f"[({inner})]" if " | " in inner and not inner.startswith("{") else f"[{inner}]"
    if kind == "object" and "properties" in schema:
        need = schema.get("required", [])
        return "{" + ", ".join(f"{n}{'' if n in need else '?'}: {hflow_type(s, types, depth + 1)}" for n, s in schema["properties"].items()) + "}"
    if kind == "object":
        return "{string: " + hflow_type(schema["additionalProperties"], types, depth + 1) + "}"
    if kind == "integer":
        return {"uint32": "u32", "uint64": "u64", "int32": "i32"}.get(schema.get("format"), "int")
    return {"string": "string", "number": "number", "boolean": "bool"}[kind]


def stand_in(domain, method, docs):
    doc = docs[domain]
    types = doc["components"]["schemas"]
    found = next((m for m in doc["methods"] if m["name"] == method), None)
    if not found:
        raise SystemExit(f"no method blood_agent.{domain}.{method} in the schema")
    lines = [f"flow stand_in_{domain}_{method}"]
    for p in found["params"]:
        lines.append(f"input {p['name']}: {hflow_type(p['schema'], types)}")
    result = hflow_type(found["result"]["schema"], types)
    record = found["result"]["schema"]
    record = types[record["$ref"].rsplit("/", 1)[1]]
    lines += ["seen = " + " + ".join(f"string(size([{p['name']}]))" for p in found["params"]), f"out = validate seen as {result}"]
    for name in record["properties"]:
        if name in RESERVED:
            continue
        lines.append(f"output {name} = out.{name}" if name in record.get("required", []) else f"output {name} = out.?{name}")
    return "\n".join(lines) + "\n"


def ask(content):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "check_document", "params": {"req": {"format": "hflow", "content": content, "save": False, "store": False}}}).encode()
    s = socket.socket(socket.AF_UNIX)
    s.settimeout(60)
    s.connect(str(SOCK))
    s.sendall(b"POST /local/hero_reflex/api/check/rpc HTTP/1.1\r\nHost: local\r\nConnection: close\r\nContent-Type: application/json\r\nContent-Length: %d\r\n\r\n" % len(body) + body)
    data = b""
    while part := s.recv(65536):
        data += part
    head, _, rest = data.partition(b"\r\n\r\n")
    if b"chunked" in head.lower():
        out = b""
        while rest:
            size, _, rest = rest.partition(b"\r\n")
            n = int(size, 16)
            if not n:
                break
            out, rest = out + rest[:n], rest[n + 2:]
        rest = out
    return json.loads(rest)


def main():
    docs, bad = contract(), 0
    for f in sorted((REPO / "services/blood_agent/flows").glob("*/*.hflow")):
        text = f.read_text()
        used = sorted(set(CALL.findall(text)))
        lines = len(text.splitlines())
        text = CALL.sub(r"stand_in_\1_\2(", text).rstrip() + "\n\n" + "\n".join(stand_in(d, m, docs) for d, m in used)
        answer = ask(text)
        if "error" in answer:
            print(f"{f.stem}: {answer['error']}")
            bad += 1
            continue
        r = answer["result"]
        shown = [d for d in r["diagnostics"] if d["severity"] != "info" and not (d.get("line") or 0) > lines]
        hidden = [d for d in r["diagnostics"] if d["severity"] == "error" and d not in shown]
        print(f"{f.stem}: {'good' if r['valid'] else 'NOT VALID'}, {len(used)} calls to blood_agent")
        for d in shown + hidden:
            print(f"  {d['severity']} {d['code']} line {d.get('line')} {d.get('step', '')}: {d['message'][:300]}")
        bad += not r["valid"]
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
