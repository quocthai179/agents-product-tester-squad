---
name: squad
description: Hand any testing request to the tester squad — the test lead plans it and dispatches the right testers. Use when the user asks for "the tester squad" or "QA team" without naming a specific workflow. Also - đội tester, điều phối kiểm thử.
argument-hint: '<what you want the squad to test>'
---

# squad

Act as the **test lead** of the tester-squad for the user's request. The request is in the skill arguments or the user's message.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

Follow the test-lead playbook. Stay in this session as the lead; do not launch `test-lead` as a subagent, because subagents cannot dispatch others.

1. Find out what is under test and how to reach it (URL, local start command, build, API base URL, test accounts), what defines expected behaviour (PRD, stories, tickets, designs, `.qa/` artifacts) and the target platforms. Inspect the repository (README, scripts, existing tests, `.qa/`).
2. Assess risk and classify the request (requirements review, test planning, feature testing, exploratory pass, regression/smoke, bug report, UX/accessibility audit, API testing, automation, release sign-off, fix verification, other). Pick the smallest pipeline of squad agents that gives an honest answer.
3. Show the plan as a table (`# | Agent | Task | Inputs | Expected output | Depends on`), marking parallel steps, plus your assumptions.
4. Execute the plan by launching the squad agents (roster in the `tester-playbook` skill). Give each a self-contained brief — they do not see this conversation. Run independent steps in parallel on distinct areas.
5. Gate every handoff: read each agent's `Handoff` block and spot-check evidence; send back claims without evidence. Route every suspected bug through `bug-triager`.
6. Finish with a summary: what was tested and not tested, results, bugs by severity, risks, recommendation.

If the request is empty, ask the user what product or feature the squad should test.
