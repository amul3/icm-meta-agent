# 04_verify - prove it improved

One job: show the refactor fixed the findings and broke nothing.

## Inputs
- Working (this run): `self-optimize/01_audit/output/audit-report.md`
- Working (this run): `self-optimize/03_refactor/output/changes-applied.md`
- Reference (every run): `_shared/walk-test.md`

Do NOT load: `self-optimize/02_diagnose/output/`, earlier `_logs/` contents.

## Process
1. Stop unless `self-optimize/03_refactor/output/check.md` starts with `pass`.
2. Run `python3 _tools/validate.py .` and keep its result and exit code.
3. Re-run the walk test with the same requests as the audit.
4. Mark each audit finding fixed, still open, or new.
5. Write the run log to `_logs/` as `_shared/conventions.md#Checks and status` says.

## Outputs
- `verification-summary.md`: validator result, walk-test report, before and after table.

## Check
Script and rubric: `pass` in `output/check.md` only if the validator exits 0
and the walk test has no FAIL. Otherwise write `fail: <findings>` and report
them to the person.

## Next
- Start again at `01_audit` only if this check failed or real friction was
  found. Otherwise stop: the workspace has converged.
- At most 3 iterations per request; report what is still open.
