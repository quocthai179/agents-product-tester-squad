#!/usr/bin/env python3
"""Install the plugin into a throwaway CODEX_HOME and check that Codex loads every skill.

Needs the `codex` CLI; no sign-in and no model calls.
"""
import json
import os
import pathlib
import subprocess
import sys
import tempfile
import threading

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLUGIN = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())["name"]
MARKET = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())["name"]

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as home:
    env = {**os.environ, "CODEX_HOME": home}
    for args in (["marketplace", "add", str(ROOT)], ["add", f"{PLUGIN}@{MARKET}"]):
        r = subprocess.run(["codex", "plugin", *args], env=env, capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"codex plugin {args[0]} failed:\n{r.stdout}{r.stderr}")

    server = subprocess.Popen(["codex", "app-server"], env=env, text=True,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    timer = threading.Timer(60, server.kill)
    timer.start()
    for msg in (
        {"id": 0, "method": "initialize", "params": {"clientInfo": {"name": "smoke", "version": "1"}}},
        {"method": "initialized"},
        {"id": 1, "method": "skills/list", "params": {"cwds": [home]}},
    ):
        server.stdin.write(json.dumps(msg) + "\n")
    server.stdin.flush()
    reply = next((m for m in map(json.loads, server.stdout) if m.get("id") == 1), None)
    timer.cancel()
    server.kill()
    server.wait()

    if not reply or "result" not in reply:
        sys.exit(f"skills/list failed: {reply}")
    data = reply["result"]["data"]
    problems = [e for d in data for e in d.get("errors", [])]
    found = {s["name"]: pathlib.Path(s["path"]) for d in data for s in d["skills"]}
    for path in (ROOT / "skills").glob("*/SKILL.md"):
        name = f"{PLUGIN}:{path.parent.name}"
        if name not in found:
            problems.append(f"not loaded: {name}")
        elif not (found[name].parent / "../tester-playbook/references/running-roles.md").exists():
            problems.append(f"role guide not reachable from {found[name]}")
    if problems:
        sys.exit(f"Codex problems: {problems}")
    print(f"ok: Codex loaded {sum(n.startswith(PLUGIN + ':') for n in found)} skills")
