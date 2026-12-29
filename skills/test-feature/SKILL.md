---
name: test-feature
description: Full feature testing pipeline — analysis → test design → execution (functional ∥ exploratory ∥ API ∥ UX/a11y) → bug triage → summary report. Use when the user asks to test a feature end to end. Also - test tính năng, kiểm thử chức năng từ đầu đến cuối.
argument-hint: '<feature, how to reach it (URL/start command), requirement sources>'
---

# test-feature

Test the feature the user named end to end with the tester-squad. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

Derive a short kebab-case `<slug>`. Each agent starts cold, so every brief must include: what the feature is, how to reach/run the product (URL or start command), test accounts, requirement sources, the upstream `.qa/` artifacts to read, environment constraints (never production unless the user said so), and the deliverable path.

1. **Setup check** — confirm the product is reachable (open the URL or start it locally). If it is not, stop and ask the user how to access it.
2. **Analysis** — `test-analyst` → `.qa/analysis/<slug>.md` (conditions + risks). Skip for very small changes and say so.
3. **Design** — `test-designer` → `.qa/cases/<slug>.md` (+ `.steps.json` files for web UI cases where useful).
4. **Execute in parallel** (only the relevant ones; give each a distinct scope):
   - `functional-tester` — run the designed cases → `.qa/runs/<date>-<slug>.md`
   - `exploratory-tester` — 1–2 charters on the highest-risk areas → `.qa/sessions/<date>-<slug>.md`
   - `api-tester` — if the feature has API endpoints → `.qa/runs/<date>-api-<slug>.md`
   - `ux-accessibility-tester` — if the feature has UI → `.qa/reports/<date>-ux-a11y-<slug>.md`
   - `nonfunctional-tester` — only if performance/security/reliability is in scope or high-risk
5. **Bug triage** — `bug-triager`: reproduce, de-duplicate and write up all bug drafts from step 4 into `.qa/bugs/` and `.qa/BUGS.md`. Do not file to external trackers unless the user asked.
6. **Report** — `test-reporter` → `.qa/reports/<date>-summary-<slug>.md` with a GO / GO WITH RISKS / NO-GO recommendation.
7. **Close** — summarise for the user: coverage (tested / not tested), results, bugs by severity with IDs, recommendation, next steps (e.g. fix bugs → the `verify-fix` skill, automate → the `automate` skill).

Do not modify product code, commit, or push unless the user asks.
