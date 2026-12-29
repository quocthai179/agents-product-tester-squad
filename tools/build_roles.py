#!/usr/bin/env python3
"""Generate the non-Claude copies of the squad agents from agents/*.md.

agents/<name>.md is the single source. Outputs:
- skills/tester-playbook/references/roles/<name>.md   role instructions shipped inside a skill
- codex/agents/tester-squad-<name>.toml               optional Codex custom agents

Usage: python3 tools/build_roles.py [--check]
--check writes nothing and exits 1 if the generated files are out of date.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ROLES = ROOT / "skills/tester-playbook/references/roles"
CODEX = ROOT / "codex/agents"


def toml_string(text):
    # JSON strings are valid TOML basic strings, except that TOML also requires DEL to be escaped.
    return json.dumps(text, ensure_ascii=False).replace("\x7f", "\\u007f")


def build():
    out = {}
    for path in sorted((ROOT / "agents").glob("*.md")):
        m = re.match(r"^---\n(.*?)\n---\n+(.*)$", path.read_text(encoding="utf-8"), re.S)
        if not m:
            sys.exit(f"{path.relative_to(ROOT)}: missing frontmatter")
        description = re.search(r"^description: *(.+)$", m.group(1), re.M).group(1).strip()
        body = m.group(2)
        name = path.stem
        source = f"Generated from agents/{name}.md by tools/build_roles.py. Do not edit."
        out[ROLES / f"{name}.md"] = f"<!-- {source} -->\n\n{body}"
        if "'''" in body:
            sys.exit(f"{path.relative_to(ROOT)}: ''' is not supported (TOML literal string)")
        out[CODEX / f"tester-squad-{name}.toml"] = (
            f"# {source}\n"
            f"name = {toml_string('tester-squad-' + name)}\n"
            f"description = {toml_string(description)}\n"
            f"developer_instructions = '''\n{body.rstrip()}\n'''\n"
        )
    return out


def main():
    check = "--check" in sys.argv[1:]
    wanted = build()
    existing = set(ROLES.glob("*.md")) | set(CODEX.glob("*.toml"))
    stale = [p for p, text in wanted.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
    extra = sorted(existing - set(wanted))
    if check:
        for p in stale + extra:
            print(f"ERROR: {p.relative_to(ROOT)} is out of date; run python3 tools/build_roles.py")
        sys.exit(1 if stale or extra else 0)
    for p in stale:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(wanted[p], encoding="utf-8")
    for p in extra:
        p.unlink()
    print(f"{len(wanted)} generated files, {len(stale)} updated, {len(extra)} removed")


if __name__ == "__main__":
    main()
