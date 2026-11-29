#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build a compact on-demand index for archived block-level skills."""
import json, os, re

BASE = r"E:\deepseek-harness\skill-library"
ARC = os.path.join(BASE, "archive", "block-level")
OUT = os.path.join(ARC, "INDEX.json")
items = []
for d in sorted(os.listdir(ARC)):
    p = os.path.join(ARC, d, "SKILL.md")
    if not os.path.isfile(p):
        continue
    t = open(p, encoding="utf-8", errors="replace").read(4000)
    name = desc = ""
    m = re.search(r"^name:\s*(.+)$", t, re.M)
    if m:
        name = m.group(1).strip().strip('"').strip("'")
    m = re.search(r"^description:\s*(.+)$", t, re.M)
    if m:
        desc = m.group(1).strip().strip('"').strip("'")[:160]
    items.append({"id": d, "name": name or d, "description": desc,
                  "path": os.path.join(ARC, d).replace("\\", "/")})
json.dump({"count": len(items), "items": items}, open(OUT, "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("archive index:", len(items))
