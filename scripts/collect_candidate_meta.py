#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch quality metadata for every candidate repo (stars already known)."""
import json, os, subprocess, sys, time

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(OUT, "registry", "new-sources.json"), encoding="utf-8"))["sources"]

meta = {}
for i, s in enumerate(src):
    r = s["repo"]
    p = subprocess.run(["gh", "api", "--method", "GET", "repos/" + r,
                        "--jq", "{pushed:.pushed_at,created:.created_at,forks:.forks_count,issues:.open_issues_count,archived:.archived,desc:.description,topics:.topics,branch:.default_branch}"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        meta[r] = {"error": "gh"}
        continue
    try:
        meta[r] = json.loads(p.stdout)
    except Exception:
        meta[r] = {"error": "json"}
    if i % 10 == 0:
        print(i, r, file=sys.stderr)
    time.sleep(0.15)

json.dump(meta, open(r"E:\deepseek-harness\_probe\candidate-meta.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("done", len(meta), file=sys.stderr)
