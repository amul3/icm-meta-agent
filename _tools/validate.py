#!/usr/bin/env python3
"""Check an ICM workspace against _shared/conventions.md. Python 3 stdlib only.

Usage: python3 _tools/validate.py [ROOT] [--skip FOLDER ...]   (ROOT defaults to .)
Exit 0 when every check passes, 1 otherwise.

Only ICM files are checked: AGENTS.md, every CONTEXT.md, and markdown under
_shared/, _config/, _meta/ or references/. A target project's own docs and
code are never checked. Skipped: dot folders, node_modules, output, _logs,
_archive, _templates, raw, and every --skip folder.

  1 Entry      AGENTS.md exists; CLAUDE.md / GEMINI.md are one line pointing to it.
  2 Size       AGENTS.md <= 60 lines; pipeline CONTEXT.md <= 40; stage and
               other CONTEXT.md <= 80; factory markdown <= 200.
  3 Contract   each stage (a NN_name or NN-name folder with CONTEXT.md) has
               Inputs, Process, Outputs, Check in that order, labelled inputs
               and a "Do NOT load" line.
  4 Links      markdown links, @imports and backticked Inputs paths resolve.
               Reference inputs must exist (and their #Heading); Working
               inputs need only their folder, since this run may not have made them.
  5 One-way    no cycle among ICM files (links, inputs, backticked .md paths).
  6 Budget     per stage: AGENTS.md + pipeline CONTEXT.md + stage CONTEXT.md +
               Reference inputs (just the section when #Heading) <= 8,000 tokens.
  7 Outputs    every stage has an output/ folder.
"""
import os
import re
import sys

SKIP = {"node_modules", "output", "_logs", "_archive", "_templates", "raw", "__pycache__"}
FACTORY = {"_shared", "_config", "_meta", "references"}
LABELS = ("working", "reference", "human", "example")
CONTRACT = ["inputs", "process", "outputs", "check"]
STAGE = re.compile(r"^\d{2}[_-]")
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
TICK = re.compile(r"`([^`]+)`")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
TOKEN_MAX = 8000


def read(p):
    with open(p, encoding="utf-8-sig", errors="replace") as f:
        return f.read()


def body_lines(text):
    """Lines outside fenced code blocks."""
    fence = False
    for line in text.splitlines():
        if line.lstrip().startswith(("```", "~~~")):
            fence = not fence
        elif not fence:
            yield line


def headings(text):
    return [(len(m.group(1)), m.group(2).strip())
            for m in map(HEADING.match, body_lines(text)) if m]


def section(text, name):
    """Text of the heading called name down to the next heading of its level or higher."""
    out, level = [], None
    for line in body_lines(text):
        m = HEADING.match(line)
        if m and level is not None and len(m.group(1)) <= level:
            break
        if m and level is None and m.group(2).strip().lower() == name.lower():
            level = len(m.group(1))
        if level is not None:
            out.append(line)
    return "\n".join(out) if level is not None else None


def is_path(s):
    p = s.split("#")[0]
    return ("{" not in p and " " not in p and not re.match(r"^[a-z]+:", p)
            and ("/" in p or p.endswith(".md")))


def walk(root, skip):
    for dp, dns, fns in os.walk(root):
        dns[:] = sorted(d for d in dns if not d.startswith(".") and d not in skip)
        for fn in sorted(fns):
            yield os.path.join(dp, fn)


def icm_files(root, skip):
    for p in walk(root, skip):
        r = os.path.relpath(p, root)
        if r == "AGENTS.md" or os.path.basename(p) == "CONTEXT.md" or (
                p.endswith(".md") and r.split(os.sep)[0] in FACTORY):
            yield p


def resolve(root, base, path):
    path = path.split("#")[0]
    for c in (os.path.join(os.path.dirname(base), path), os.path.join(root, path)):
        c = os.path.normpath(c)
        if os.path.exists(c):
            return c
    return None


def inputs(text):
    """(label, token) for each backticked path in Inputs list items; label None if unlabelled."""
    sec = section(text, "Inputs") or ""
    for line in sec.splitlines():
        m = re.match(r"\s*[-*]\s+(\S+)", line)
        if not m:
            continue
        word = m.group(1).lower().rstrip(":")
        label = word if word in LABELS else None
        toks = [t for t in TICK.findall(line) if is_path(t)]
        yield label, toks, line.strip()


def main(argv):
    args, skip = argv[1:], set(SKIP)
    while "--skip" in args:
        i = args.index("--skip")
        skip.add(args[i + 1])
        del args[i:i + 2]
    root = os.path.realpath(args[0] if args else ".")
    results = []

    def add(check, ok, msg):
        results.append((check, ok, msg))

    files = list(icm_files(root, skip))
    rel = lambda p: os.path.relpath(p, root)
    stages = sorted(os.path.dirname(f) for f in files
                    if os.path.basename(f) == "CONTEXT.md" and STAGE.match(os.path.basename(os.path.dirname(f))))
    pipelines = {os.path.dirname(s) for s in stages}

    # 1 Entry
    add("1 Entry", os.path.isfile(os.path.join(root, "AGENTS.md")), "AGENTS.md at root")
    for name in ("CLAUDE.md", "GEMINI.md"):
        p = os.path.join(root, name)
        if os.path.isfile(p):
            lines = [l for l in read(p).splitlines() if l.strip()]
            add("1 Entry", len(lines) == 1 and "AGENTS.md" in lines[0], f"{name} is a one-line pointer to AGENTS.md")

    # 2 Size
    for f in files:
        d, r = os.path.dirname(f), rel(f)
        if r == "AGENTS.md":
            limit = 60
        elif os.path.basename(f) == "CONTEXT.md":
            limit = 40 if d in pipelines and d != root else 80
        else:
            limit = 200
        n = len(read(f).splitlines())
        add("2 Size", n <= limit, f"{r}: {n}/{limit} lines")

    # 3 Contract
    for s in stages:
        text, r = read(os.path.join(s, "CONTEXT.md")), rel(os.path.join(s, "CONTEXT.md"))
        order = [h.lower() for lvl, h in headings(text) if lvl == 2 and h.lower() in CONTRACT]
        add("3 Contract", order == CONTRACT, f"{r}: sections {order or 'none'}")
        bad = [line for label, _, line in inputs(text) if label is None]
        add("3 Contract", not bad, f"{r}: inputs labelled" + (f" (unlabelled: {bad[0]})" if bad else ""))
        add("3 Contract", "do not load" in (section(text, "Inputs") or "").lower(), f"{r}: Do NOT load line")

    # 4 Links and 5 graph
    graph = {f: set() for f in files}
    for f in files:
        text, r = read(f), rel(f)
        refs = [(t, "link") for line in body_lines(text) for t in LINK.findall(line)]
        refs += [(t, "mention") for line in body_lines(text) for t in TICK.findall(line)
                 if is_path(t) and "/" in t.split("#")[0] and t.split("#")[0].endswith(".md")]
        for label, toks, _ in inputs(text):
            refs += [(t, label or "input") for t in toks]
        for tok, kind in refs:
            if re.match(r"^[a-z]+:|^#", tok) or "{" in tok:
                continue
            path, _, head = tok.partition("#")
            target = resolve(root, f, path)
            if target and target.endswith(".md") and target != f and target in graph:
                graph[f].add(target)
            if kind == "mention":
                continue
            if kind == "working":
                ok = target is not None or resolve(root, f, os.path.dirname(path.rstrip("/")) or ".") is not None
                add("4 Links", ok, f"{r} -> {tok} (working: folder exists)")
            elif target is None:
                add("4 Links", False, f"{r} -> {tok}: not found")
            elif head and os.path.isfile(target) and section(read(target), head) is None:
                add("4 Links", False, f"{r} -> {tok}: heading not found")
            else:
                add("4 Links", True, f"{r} -> {tok}")

    state, stack, cycles = {}, [], []

    def visit(n):
        state[n] = 1
        stack.append(n)
        for m in sorted(graph[n]):
            if state.get(m) == 1:
                cycles.append(stack[stack.index(m):] + [m])
            elif m not in state:
                visit(m)
        stack.pop()
        state[n] = 2

    for n in sorted(graph):
        if n not in state:
            visit(n)
    add("5 One-way", not cycles, f"no cycles ({len(graph)} files, {sum(map(len, graph.values()))} edges)")
    for c in cycles:
        add("5 One-way", False, "cycle: " + " -> ".join(map(rel, c)))

    # 6 Budget and 7 Outputs
    agents = os.path.join(root, "AGENTS.md")
    base = len(read(agents)) if os.path.isfile(agents) else 0
    for s in stages:
        ctx = os.path.join(s, "CONTEXT.md")
        pipe = os.path.join(os.path.dirname(s), "CONTEXT.md")
        chars = base + len(read(ctx)) + (len(read(pipe)) if os.path.isfile(pipe) and os.path.dirname(s) != root else 0)
        for label, toks, _ in inputs(read(ctx)):
            for tok in toks if label == "reference" else []:
                path, _, head = tok.partition("#")
                t = resolve(root, ctx, path)
                if t and os.path.isfile(t):
                    chars += len((section(read(t), head) if head else None) or read(t))
        add("6 Budget", chars // 4 <= TOKEN_MAX, f"{rel(s)}: ~{chars // 4}/{TOKEN_MAX} tokens")
    for s in stages:
        add("7 Outputs", os.path.isdir(os.path.join(s, "output")), f"{rel(s)}/output exists")

    print(f"ICM validation: {root}\n")
    current = None
    for check, ok, msg in results:
        if check != current:
            current = check
            print(f"[{check}]")
        print(f"  {'PASS' if ok else 'FAIL'}  {msg}")
    fails = sum(not ok for _, ok, _ in results)
    print(f"\nRESULT: {'FAIL' if fails else 'PASS'} ({len(results) - fails} passed, {fails} failed)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
