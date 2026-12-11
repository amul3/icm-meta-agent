# 02_diagnose - plan the smallest fixes

One job: turn findings into a ranked, minimal change plan.

## Inputs
- Working (this run): `self-optimize/01_audit/output/audit-report.md`
- Reference (every run): `_shared/conventions.md#Core rules`
- Reference (every run): `_shared/conventions.md#Forms`

Do NOT load: the files the findings name (the audit already quoted them), `_logs/`.

## Process
1. Stop unless `self-optimize/01_audit/output/check.md` starts with `pass`.
2. Group findings by root cause.
3. For each cause write the smallest change that removes it; prefer delete or
   merge over add.
4. Rank by walk-test impact, then by size.
5. Mark changes that alter a rule, a pipeline, or move or delete a file as
   needs-yes.

## Outputs
- `optimization-plan.md`: numbered changes with cause, files, change, needs-yes.

## Check
A person reads `optimization-plan.md` and names the items they approve.
Write their answer to `output/check.md`: `pass` plus approved item numbers,
or `fail: <reason>`.
