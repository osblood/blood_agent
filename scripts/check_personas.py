#!/usr/bin/env python3
"""Checks examples/personas against the type Profile of our own schema, and against its flows.

- persona.otoml has every field of the type and no other one
- each procedure and file source is there
- each method that the flow of a skill calls is covered by a right (blood_agent itself is not a right)
- each method of a right is known to hero_router, when it runs
"""
import json, re, socket, sys, tomllib
from fnmatch import fnmatchcase
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_flows import REPO, SOCK, contract

ROUTER = SOCK.parent.parent / "hero_router/rpc.sock"


def fits(value, schema, types, where, out):
    if "$ref" in schema:
        schema = types[schema["$ref"].rsplit("/", 1)[1]]
    if "enum" in schema:
        if value not in schema["enum"]:
            out.append(f"{where}: {value!r} is not one of {schema['enum']}")
        return
    kind = schema.get("type")
    good = {"string": str, "integer": int, "number": (int, float), "boolean": bool, "array": list, "object": dict}[kind]
    if not isinstance(value, good) or (kind != "boolean" and isinstance(value, bool)):
        out.append(f"{where}: must be {kind}")
    elif kind == "array":
        if len(value) < schema.get("minItems", 0):
            out.append(f"{where}: too few")
        for i, x in enumerate(value):
            fits(x, schema["items"], types, f"{where}[{i}]", out)
    elif kind == "object" and "properties" in schema:
        for name in value.keys() - schema["properties"].keys():
            out.append(f"{where}.{name}: unknown field")
        for name, s in schema["properties"].items():
            if name in value:
                fits(value[name], s, types, f"{where}.{name}", out)
            elif name in schema.get("required", []):
                out.append(f"{where}.{name}: missing")


def known(service, domain):
    s = socket.socket(socket.AF_UNIX)
    s.settimeout(20)
    s.connect(str(ROUTER))
    s.sendall(f"GET /local/{service}/hflow/{domain}/interface.hflow HTTP/1.0\r\nHost: local\r\n\r\n".encode())
    data = b""
    while part := s.recv(65536):
        data += part
    return data.decode(errors="replace")


def main():
    types = contract()["persona"]["components"]["schemas"]
    bad = 0
    for f in sorted((REPO / "examples/personas").glob("*/persona.otoml")):
        head, _, body = f.read_text().partition("\n")
        out, notes = [], []
        if head.strip() != "O:":
            out.append("the first line must be O:")
        p = tomllib.loads(body)
        fits(p, types["Profile"], types, "profile", out)
        if p["name"] != f.parent.name:
            out.append("name is not the folder")
        if p["model"]["judge"] == p["model"]["work"]:
            out.append("model.judge is the same as model.work")
        rights = [r["method"] for r in p["rights"]]
        files = [s["procedure"] for s in p["skills"] if s["procedure"]] + [s["location"] for s in p.get("sources", []) if s["kind"] == "file"]
        out += [f"{x}: no such file" for x in files + ["instructions.md"] if not (f.parent / x).is_file()]
        for s in p["skills"]:
            if s["flow"].startswith("blood_agent/flows/"):
                name = s["flow"].rsplit("/", 1)[1]
                text = (REPO / f"services/blood_agent/flows/{name}/{name}.hflow").read_text()
                for m in sorted(set(re.findall(r"= ([a-z_0-9]+\.[a-z_0-9]+\.[a-z_0-9]+)\(", text))):
                    if not m.startswith("blood_agent.") and not any(fnmatchcase(m, r) for r in rights):
                        out.append(f"the flow {name} calls {m}, and there is no right for it")
        for r in rights:
            service, domain, _ = r.split(".")
            if f"{r}(" not in known(service, domain):
                notes.append(f"{r}: not known to hero_router now")
        print(f"{f.parent.name}: {'NOT GOOD' if out else 'good'}")
        for x in out + notes:
            print("  " + x)
        bad += bool(out)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
