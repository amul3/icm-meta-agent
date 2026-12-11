# {Workspace name}

{One sentence: what this workspace is for and what leaves it.}

## Where things live
| Path | What it holds |
|---|---|
| `{NN_first-stage}/` or `{pipeline}/` | {the work, in execution order} |
| `_shared/` | the factory: rules and reference that stay the same every run |
| `_templates/` | starters: new work is a copy, not a blank page |
| `_tools/` | `validate.py` (structure checks), `status.py` (where every run stands) |
| `_logs/` | one short log per finished run |

## Route by request
| If the request is about | Go to |
|---|---|
| {a kind of request} | [{first stage or pipeline}]({path}/CONTEXT.md) |
| `status`, or what to do next | run `python3 _tools/status.py .` and report it |

## Before any stage
Read `_shared/{rules-file}.md`. Nothing moves to the next stage until the
last one's `output/check.md` says `pass`.
