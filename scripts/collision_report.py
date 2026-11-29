#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""skill-clash style collision scoring: trigger words 60% + full description 40%."""
import json, os, re

BASE = r"E:\deepseek-harness\skill-library"
skills = json.load(open(os.path.join(BASE, "registry", "skills.json"), encoding="utf-8"))["skills"]

STOP = set("""the and for use when with your you this that from into any all are can will its their them then than not but has have was were been being using used user users skill skills file files work working task tasks should must need needs based also such each other more most only just like make makes made get gets set sets add adds way ways one two via per out off over under between within without about after before while where which who whom what how why does did doing done new old same different specific general common often usually including include includes provide provides ensure ensures help helps support supports allow allows enable enables create creates creating generate generates build builds run runs read reads write writes check checks review reviews analyze analyzes apply applies turn turns convert converts extract extracts""".split())

def toks(t):
    return {w for w in re.findall(r"[a-z][a-z0-9\-]{2,}|[\u4e00-\u9fff]{2,}", (t or "").lower()) if w not in STOP}

def trigger_tokens(desc):
    d = desc or ""
    parts = re.split(r"(?<=[.!?。！？])\s*", d)
    trig = [p for p in parts if re.search(r"when|trigger|use (this|it)|用于|触发|当用户|场景", p, re.I)]
    if not trig:
        trig = parts[:2]
    return toks(" ".join(trig)) or toks(d[:200])

def ov(a, b):
    return len(a & b) / min(len(a), len(b)) if a and b else 0.0

rows = [(s["id"], toks(s.get("description")), trigger_tokens(s.get("description"))) for s in skills]
pairs = []
for i in range(len(rows)):
    for j in range(i + 1, len(rows)):
        a, b = rows[i], rows[j]
        if min(len(a[1]), len(b[1])) < 6:
            continue
        score = 0.6 * ov(a[2], b[2]) + 0.4 * ov(a[1], b[1])
        if score >= 0.55:
            pairs.append((round(score, 2), round(ov(a[2], b[2]), 2), round(ov(a[1], b[1]), 2), a[0], b[0]))
pairs.sort(reverse=True)
for x in pairs[:30]:
    print("%.2f (trig %.2f / desc %.2f)  %-30s %s" % x)
print("TOTAL", len(pairs))
json.dump([{"score": p[0], "trigger": p[1], "desc": p[2], "a": p[3], "b": p[4]} for p in pairs],
          open(os.path.join(BASE, "registry", "collision-report.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
