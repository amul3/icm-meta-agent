# 02_map - choose the form and plan the migration

One job: pick the smallest form that carries the work and map every change.

## Inputs
- Working (this run): `configure-project/01_discover/output/discovery.md`
- Reference (every run): `_shared/conventions.md#Layers`
- Reference (every run): `_shared/conventions.md#Primitives`
- Reference (every run): `_shared/conventions.md#Forms`
- Reference (every run): `_shared/conventions.md#Restructure safety`
- Reference (every run): `_shared/conventions.md#Naming`

Do NOT load: the target's files again (discovery already lists them), `_templates/` contents.

## Process
1. Stop unless `configure-project/01_discover/output/check.md` starts with `pass`.
2. Start at the smallest form; move up only for a need discovery names.
   Write why each smaller form fails.
3. Draft the target tree: each new file with its layer and the need it serves.
4. Draft the migration map: old path, new path, class, referrers, action
   (keep, move, merge, pointer, archive). Flag case-folded collisions.
5. List `_tools/` to copy: `validate.py` and `status.py` by default, others
   only if a stage calls them.
6. List risks: lost rules, broken referrers, team habits.

## Outputs
- `map.md`: form and why, target tree, numbered migration map, tools, risks.

## Check
A person reads `map.md` and names the items they approve. Write their answer
to `output/check.md`: `pass` plus approved item numbers, or `fail: <reason>`.
Nothing in the target changes before this.
