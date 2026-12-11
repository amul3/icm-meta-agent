# self-optimize - audit and improve this workspace

One job: find where this workspace breaks its own conventions, then fix the
smallest thing that removes each finding.

| Stage | Job | Check |
|---|---|---|
| [01_audit](01_audit/CONTEXT.md) | measure the workspace, list findings | self-check |
| [02_diagnose](02_diagnose/CONTEXT.md) | turn findings into a ranked plan | person approves |
| [03_refactor](03_refactor/CONTEXT.md) | apply approved changes only | self-check |
| [04_verify](04_verify/CONTEXT.md) | re-measure, compare, log | `_tools/validate.py` + walk test |

Whether to run another iteration: `04_verify`, section Next.
