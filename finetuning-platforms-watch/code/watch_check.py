#!/usr/bin/env python3
"""Check a watch list (markdown table): every row has an http(s) source and a checked date within --max-age days.

usage: watch_check.py FILE.md [--max-age 45] [--today YYYY-MM-DD]
Table columns must include 'source' and 'checked'. Prints "N rows ok" or the stale/unsourced rows (exit 1).
"""
import datetime, re, sys

a = sys.argv[1:]
max_age = int(a[a.index("--max-age") + 1]) if "--max-age" in a else 45
today = datetime.date.fromisoformat(a[a.index("--today") + 1]) if "--today" in a else datetime.date.today()
rows, head, probs = 0, None, []
for line in open(a[0]):
    if not line.startswith("|"):
        head = None if not line.strip() else head
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if head is None:
        head = [c.lower() for c in cells]
        continue
    if set("".join(cells)) <= set("-: "):
        continue
    if "source" not in head or "checked" not in head:
        sys.exit("table without source/checked columns")
    rows += 1
    r = dict(zip(head, cells))
    name = cells[0]
    if not re.match(r"https?://", r.get("source", "")):
        probs.append("%s: no source URL" % name)
    try:
        d = datetime.date.fromisoformat(r.get("checked", ""))
        if (today - d).days > max_age:
            probs.append("%s: checked %s, older than %d days" % (name, d, max_age))
    except ValueError:
        probs.append("%s: bad checked date" % name)
for p in probs:
    print("STALE " + p)
print("%d rows ok" % rows if not probs else "%d rows, %d problems" % (rows, len(probs)))
sys.exit(1 if probs or not rows else 0)
