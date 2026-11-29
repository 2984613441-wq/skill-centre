#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assign batch-2 skills to the ring of their source repo, then refresh rings.json."""
import json, os, re, subprocess, sys

BASE = r"E:\deepseek-harness\skill-library"
MD = os.path.join(BASE, "index", "CAPABILITY-RINGS.md")
manifest = json.load(open(os.path.join(BASE, "registry", "install-batch2-20261130.json"), encoding="utf-8"))
cands = json.load(open(os.path.join(BASE, "registry", "candidates.json"), encoding="utf-8"))
if isinstance(cands, dict):
    cands = cands.get("sources", [])
ring_of = {c["repo"]: c["ring"] for c in cands}

by_ring = {}
for r in manifest:
    if r.get("status") not in ("installed", "renamed"):
        continue
    ring = ring_of.get(r.get("repo"))
    if ring and r.get("target"):
        by_ring.setdefault(ring, []).append(r["target"])

lines = open(MD, encoding="utf-8").read().splitlines()
cur, changed = None, {}
for i, line in enumerate(lines):
    m = re.match(r"^## (R\d+)\s", line)
    if m:
        cur = m.group(1)
        continue
    if line.startswith("## "):
        cur = None
        continue
    if cur in by_ring and line.startswith("**现有**："):
        for sid in by_ring[cur]:
            token = "`" + sid + "`"
            if token not in line:
                line = line.rstrip() + "、" + token
        lines[i] = line
        changed[cur] = len(by_ring[cur])
open(MD, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
subprocess.run([sys.executable, "-B", os.path.join(BASE, "scripts", "build_rings_json.py")], check=True)
print("assigned:", changed)
