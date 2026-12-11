# Audit report - self-optimize iteration 3 - 2026-12-11

Validator (old `validate_icm.py`): PASS 59/59, exit 0. It missed every finding below.
Sources compared: ICM spec (`_core/CONVENTIONS.md`) and `icm-architect` (`SKILL.md`, `references/core.md`).

| # | Check | File | Evidence |
|---|---|---|---|
| F1 | A4 | `_config/conventions.md` §4, §6 | "catalog - an indexed set of peer items" inverts architect's "a small file that points down and stores no content"; "Context map" and "System map" mean other things in the architect |
| F2 | A4 | `AGENTS.md` rules 2-6, 8 | restate conventions §3 ("Every rule lives once", one-way refs, entry pointers) |
| F3 | A1 | `03-scaffold`, `03-refactor`, `01-discover` Inputs | "- approved items only", "(from the human)": prose in Inputs |
| F4 | A3 | `03-scaffold` step 2 vs validator check 1 | router optional in scaffold, mandatory in validator |
| F5 | R1 | `walk-test-rubric.md` Setup | forbids `output/`, yet R1 needs it; spec answers with a `status` trigger |
| F6 | R1 | all stages | approval lives only in chat; nothing on disk says a checkpoint passed |
| F7 | A3 | `configure-project/*` | no referrer search, backup check, archive, copy-verify-remove (architect Restructure steps 4-6) |
| F8 | A6 | `04-validate` step 1 | one-line entry check done by hand |
| F9 | design | validator check 3 | link-checks a target's product docs (dead `src/README.md` link fails ICM validation) |
| F10 | A2 | all stage Inputs | no "Do NOT load" line (architect contract) |
| F11 | design | tree | `workflows/<w>/stages/<s>` adds two folder levels with no job |
