# ICM meta-agent

A workspace built with the Interpretable Context Methodology (ICM) that
improves its own structure and gives other projects the smallest ICM
structure that fits them.

## Where things live
| Path | What it holds |
|---|---|
| `self-optimize/` | pipeline: audit and improve this workspace |
| `configure-project/` | pipeline: give another project or process an ICM structure |
| `_shared/` | the factory: every rule (`conventions.md`) and the walk test |
| `_templates/` | starters copied into new workspaces |
| `_tools/` | `validate.py` (structure checks), `status.py` (where every run stands) |
| `_logs/` | one short log per finished run |
| `SKILL.md`, `install/` | use this workspace as a global skill: `bash install/install.sh` |

## Route by request
| If the request is about | Go to |
|---|---|
| this workspace: its files, structure, size, clarity | [self-optimize](self-optimize/CONTEXT.md) |
| another project, repo or folder (path or URL), or a process to structure | [configure-project](configure-project/CONTEXT.md) |
| `status`, or what to do next | run `python3 _tools/status.py .` and report it |
| neither | ask the person which pipeline they mean |

## Before any stage
Read `_shared/conventions.md`, sections "Stage contract" and
"Checks and status": they say how stages hand off and when to stop.
