---
name: test-plan
description: Test planning pipeline — requirements analysis & risk → test strategy/plan → test cases with traceability. Use when the user asks for a test plan or test cases for a feature, epic or release. Also - lập test plan, viết test case.
argument-hint: '<feature / epic / release and where its requirements are>'
---

# test-plan

Create the test plan and test cases for the feature, epic or release the user named. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

Derive a short kebab-case `<slug>` and use it for all artifact paths. Each agent starts cold — include the product description, how to reach it, and the requirement sources in every brief.

1. **Analysis & plan** — `test-analyst`: write `.qa/analysis/<slug>.md` (requirement review, test conditions, risks) and `.qa/plans/<slug>.md` (scope, out of scope, test types per risk, environments/browsers/devices, test data, entry/exit criteria, roles). If it raises questions that change scope, ask the user before continuing; otherwise proceed on its stated assumptions.
2. **Test design** — `test-designer`: write `.qa/cases/<slug>.md` with techniques per condition, test data, P1–P3 priorities, `smoke`/`regression`/`automation-candidate` tags and a traceability matrix; optionally a CSV export for a test management tool.
3. **Summarise** for the user: scope, number of cases by priority and type, coverage gaps, open questions, and the suggested next step (the `test-feature` skill or the `automate` skill).
