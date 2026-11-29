#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fix ima-skills frontmatter and append new skills to capability rings."""
import json, os, re, subprocess, sys

IMA = [
    r"~\.agents\skills\ima-skills\SKILL.md",
    r"~\.claude\skills\ima-skills\SKILL.md",
]
RINGS_MD = r"E:\deepseek-harness\skill-library\index\CAPABILITY-RINGS.md"
RINGS_JSON = r"E:\deepseek-harness\skill-library\registry\rings.json"

R1 = ["mp-code-review", "mp-codebase-design", "mp-diagnosing-bugs", "mp-implement",
      "code-review-and-quality", "debugging-and-error-recovery", "documentation-and-adrs",
      "simplify-codebase", "test-value"]
R6 = ["graphify"]
R10 = ["humanizer", "ai-visibility", "backlink-check", "competitor-gap", "content-brief",
       "keyword-research", "rank-tracking", "seo-audit", "seo-vs-ads"]
R13 = ["taste-skill", "unslop", "archify", "archify-review", "archify-tuning", "archify-pr"]
R15 = ["directing-stickman-videos"]
ADD = {"R1": R1, "R6": R6, "R10": R10, "R13": R13, "R15": R15}

# 1) ima frontmatter
for p in IMA:
    if not os.path.exists(p):
        continue
    text = open(p, encoding="utf-8").read()
    if 'description: ""' not in text:
        print("skip ima (already fixed):", p)
        continue
    text = text.replace('description: ""',
                        'description: "IMA notes & knowledge base management (read, write, search)"', 1)
    open(p, "w", encoding="utf-8", newline="\n").write(text)
    print("fixed ima:", p)

# 2) rings markdown
lines = open(RINGS_MD, encoding="utf-8").read().splitlines()
cur = None
changed = {}
for i, line in enumerate(lines):
    m = re.match(r"^## (R\d+)\s", line)
    if m:
        cur = m.group(1)
        continue
    if line.startswith("## "):
        cur = None
        continue
    if cur in ADD and line.startswith("**现有**："):
        ids = ADD[cur]
        for sid in ids:
            token = "`" + sid + "`"
            if token not in line:
                line = line.rstrip() + "、" + token
        lines[i] = line
        changed[cur] = len(ids)
open(RINGS_MD, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("rings updated:", changed)

# 3) rebuild rings.json
subprocess.run([sys.executable, "-B", r"E:\deepseek-harness\skill-library\scripts\build_rings_json.py"], check=True)
