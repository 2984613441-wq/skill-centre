#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate disambiguation and drift reconciliation reports (read-only)."""
import json, os, re, sys
from itertools import combinations

BASE = r"E:\deepseek-harness\skill-library"
sys.path.insert(0, os.path.join(BASE, "broker"))
import capability_broker as cb

skills = json.load(open(os.path.join(BASE, "registry", "skills.json"), encoding="utf-8"))["skills"]
rings = json.load(open(os.path.join(BASE, "registry", "rings.json"), encoding="utf-8"))
by_id = {s["id"]: s for s in skills}

# ---------- disambiguation ----------
R = {}
for sid, rs in rings.items():
    for r in rs:
        R.setdefault(r, []).append(sid)

pairs = []
for ring, ids in R.items():
    ids = [i for i in ids if i in by_id and not by_id[i].get("broken")]
    for a, b in combinations(sorted(set(ids)), 2):
        ta = cb.tokens((by_id[a].get("name_zh") or "") + " " + (by_id[a].get("description") or "")[:200])
        tb = cb.tokens((by_id[b].get("name_zh") or "") + " " + (by_id[b].get("description") or "")[:200])
        ov = cb.overlap_coef(ta, tb)
        if ov >= 0.38:
            pairs.append((round(ov, 2), ring, a, b))
pairs.sort(reverse=True)
seen = set()
top = []
for ov, ring, a, b in pairs:
    if (a, b) in seen:
        continue
    seen.add((a, b))
    top.append((ov, ring, a, b))
    if len(top) >= 20:
        break

L = ["# 消歧清单（2026-11-30）", "",
     "> 同圈内描述重叠系数 ≥0.38 的前 20 对。只给改法，未改任何 SKILL.md。", "",
     "| # | 圈 | A | B | 重叠 | 建议 |", "|---|---|---|---|---|---|"]
for i, (ov, ring, a, b) in enumerate(top, 1):
    L.append("| %d | %s | `%s` | `%s` | %.2f | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |" % (i, ring, a, b, ov))
L += ["", "## 改法", "",
      "1. 先定主用：同圈同功能只留一个主入口，另一个标“替代/仅当…”。",
      "2. 描述里加互斥句：`Use when …` / `Do NOT use for …`，把对方的触发词写进反例。",
      "3. 改完用 broker `check_overlap` 复测，目标是把重叠系数压到 0.25 以下。",
      "4. 一次只改 5 对，改完观察一周再继续。"]
open(os.path.join(BASE, "reports", "DISAMBIGUATION-20261130.md"), "w", encoding="utf-8").write("\n".join(L))

# ---------- drift ----------
drift = [s for s in skills if s.get("drift") == "different"]
D = ["# 漂移收口清单（2026-11-30）", "",
     "> 同一 id 在不同根下正文不一致（按 SKILL.md 的 SHA-256）。未改任何文件。", "",
     "| id | 副本数 | 根（哈希前 8） | 建议 canonical |", "|---|---|---|---|"]
for s in sorted(drift, key=lambda x: -(x.get("root_count") or 0)):
    roots = s.get("roots") or {}
    desc = "；".join("%s:%s" % (r, (v.get("sha256") or "")[:8]) for r, v in roots.items())
    D.append("| `%s` | %d | %s | %s |" % (s["id"], len(roots), desc, s.get("canonical_root") or "agents"))
D += ["", "## 收口规则", "",
      "1. canonical 默认 `.agents`（共享库）；`.claude` 若是真实副本，改为 junction 指向 `.agents`。",
      "2. 只对“正文不同但功能相同”的收口；名字相同、内容不同且是上游不同版本的，先记 `REPO_LISTED` 差异，不强行合并。",
      "3. 每次收 10 个：备份 → 覆盖副本 → 重扫哈希 → 确认 `drift=identical`。",
      "4. 全部收完后重跑 `build_registry.py`，`drift` 应为 0。"]
open(os.path.join(BASE, "reports", "DRIFT-PLAN-20261130.md"), "w", encoding="utf-8").write("\n".join(D))
print("pairs:", len(top), "drift:", len(drift))
