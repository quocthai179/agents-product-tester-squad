---
name: api-test
description: Contract-based API testing — happy path, validation, auth/authz, semantics, compatibility — with a re-runnable test collection. Use when the user asks to test an API or endpoints. Also - test API, kiểm thử API.
argument-hint: '<API spec path/URL or base URL, auth details, endpoints in scope>'
---

# api-test

Test the API the user named. The request is in the skill arguments or the user's message. If it is missing, ask for it.

> **Agents and platforms.** Names such as `bug-triager` are squad agents. In Claude Code, launch the subagent `tester-squad:<name>`. Anywhere else (Codex, ChatGPT), first read `../tester-playbook/references/running-roles.md`, relative to this file: it says how to run each role with or without subagents.

1. Find the contract (OpenAPI/Swagger, GraphQL schema, Postman collection, docs, or route code), the test environment base URL, and how to authenticate with test accounts. Ask the user if there is no safe non-production environment.
2. Launch `api-tester` with that information. It builds a runnable test collection (the project's API test framework if one exists, otherwise `.qa/api/<slug>/`), runs it, and writes `.qa/runs/<date>-api-<slug>.md` with a coverage matrix, failures and contract mismatches. Credentials must come from environment variables, never files.
3. Launch `bug-triager` to write up the failures.
4. Summarise: coverage, failures by severity, contract mismatches, and the command to re-run the suite.
