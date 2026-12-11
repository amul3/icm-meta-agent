# Walk test (rubric)

Proves an agent with no memory can work a workspace from its files alone.
Walk it as a fresh agent, or simulate one by reading only what each file
routes you to.

## Setup
- Write down one realistic request per pipeline before starting.
- Allowed: the files the route names, and the output of
  `python3 _tools/status.py <workspace>`. Forbidden: prior chat, the
  contents of `_logs/`, and `output/` contents not named as a Working input.

## Orient
| Check | Pass when |
|---|---|
| O1 Entry | `AGENTS.md` exists; any harness file is a one-line pointer to it |
| O2 Purpose | After `AGENTS.md` you can say what the workspace is for in one sentence |
| O3 Route | The request reaches exactly one first stage within `AGENTS.md` plus two reads |
| O4 Catalogs | No Layer 0 to 2 file states a rule or carries content; each points instead |

## Act
| Check | Pass when |
|---|---|
| A1 Contract | The stage file has the sections of `_shared/conventions.md#Stage contract`, in order |
| A2 Inputs | Every input has a label and resolves; a `Do NOT load` line is present |
| A3 No guessing | Every Process step is doable without inventing a rule |
| A4 One home | No rule is found in two files |
| A5 One-way | No reference leads back up the chain that reached it |
| A6 Budget | `python3 _tools/validate.py <workspace>` passes |

## Report status
| Check | Pass when |
|---|---|
| R1 Where am I | `status.py` says which stages are done, failed or waiting |
| R2 Next step | You can name the next stage and what it needs |
| R3 Checks | Every pending human check is visible as "awaiting check" |

## Scoring
- Each check: PASS or FAIL with one line of evidence (`path:line` or a quote).
- The workspace passes when every O, A and R check passes.
- A FAIL becomes a finding: check id, file, problem, smallest fix.

## Report format
```
Walk test - <workspace> - <date>
Request: <request>   Route: <file> -> <file> -> ...
| Check | Result | Evidence |
Findings: <numbered, smallest fix first>
```
