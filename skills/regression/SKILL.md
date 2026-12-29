---
name: regression
description: Smoke + regression run on a build — existing automated suites and designed regression cases — then triage and report. Use when the user asks for a smoke or regression run. Also - chạy regression, kiểm thử hồi quy.
argument-hint: '<build/version, environment URL, optional scope (areas, tags, case IDs)>'
---

# regression

Run smoke and regression testing for the build the user named. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

1. Identify the build/version, environment URL and test accounts. Find the regression assets: automated suites in the repo (e.g. `playwright.config.*`, `cypress.config.*`, e2e/API test folders, package scripts) and cases tagged `smoke`/`regression` in `.qa/cases/`. If no regression cases exist, ask the user whether to run the `test-plan` skill first or to do a risk-based smoke based on the main user journeys.
2. In parallel:
   - `automation-engineer` — run the existing automated suites (do not modify tests), report pass/fail/flaky counts and failing test names with traces → `.qa/reports/<date>-automation-regression.md`.
   - `functional-tester` — run `smoke` cases first (stop early and report if a critical path fails), then `regression` cases in scope → `.qa/runs/<date>-regression.md`.
3. `bug-triager` — triage all failures: real bug vs test/environment issue vs flaky; mark regressions (worked in the previous build); write up bugs.
4. `test-reporter` — summary with pass rate, new regressions, and a GO / GO WITH RISKS / NO-GO recommendation → `.qa/reports/<date>-summary-regression.md`.
5. Summarise for the user.
