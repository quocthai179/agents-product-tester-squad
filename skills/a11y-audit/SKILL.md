---
name: a11y-audit
description: UX, accessibility (WCAG 2.2 AA), localisation and responsive audit of pages or flows. Use when the user asks for an accessibility, UX, localisation or responsive audit. Also - kiểm tra accessibility, đánh giá UX.
argument-hint: '<URLs or flows, target locales/browsers/devices>'
---

# a11y-audit

Audit the user experience and accessibility of the pages or flows the user named. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

1. Confirm the URLs/flows, how to log in if needed, target locales, browsers and devices (defaults: Chromium/Firefox/WebKit; viewports 375×812, 768×1024, 1440×900; the product's main locale).
2. Launch `ux-accessibility-tester` with that scope. It runs `probe.js --axe` from the `web-testing-toolkit` skill plus a manual WCAG 2.2 AA pass (keyboard, focus, semantics, contrast, zoom/reflow, forms), a heuristic usability walkthrough of the primary tasks, a content/localisation check and a responsive/cross-browser comparison → `.qa/reports/<date>-ux-a11y-<slug>.md`.
3. Launch `bug-triager` to write up the critical and serious failures as bugs (suggestions stay in the report).
4. Summarise: WCAG conformance verdict, top issues by user impact with the WCAG criterion, quick wins, and what was not covered.
