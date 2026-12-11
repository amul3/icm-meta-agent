# 03_scaffold - build the approved structure

One job: create and migrate exactly the approved map items in the target.

## Inputs
- Working (this run): `configure-project/02_map/output/map.md`
- Working (this run): `configure-project/02_map/output/check.md`
- Reference (every run): `_shared/conventions.md#Stage contract`
- Reference (every run): `_shared/conventions.md#Restructure safety`
- Reference (every run): `_templates/AGENTS.md`
- Reference (every run): `_templates/stage-CONTEXT.md`

Do NOT load: `configure-project/01_discover/output/`, product files not in an approved item.

## Process
1. Stop unless `check.md` starts with `pass`. Work only on the item numbers it lists.
2. Confirm the target is under version control or backed up; if not, stop and ask.
3. Write `AGENTS.md` and each new `CONTEXT.md` as copies of `_templates/`,
   filled in. Add the one-line pointer for each agent the owner uses.
4. Migrate files as Restructure safety steps 5 to 7 say: copy, verify parity,
   update referrers, then remove; dead files go to `_archive/`.
5. Copy the approved scripts from this workspace's `_tools/` to the target's `_tools/`.

## Outputs
- `scaffold-log.md`: every file created, moved, changed or archived, with its
  map item number and parity result.

## Check
Self-check, written to `output/check.md`: every log line traces to an
approved item, every move has a parity result, and no rule exists in two places.
