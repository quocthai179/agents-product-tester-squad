#!/usr/bin/env python3
"""Consistency checks for the tester-squad plugin.

- plugin.json / marketplace.json are valid and agree on name and version
- every agent has frontmatter with name (matching the file name), description and a known model
- every skill has name (matching its folder) and description
- every `tester-squad:<x>` reference in agents/skills points to an existing agent or skill
- workflow skills stay portable: no Claude-only `$ARGUMENTS`, a pointer to running-roles.md, and
  every squad agent name they use exists
- generated role files and Codex agents match agents/*.md
- every agent ends with the shared squad protocol (Handoff block)
Exit code 1 on any problem.
"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []


def frontmatter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{path.relative_to(ROOT)}: missing frontmatter")
        return {}, text
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, _, v = line.partition(":")
            data[k.strip()] = v.strip()
    return data, text


plugin = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
name = plugin["name"]
entry = next((p for p in market["plugins"] if p["name"] == name), None)
if not entry:
    errors.append("marketplace.json does not list the plugin")
elif entry.get("version") != plugin.get("version"):
    errors.append(f"version mismatch: plugin.json {plugin.get('version')} vs marketplace.json {entry.get('version')}")

agents = {p.stem: p for p in sorted((ROOT / "agents").glob("*.md"))}
skills = {p.parent.name: p for p in sorted((ROOT / "skills").glob("*/SKILL.md"))}

for stem, path in agents.items():
    fm, text = frontmatter(path)
    if fm.get("name") != stem:
        errors.append(f"agents/{stem}.md: name {fm.get('name')!r} != file name")
    if len(fm.get("description", "")) < 40:
        errors.append(f"agents/{stem}.md: description missing or too short")
    if fm.get("model") not in {"inherit", "sonnet", "opus", "haiku"}:
        errors.append(f"agents/{stem}.md: unexpected model {fm.get('model')!r}")
    if "### Handoff" not in text or "## Squad protocol" not in text:
        errors.append(f"agents/{stem}.md: missing squad protocol / Handoff block")

if any((ROOT / "commands").glob("*.md")):
    errors.append("commands/ is Claude-only; add workflows as skills/<name>/SKILL.md instead")

workflows = 0
for folder, path in skills.items():
    fm, text = frontmatter(path)
    if "$ARGUMENTS" in text:
        errors.append(f"skills/{folder}/SKILL.md: $ARGUMENTS only works in Claude Code")
    if "argument-hint" in fm:  # workflow skill
        workflows += 1
        if "../tester-playbook/references/running-roles.md" not in text:
            errors.append(f"skills/{folder}/SKILL.md: missing pointer to running-roles.md")
        for used in re.findall(r"`([a-z-]+-(?:tester|analyst|designer|engineer|triager|reporter|lead))`", text):
            if used not in agents:
                errors.append(f"skills/{folder}/SKILL.md: unknown agent {used}")
    if fm.get("name") != folder:
        errors.append(f"skills/{folder}/SKILL.md: name {fm.get('name')!r} != folder")
    if len(fm.get("description", "")) < 40:
        errors.append(f"skills/{folder}/SKILL.md: description missing or too short")

ref = re.compile(rf"(?<![\w-]){re.escape(name)}:([a-z0-9-]+)")
if not (ROOT / "skills/tester-playbook/references/running-roles.md").exists():
    errors.append("skills/tester-playbook/references/running-roles.md is missing")
if subprocess.run([sys.executable, str(ROOT / "tools/build_roles.py"), "--check"]).returncode:
    errors.append("generated role files are out of date")

files = list(agents.values()) + list(skills.values()) + [ROOT / "README.md"]
for path in files:
    for m in ref.finditer(path.read_text(encoding="utf-8")):
        target = m.group(1)
        if target not in agents and target not in skills:
            errors.append(f"{path.relative_to(ROOT)}: unknown reference {name}:{target}")

print(f"{len(agents)} agents, {len(skills)} skills ({workflows} workflows)")
if errors:
    print("\n".join(f"ERROR: {e}" for e in errors))
    sys.exit(1)
print("OK")
