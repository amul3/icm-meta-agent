# 04_validate - prove the target works

One job: check the configured target mechanically and with a walk test.

## Inputs
- Working (this run): `configure-project/03_scaffold/output/scaffold-log.md`
- Human: the target path
- Reference (every run): `_shared/walk-test.md`

Do NOT load: `configure-project/02_map/output/` (the log carries what changed).

## Process
1. Stop unless `configure-project/03_scaffold/output/check.md` starts with `pass`.
2. Run `python3 _tools/validate.py <target>` and `python3 _tools/status.py <target>`.
   Every FAIL is an open fix.
3. Walk the target with two realistic requests.
4. Fix only trivial issues (typos, paths) and log each; list the rest with
   the smallest fix.
5. Write the run log to `_logs/` as `_shared/conventions.md#Checks and status` says.

## Outputs
- `validation.md`: validator and status results, walk-test report, open fixes.

## Check
A person reads `validation.md` and accepts the target or names fixes. Write
their answer to `output/check.md`: `pass`, or `fail: <open fixes>`.
