# ICM conventions (canonical)

The one home for every ICM rule in this workspace and in the workspaces it
builds. Other files point here by heading name, e.g.
`_shared/conventions.md#Stage contract`. Sources: the ICM paper and spec
(arXiv:2603.16021, `_core/CONVENTIONS.md`) and the `icm-architect` skill.

## Layers
| Layer | Question | File | Limit |
|---|---|---|---|
| 0 | Where am I? | `AGENTS.md`: identity, map, routing table | <= 60 lines, ~800 tokens |
| 1 | Where do I go? | pipeline `CONTEXT.md`: its stages and loop rule | <= 40 lines |
| 2 | What do I do? | stage `CONTEXT.md`: the contract | <= 80 lines |
| 3 | What rules apply? | `_shared/`, `_templates/`, `_tools/` (the factory) | markdown <= 200 lines |
| 4 | What am I working with? | `output/`, `_logs/` (the product) | none |

- Layers 0 to 2 are catalogs: they route and hold no rules or content.
- A single-pipeline workspace may put its stage list in `AGENTS.md` and skip
  the Layer 1 file.
- One stage's full load (Layers 0 to 2, its Reference inputs) stays under
  ~8,000 tokens. If it grows, split the stage or narrow its inputs to sections.

## Stage contract
A stage is a folder named `NN_name` that holds a `CONTEXT.md`. Its contract,
in this order:
1. `# NN_name - <job in a few words>`, then one line: `One job: ...`.
2. `## Inputs`: one list item per input, each starting with a label:
   - `Working (this run):` a backticked path; its folder must exist.
   - `Reference (every run):` a backticked path, optionally `#Heading`; must exist.
   - `Human:` a value the person supplies (a target path, an answer).
   - `Example (optional):` `examples/`, one good input and output.
   Then one line `Do NOT load: ...` naming what an eager agent would pull in.
   Nothing else goes in Inputs.
3. `## Process`: short numbered steps. Step 1 stops if an input is missing or
   its upstream `check.md` is not `pass`. A step that is code names its
   command, run from the workspace root. Rules stay in Layer 3; point to them.
4. `## Outputs`: exact file names written to this stage's `output/`.
5. `## Check`: exactly one check (see Checks and status).
6. `## Next` (optional): only when the next step is not simply the next stage.

Paths are relative to the workspace root, or to the stage folder when they
start with `../`. Stages run in numeric order.

## Checks and status
- Every stage ends at one check, done by a person, a script, or the agent
  against a short listed self-check. Name it as one concrete act, never "review".
- Every check writes `output/check.md`. First line: `pass` or `fail: <why>`.
  A person's check is written by the agent after the person answers, quoting
  the answer and listing approved item numbers. No written yes, no next stage.
- A `fail` stops the run at that stage.
- `status` is read from disk only: `python3 _tools/status.py .` shows each
  stage as done (check pass), failed, awaiting check, or empty, and the next stage.
- `output/` is overwritten by each run. History lives in `_logs/`: one file
  per run, `YYYY-MM-DD-<pipeline>-NNN.md`, at most 5 lines.

## Core rules
- **One folder, one job.** Each folder does one step or holds one kind of
  thing, and a file inside it says which.
- **One home per rule.** Every rule lives once, in this file or another
  Layer 3 file. Elsewhere, link to it; never copy it.
- **One-way references.** References point down the layers and forward
  through stages. No cycles. A stage reads only earlier stages' `output/`.
- **Docs over outputs.** Method comes from Layer 3. `output/` and `_logs/` are
  data that a stage names as input, never examples to copy.
- **Load only what the step needs.** Read what Inputs lists, down to the section.
- **Scripts for single right answers.** Counts, limits, paths, cycles and
  status are Python 3 stdlib scripts in `_tools/`, not prose.
- **Scaffold the minimum.** Create a file only when a stage needs it. Prefer
  delete or merge over add. No empty or speculative folders.
- **Instantiate by copying.** New stages and entry files start as copies of
  `_templates/`.
- **Entry pointers.** `AGENTS.md` is the entry. A tool that reads another
  name gets a one-line pointer: `CLAUDE.md` holds `@AGENTS.md`,
  `GEMINI.md` holds `@./AGENTS.md`.
- **Break a rule on purpose only.** Write why in the nearest `CONTEXT.md`.

## Primitives
- `sequence`: numbered stage folders; each `output/` feeds the next stage.
- `shelf`: a folder of same-shaped files, each a copy of one template
  (`_logs/`, a records folder).
- `catalog`: a small file that points down and stores no content
  (`AGENTS.md`, a `CONTEXT.md`, a generated `_index.md`).

## Forms
Climb only when the rung below fails a named need: chat, then a saved prompt
or skill, then a workspace. If one saved prompt does the job, build nothing.

| Form | Built from | Use when |
|---|---|---|
| Pipeline | a sequence | the same steps run again, a deliverable each run |
| Record library | a shelf of records, one status line each | the unit is a record that accumulates (client, case, person) |
| Knowledge bundle | shelves of linked notes, often filled by a sequence | the product is the knowledge itself |
| Context map | shelves of teams, processes, data linked by `consumes:` / `produces:` | the subject is an organization |
| System map | object and process cards plus a change-impact index | the subject is a repo or vault later agents will edit |

Several pipelines under one `AGENTS.md` that share only `_shared/` form an
umbrella (this workspace is one). Detail per form: icm-architect `references/forms.md`.

## File classes
Used when auditing a project. Every file gets one class and a reason.
- `catalog`: identity and routing (entry files, indexes, READMEs that route).
- `contract`: how a step works (prompts, specs, CONTEXT files).
- `factory`: stable reference and tools (rules, schemas, templates, scripts).
- `product`: what the project ships or a run produces (source, deliverables).
- `dead`: stale, duplicated or superseded; goes to `_archive/`, never deleted.

## Restructure safety
1. Inventory before touching. The first pass changes nothing.
2. Find what points at each file before proposing a move: links, `../`
   paths, symlinks, configs, CI, scheduled jobs. Ask the person about
   consumers outside the tree. A file with a live referrer moves only if
   every referrer is updated in the same change.
3. Propose a migration map (old path, new path, class, referrers, action)
   and get a written yes before any change.
4. Confirm the target is under version control or backed up.
5. Check every destination case-folded: `context.md` and `CONTEXT.md`
   collide on macOS and Windows.
6. Copy, verify parity (file count and content hash), update referrers,
   then remove the original. Dead files go to `_archive/`.
7. A harness file (`CLAUDE.md`, `.cursorrules`) becomes a pointer only after
   its content has a home.

## Naming
- Stage folders `NN_kebab-name`; other folders and files `kebab-case`.
- Underscore folders are about the workspace, not the work, and sort first:
  `_shared/`, `_templates/`, `_tools/`, `_logs/`, `_archive/`.
- Entry and contract files are upper case: `AGENTS.md`, `CONTEXT.md`.
- The first heading of a file names it and its job.

## Scope limits
ICM structures context for agents. Use traditional software instead for:
- logic that must run identically every time: a script or real code;
- concurrency, transactions or shared mutable state: a database or service;
- real-time multi-agent loops or automated mid-pipeline branching: a framework;
- high-volume or security-critical paths, or anything needing enforcement:
  tested code, CI, permissions.
