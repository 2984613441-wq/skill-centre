#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate SKILLS.md and a sanitized publish copy for the skill-centre git repo."""
import json, os, re, shutil

BASE = r"E:\deepseek-harness\skill-library"
PUB = r"E:\deepseek-harness\skill-centre"
skills = json.load(open(os.path.join(BASE, "registry", "skills.json"), encoding="utf-8"))["skills"]
rings = json.load(open(os.path.join(BASE, "registry", "rings.json"), encoding="utf-8"))
cands = json.load(open(os.path.join(BASE, "registry", "candidates.json"), encoding="utf-8"))
if isinstance(cands, dict):
    cands = cands.get("sources", [])
by_id = {s["id"]: s for s in skills}

R = {}
for sid, rs in rings.items():
    for r in rs:
        R.setdefault(r, []).append(sid)

L = ["# SKILLS — 能力地图（单页版）", "",
     "> 由 registry 自动生成。已装 %d 个 skill，20 个能力圈，候选 %d 个。" % (len(skills), len(cands)), ""]
for ring in sorted(R, key=lambda x: int(x[1:])):
    ids = sorted(set(R[ring]))
    L.append("## %s（%d）" % (ring, len(ids)))
    L.append("")
    L.append("| id | 中文名 | 来源 |")
    L.append("|---|---|---|")
    for sid in ids:
        s = by_id.get(sid)
        if not s:
            continue
        src = (s.get("source") or {}).get("repo") or "本机/无上游"
        L.append("| `%s` | %s | %s |" % (sid, s.get("name_zh") or "", src))
    L.append("")

no_ring = sorted(set(by_id) - set(rings))
L.append("## 未归圈（%d）" % len(no_ring))
L.append("")
L.append("、".join("`%s`" % x for x in no_ring))
L.append("")
L.append("## 候选（%d）" % len(cands))
L.append("")
L.append("| 仓库 | 圈 | ★ | 许可 | SKILL |")
L.append("|---|---|---|---|---|")
for c in sorted(cands, key=lambda x: -(x.get("stars") or 0)):
    L.append("| [%s](https://github.com/%s) | %s | %d | %s | %s |" % (
        c["repo"], c["repo"], c.get("ring", ""), c.get("stars") or 0,
        c.get("license") or "—", c.get("skill_count") or "—"))
open(os.path.join(BASE, "SKILLS.md"), "w", encoding="utf-8").write("\n".join(L))

# publish copy
if os.path.isdir(PUB):
    shutil.rmtree(PUB)
os.makedirs(PUB)
for name in ["SKILLS.md", "README.md"]:
    shutil.copy2(os.path.join(BASE, name), os.path.join(PUB, name))
for d in ["index", "registry", "reports", "broker", "docs", "scripts"]:
    shutil.copytree(os.path.join(BASE, d), os.path.join(PUB, d),
                    ignore=shutil.ignore_patterns("__pycache__", "*.pyc", "_publish"))
for root, dirs, files in os.walk(PUB):
    for f in files:
        if f.endswith((".md", ".json", ".csv", ".py", ".yml", ".yaml")):
            p = os.path.join(root, f)
            try:
                t = open(p, encoding="utf-8").read()
            except Exception:
                continue
            t = t.replace("C:\\Users\\29845", "~").replace("~", "~")
            open(p, "w", encoding="utf-8", newline="\n").write(t)
open(os.path.join(PUB, ".gitignore"), "w").write("__pycache__/\n*.pyc\n_publish/\n_probe/\n")
print("SKILLS.md lines:", len(L), "publish:", PUB)
