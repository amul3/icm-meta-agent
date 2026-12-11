# 01_discover - inventory the target and decide fit

One job: understand the target and decide whether ICM fits. Change nothing.

## Inputs
- Human: the target folder path or repo URL, or a described process
- Reference (every run): `_shared/conventions.md#File classes`
- Reference (every run): `_shared/conventions.md#Restructure safety`
- Reference (every run): `_shared/conventions.md#Scope limits`

Do NOT load: the target's dependency, build or VCS folders; file bodies a
classification does not need.

## Process
1. If the target is a described process, not a folder, ask a few at a time:
   the repeating unit of work; one run start to finish and where the person
   stops to check; what stays the same every run and what is new; what
   "done" leaves behind; who else needs to find things. Skip to step 5.
2. List the target tree, skipping dependency, build, VCS and `_archive/` folders.
3. Read existing agent files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`,
   `.cursorrules`, routing READMEs) and note every rule they hold.
4. Classify each file or folder with a reason, and list its referrers as
   Restructure safety step 2 says. Ask the person about outside consumers.
5. Name the hidden form: the repeating unit, where work enters and leaves,
   and the agent requests the target will get.
6. Decide: fits, partly fits, or does not fit (against Scope limits, or one
   saved prompt is enough).

## Outputs
- `discovery.md`: target, agent requests, hidden form, classification table
  (path, class, reason, referrers), existing rules, fit verdict with reasons.

## Check
Self-check, written to `output/check.md`: every row has a class, a reason and
a referrers entry. For "does not fit", write `fail: does not fit - <why>`,
report it and stop.
