# 03_refactor - apply approved changes

One job: apply exactly the approved plan items, in plan order.

## Inputs
- Working (this run): `self-optimize/02_diagnose/output/optimization-plan.md`
- Working (this run): `self-optimize/02_diagnose/output/check.md`
- Reference (every run): `_shared/conventions.md#Core rules`

Do NOT load: `self-optimize/01_audit/output/`, `_logs/`.

## Process
1. Stop unless `check.md` starts with `pass`. Apply only the item numbers it lists.
2. Apply one item at a time. After each, confirm the rule still has one home
   and no reference points back up.
3. Skip, and record why, any item that turns out bigger than planned.

## Outputs
- `changes-applied.md`: per item, files changed and done or skipped with reason.

## Check
Self-check, written to `output/check.md`: no file outside the approved items
was created, moved, deleted or rewritten, and no rule was copied.
