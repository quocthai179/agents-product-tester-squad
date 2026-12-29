---
name: test-report
description: Generate a test summary / daily status / feedback synthesis report from the .qa workspace. Use when the user asks for a test summary, testing status or feedback synthesis. Also - báo cáo test.
argument-hint: '<"summary" | "status" | "feedback <source>">, optional scope/version'
---

# test-report

Produce the test report the user asked for. The request is in the skill arguments or the user's message. If it is missing, default to `summary` of the whole workspace.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

Launch `test-reporter` with the requested report type (default: `summary`) and scope:

- `summary` — consolidate `.qa/` runs, sessions, specialist reports and bugs for the scope into `.qa/reports/<date>-summary-<slug>.md`, with metrics, coverage, open defects, residual risks, exit-criteria check and a GO / GO WITH RISKS / NO-GO recommendation.
- `status` — daily status (≤ 15 lines) into `.qa/reports/<date>-status.md`.
- `feedback <source>` — synthesise UAT/beta/app-store/support feedback from the given files or text into themes, frequency and actionable findings; send suspected bugs to `bug-triager` afterwards.

If `.qa/` is empty or missing, tell the user there is nothing to report yet and suggest the `test-feature` skill or the `regression` skill. Show the recommendation/headline first, then key numbers.
