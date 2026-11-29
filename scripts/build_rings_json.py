#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Parse CAPABILITY-RINGS.md into registry/rings.json (installed id -> [ring ids])."""
import json, os, re

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
txt = open(os.path.join(OUT, "index", "CAPABILITY-RINGS.md"), encoding="utf-8").read()
rings = {}
cur = None
for line in txt.splitlines():
    m = re.match(r"^## (R\d+)\s", line)
    if m:
        cur = m.group(1)
        continue
    if line.startswith("## "):
        cur = None
        continue
    if cur and line.startswith("**现有**："):
        for sid in re.findall(r"`([^`]+)`", line):
            rings.setdefault(sid, []).append(cur)

json.dump(rings, open(os.path.join(OUT, "registry", "rings.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("mapped", len(rings), "skills;", sum(len(v) for v in rings.values()), "memberships")
