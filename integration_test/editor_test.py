#!/usr/bin/env python3
"""An editor for a test: it speaks ACP with the installed hagent, in a small repository with a bug.

   editor_test.py BINARY REPOSITORY. Prints what it saw; stops with 1 when something is wrong."""
import json, os, queue, subprocess, sys, threading, time

binary, repo = sys.argv[1], sys.argv[2]
p = subprocess.Popen([binary, "acp"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
came = queue.Queue()
threading.Thread(target=lambda: [came.put(json.loads(l)) for l in p.stdout] and None, daemon=True).start()
number, updates, asked = 0, [], []


def fail(why):
    p.kill()
    sys.exit(f"WRONG: {why}\n{json.dumps(updates[-6:])[:3000]}")


def send(m):
    p.stdin.write(json.dumps({"jsonrpc": "2.0", **m}) + "\n")


def call(method, params, say="yes", seconds=150):
    global number
    number += 1
    mine, until = number, time.time() + seconds
    send({"id": mine, "method": method, "params": params})
    while time.time() < until:
        try:
            m = came.get(timeout=1)
        except queue.Empty:
            continue
        if m.get("method") == "session/update":
            updates.append(m["params"]["update"])
        elif m.get("method") == "session/request_permission":
            asked.append(m["params"])
            send({"id": m["id"], "result": {"outcome": {"outcome": "selected", "optionId": say}}})
        elif m.get("id") == mine:
            return m
    fail(f"no answer to {method}")


def kinds():
    return [u["sessionUpdate"] for u in updates]


def read(path):
    return open(os.path.join(repo, path)).read()


got = call("initialize", {"protocolVersion": 1, "clientCapabilities": {}})["result"]
if got["protocolVersion"] != 1 or not got["agentCapabilities"]["loadSession"]:
    fail(got)
if "error" not in call("session/new", {"cwd": "/etc", "mcpServers": []}):
    fail("/etc was opened as a folder to work in")
new = call("session/new", {"cwd": repo, "mcpServers": []})["result"]
session = new["sessionId"]
if new["modes"]["currentModeId"] != "work":
    fail(new)
if "error" not in call("nonsense", {}):
    fail("a method that is not there")

models = new["models"]
if models["currentModelId"] not in [m["modelId"] for m in models["availableModels"]] or "error" not in call("session/set_model", {"sessionId": session, "modelId": "test_nothing"}):
    fail(models)
call("session/set_model", {"sessionId": session, "modelId": "haiku"})
if call("session/prompt", {"sessionId": session, "prompt": [{"type": "text", "text": "Say only the word pear."}]}).get("result", {}).get("stopReason") != "end_turn":
    fail("no answer with another model")
steps = subprocess.run([sys.argv[1], "tasks"], capture_output=True, text=True).stdout.split(" ")[0]
if "haiku" not in subprocess.run([sys.argv[1], "steps", steps], capture_output=True, text=True).stdout:
    fail("the chosen model was not used")
call("session/set_model", {"sessionId": session, "modelId": models["currentModelId"]})
updates.clear()
print("  another model answered, and then its own again")

r = call("session/prompt", {"sessionId": session, "prompt": [{"type": "text", "text": "sh test.sh fails. Find the mistake in add.sh, fix it, and run the test again. Answer in one line."}]})
if r.get("result", {}).get("stopReason") != "end_turn":
    fail(r)
if subprocess.run(["sh", "test.sh"], cwd=repo, capture_output=True).returncode != 0:
    fail("the test is still bad: " + read("add.sh"))
diffs = [c for u in updates if u["sessionUpdate"] == "tool_call" for c in u["content"] if c["type"] == "diff"]
if not diffs or "agent_message_chunk" not in kinds():
    fail("no diff or no text came")
print("  it fixed the mistake in", sum(k == "tool_call" for k in kinds()), "steps")

call("session/set_mode", {"sessionId": session, "modeId": "ask"})
call("session/prompt", {"sessionId": session, "prompt": [{"type": "text", "text": "Create the file note.txt with the one word hello, with write_file. Try only once."}]}, say="no")
if not asked or os.path.exists(os.path.join(repo, "note.txt")):
    fail("it did not ask, or did it after a no")
print("  it asked first, and a no is a no")

number += 1
call("session/set_mode", {"sessionId": session, "modeId": "work"})
threading.Timer(9, lambda: send({"method": "session/cancel", "params": {"sessionId": session}})).start()
r = call("session/prompt", {"sessionId": session, "prompt": [{"type": "text", "text": "Run exactly this command and wait for it: sleep 6666"}]}, seconds=60)
if r["result"]["stopReason"] != "cancelled":
    fail(r)
time.sleep(1.5)
if subprocess.run(["pgrep", "-x", "-f", "sleep 6666"], capture_output=True).returncode == 0:
    fail("the command still runs after a stop")
print("  stopped, and nothing runs any more")

updates.clear()
call("session/load", {"sessionId": session, "cwd": repo, "mcpServers": []})
if "user_message_chunk" not in kinds():
    fail("what was said before did not come back")
p.stdin.close()
if p.wait(timeout=10) != 0:
    fail("it did not end well when the editor went")
