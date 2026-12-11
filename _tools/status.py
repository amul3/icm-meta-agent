#!/usr/bin/env python3
"""Show where every pipeline run stands, from files on disk only. Python 3 stdlib.

Usage: python3 _tools/status.py [ROOT]   (ROOT defaults to .)

A stage is a NN_name (or NN-name) folder holding a CONTEXT.md. Its state:
  done      output/check.md first line starts with "pass"
  failed    output/check.md first line starts with "fail"
  awaiting  output/ has files but no check.md: the stage's check is pending
  empty     output/ holds nothing but .gitkeep
Per pipeline it prints each stage, then the next stage to run. A pipeline
that has stopped at a failed or awaiting stage says so.
"""
import os
import re
import sys

STAGE = re.compile(r"^\d{2}[_-]")
SKIP = {"node_modules", "output", "_logs", "_archive", "_templates"}


def state(stage):
    out = os.path.join(stage, "output")
    files = sorted(f for f in os.listdir(out) if f != ".gitkeep") if os.path.isdir(out) else []
    check = os.path.join(out, "check.md")
    if os.path.isfile(check):
        with open(check, encoding="utf-8-sig", errors="replace") as f:
            first = f.readline().strip().lower()
        return ("done" if first.startswith("pass") else "failed" if first.startswith("fail") else "awaiting"), files
    return ("awaiting" if files else "empty"), files


def main(argv):
    root = os.path.realpath(argv[1] if len(argv) > 1 else ".")
    pipelines = {}
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and d not in SKIP)
        if "CONTEXT.md" in fns and STAGE.match(os.path.basename(dp)):
            pipelines.setdefault(os.path.dirname(dp), []).append(dp)
    if not pipelines:
        print("No stages found.")
        return 0
    for pipe in sorted(pipelines):
        name = os.path.relpath(pipe, root)
        print(f"Pipeline: {'(root)' if name == '.' else name}")
        nxt = None
        for s in sorted(pipelines[pipe]):
            st, files = state(s)
            print(f"  {os.path.basename(s):<20} {st.upper():<9} {', '.join(files) or '-'}")
            if nxt is None and st != "done":
                nxt = (os.path.basename(s), st)
        if nxt is None:
            print("  next: all stages done; start a new run at the first stage if asked\n")
        elif nxt[1] == "empty":
            print(f"  next: run {nxt[0]}\n")
        elif nxt[1] == "awaiting":
            print(f"  next: {nxt[0]} is waiting for its check (see its ## Check)\n")
        else:
            print(f"  next: {nxt[0]} failed its check; read output/check.md and fix before going on\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
