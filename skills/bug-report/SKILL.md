---
name: bug-report
description: Reproduce, isolate and write a high-quality bug report (optionally file it to the tracker). Use when the user describes a bug and wants it reproduced and written up. Also - viết bug report, báo lỗi.
argument-hint: '<bug description, screenshot/log paths, where it happens; add "file it" to create a ticket>'
---

# bug-report

Turn the problem the user described into a high-quality bug report. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

1. Launch `bug-triager` with the full description verbatim, any attached screenshot/log paths, the product URL or start command, and test accounts if known. Ask it to: check `.qa/BUGS.md` for duplicates, reproduce and isolate minimal steps, collect evidence, classify severity/priority/type, and write `.qa/bugs/BUG-<NNN>-<slug>.md` plus a register row.
2. Only if the user explicitly asked to file/create a ticket, tell the triager which tracker to use (GitHub Issues, Jira, YouTrack, Linear — whichever tool is available) and to redact secrets/personal data first. Otherwise do not file anything externally.
3. Show the user the final report (title, severity/priority, steps, expected/actual, evidence) and its status (confirmed / cannot-reproduce / needs-info / duplicate).
