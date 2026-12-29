---
name: release-signoff
description: Release readiness — smoke/regression ∥ non-functional ∥ UX/a11y checks → bug triage → GO / NO-GO test summary. Use when the user asks whether a release is ready to ship from a testing point of view. Also - đánh giá release, có release được không.
argument-hint: '<version/build, environment URL, release scope or changelog>'
---

# release-signoff

Assess release readiness for the version the user named. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

1. Identify the version/build, environment (staging or pre-production — never load/security-test production without explicit approval), release scope (changelog, tickets) and exit criteria (`.qa/plans/` or defaults: all P1 cases pass, no open critical/major bugs, no WCAG A/AA blockers on changed pages, performance within targets).
2. In parallel:
   - `functional-tester` — smoke + regression on the release scope, and verification of bugs marked fixed in this release → `.qa/runs/<date>-release-<version>.md`
   - `automation-engineer` — run the existing automated suites (no test modifications) → `.qa/reports/<date>-automation-release-<version>.md`
   - `nonfunctional-tester` — perceived performance, security smoke and reliability checks on critical journeys → `.qa/reports/<date>-nfr-release-<version>.md`
   - `ux-accessibility-tester` — only pages changed in this release → `.qa/reports/<date>-ux-a11y-release-<version>.md`
3. `bug-triager` — triage all failures and update `.qa/BUGS.md`.
4. `test-reporter` — test summary with exit-criteria check and a **GO / GO WITH RISKS / NO-GO** recommendation → `.qa/reports/<date>-summary-release-<version>.md`.
5. Present the recommendation first, then blocking items, accepted risks (and who must accept them), and evidence links. The release decision belongs to the user/product owner.
