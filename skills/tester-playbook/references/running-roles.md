# Running squad roles outside Claude Code

Each squad agent is a role described in `roles/<agent>.md`, next to this file. Pick the first option that your session supports. Asking for a tester-squad workflow is the user's request to use subagents where they exist.

## 1. Subagents available (e.g. Codex)

For each step of the workflow:

1. If the custom agent `tester-squad-<agent>` is installed, start that agent with the brief. Otherwise start a general subagent and begin its brief with: "Read `<absolute path>/roles/<agent>.md` and act as that role." Resolve the absolute path first; the subagent does not know where this skill is.
2. Give it a self-contained brief (see "Writing briefs" in the `tester-playbook` skill). Do not assume it has seen this conversation.
3. Run steps marked parallel at the same time, up to the session's subagent limit; run the rest in further batches.
4. Wait for its `### Handoff` block and check the evidence before you start the next step.

## 2. No subagents (e.g. a ChatGPT chat)

Play the roles yourself, one at a time, in pipeline order:

1. Read `roles/<agent>.md` for the current step only, and follow it as that role.
2. Produce its deliverable and its `### Handoff` block before you switch to the next role. "Parallel" steps simply run in sequence.
3. When you act as `bug-triager` or `test-reporter`, work from the saved artifacts and evidence, not from what you remember intending.

Combine the handoffs into one final summary for the user.

## 3. Missing capabilities

- **No file system or repository:** give the `.qa/` artifacts as files the user can download, or in the reply, under the same names.
- **No shell, browser or network path to the product:** do the document work (requirement review, plans, cases, charters, bug write-ups, reports from supplied evidence). Mark every execution step `not run`, and give the user the commands or manual steps for running it. A `localhost` URL on the user's machine is not reachable from a hosted chat.
- **Never report a test as executed, or a pass or fail, without evidence from a real run.**
