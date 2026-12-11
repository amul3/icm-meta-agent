# Optimization plan - self-optimize iteration 3

| # | Cause | Change | Needs yes |
|---|---|---|---|
| 1 | F1 | Adopt architect definitions for primitives, forms, file classes | Y |
| 2 | F2 | `AGENTS.md` routes and points only | Y |
| 3 | F3, F10 | Labelled inputs (Working / Reference / Human / Example) + Do NOT load line | Y |
| 4 | F5, F6 | Every check writes `output/check.md`; add `_tools/status.py` and a `status` route | Y |
| 5 | F7 | New conventions section Restructure safety; wire into discover, map, scaffold | Y |
| 6 | F4, F8, F9 | Rewrite validator: ICM files only, router optional, entry-pointer and contract checks | Y |
| 7 | F11 | Flatten to `<pipeline>/NN_stage/`; merge `_config/` + `references/` into `_shared/` | Y |
| 8 | - | Add `_templates/` (entry, pipeline, stage) so scaffold copies instead of writing blank | Y |
