<!-- icm-meta-agent:start -->
# Project structure: ICM by default

In every project, use the icm-meta-agent skill (`~/.claude/skills/icm-meta-agent/`):

1. If the project root has `AGENTS.md`, read it first and follow its routing.
   For "status", run its `_tools/status.py` if present.
2. If the project has no `AGENTS.md` and the work is more than a one-off
   question, run that skill's `configure-project` pipeline on the project
   before other structural work. Stop at its `02_map` check: change nothing in
   the project until I approve the map.
3. When creating a new project, start it from the skill's `_templates/` in the
   smallest form that fits, and run its `_tools/validate.py` on it.
4. Rules live in the skill's `_shared/conventions.md`; do not restate them.
<!-- icm-meta-agent:end -->
