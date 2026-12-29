---
name: review-requirements
description: Static testing of a PRD / user stories / ticket — find ambiguity, gaps and untestable requirements before development. Use when the user asks to review requirements or a PRD as a tester. Also - review PRD, review yêu cầu.
argument-hint: '<path, URL or pasted requirements>'
---

# review-requirements

Review the requirements the user gave as a tester, before any code is written. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

1. Launch `test-analyst` with the full requirement source (paths, URLs or the pasted text verbatim) and ask it to produce `.qa/analysis/<slug>.md`: requirement review table (ambiguous / incomplete / inconsistent / untestable, each as a question `Q-n` with a suggested answer), test conditions, proposed Given/When/Then acceptance criteria, and a product risk table. Derive a short kebab-case `<slug>`.
2. Present to the user: the top questions to resolve (most impactful first), the proposed acceptance criteria, and the high-risk areas — concise, in the user's language.

Do not design test cases yet unless the user asks.
