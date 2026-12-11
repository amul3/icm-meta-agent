# 01_audit - measure this workspace

One job: list every place this workspace breaks its conventions. Observe only.

## Inputs
- Reference (every run): `_shared/conventions.md`
- Reference (every run): `_shared/walk-test.md`
- Working (this run): the workspace tree (list it with file sizes)

Do NOT load: `_logs/` contents, other stages' `output/` contents, `_templates/` beyond listing.

## Process
1. Run `python3 _tools/validate.py .`. Every FAIL line is a finding.
2. Run `python3 _tools/status.py .` and note any stage left mid-run.
3. Read each `CONTEXT.md` for what the script cannot judge: a rule or
   content inside a catalog, more than one check, a vague check, a step that
   needs an unwritten rule.
4. Search for rules stated in more than one file; the copy outside
   `_shared/` is the finding.
5. Run the walk test with one request per pipeline.

## Outputs
- `audit-report.md`: validator result and exit code, walk-test report, then
  findings (id, check, file, evidence).

## Check
Self-check, written to `output/check.md`: every finding cites `path:line` or a
quote, and no fix is proposed.
