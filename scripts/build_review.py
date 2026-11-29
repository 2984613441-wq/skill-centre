#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Render a suitability review for all high-star candidates (no install)."""
import json, os
from datetime import date

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cands = json.load(open(os.path.join(OUT, "registry", "new-sources.json"), encoding="utf-8"))["sources"]
meta = json.load(open(r"E:\deepseek-harness\_probe\candidate-meta.json", encoding="utf-8"))
installed = {s["id"] for s in json.load(open(os.path.join(OUT, "registry", "skills.json"), encoding="utf-8"))["skills"]}
TODAY = date(2026, 11, 29)

SEC = {"zhaoxuya520/reverse-skill", "SnailSploit/Claude-Red", "mukul975/Anthropic-Cybersecurity-Skills"}
HUGE = 400

def days_ago(d):
    try:
        y, m, dd = map(int, d[:10].split("-"))
        return (TODAY - date(y, m, dd)).days
    except Exception:
        return None

def overlap(c):
    names = {x.lower() for x in c.get("skills") or []}
    return sorted(names & installed)

def verdict(c):
    m = meta.get(c["repo"]) or {}
    d = days_ago(m.get("pushed") or "")
    if m.get("archived"):
        return "不采用", "仓库已归档"
    if d is not None and d > 365:
        return "观望", "超过一年未更新（%d 天）" % d
    if not c.get("license"):
        return "观望", "无 LICENSE 文件（默认保留所有权利）"
    if (c.get("skill_count") or 0) > HUGE:
        return "试用·挑子集", "SKILL.md %d 个，全装会淹没现有库" % c["skill_count"]
    if c["ring"] in ("R16", "R17"):
        return "初筛专用", "法律/医疗只做资料整理，不输出专业结论"
    if c["repo"] in SEC:
        return "授权测试", "攻防双用途，只做授权测试"
    ov = overlap(c)
    if len(ov) >= 2:
        return "观望·重叠", "与已装重名 %d 个：%s" % (len(ov), "、".join(ov[:4]))
    if c["stars"] >= 10000:
        return "可先试用", "S/A 级、许可清晰、近期有更新"
    return "可试用（小）", "B 级，先小范围试"

rows = []
for c in cands:
    m = meta.get(c["repo"]) or {}
    v, why = verdict(c)
    rows.append({**c, "pushed": (m.get("pushed") or "")[:10], "days": days_ago(m.get("pushed") or ""),
                 "verdict": v, "why": why, "overlap": overlap(c)})

order = {"可先试用": 0, "可试用（小）": 1, "试用·挑子集": 2, "观望·重叠": 3, "观望": 4,
         "初筛专用": 5, "授权测试": 6, "不采用": 7}
rows.sort(key=lambda r: (order.get(r["verdict"], 9), -r["stars"]))

by_ring = {}
for r in rows:
    by_ring.setdefault(r["ring"], []).append(r)

L = []
L.append("# 候选 skill 适用性初筛（2026-11-29）")
L.append("")
L.append("> 只做初筛：**没有安装、没有读全文、没有试用**。判断依据是仓库元数据（★、最近推送、许可证、SKILL 数）与已装库的重名比对。")
L.append("> 你要判断“合不合适”，先过下面 5 个问题，再看每圈的表。")
L.append("")
L.append("## 先问自己 5 个问题")
L.append("")
L.append("1. **我做不做这类工作？** 圈再热，不用就是负担。")
L.append("2. **它补的是缺口还是重复？** 表里 `重叠` 列会标出与已装重名的 skill。")
L.append("3. **许可能不能接受？** 无 LICENSE = 默认保留所有权利，只能本地自用；AGPL 商用要单独评估。")
L.append("4. **依赖我有没有？** API key、Blender、ffmpeg、Figma token、数据库……装之前先看 `fills/note`。")
L.append("5. **我愿意维护吗？** 1000+ 个 SKILL.md 的仓库，全装等于给自己加一个垃圾场。")
L.append("")
L.append("## 总览")
L.append("")
from collections import Counter
cnt = Counter(r["verdict"] for r in rows)
L.append("| 判断 | 数量 | 含义 |")
L.append("|---|---|---|")
mean = {"可先试用": "S/A 级、许可清晰、近期更新，值得先装 1-2 个", "可试用（小）": "B 级，小范围试",
        "试用·挑子集": "体量大，只挑需要的子目录", "观望·重叠": "与已装重名，先比对再决定",
        "观望": "停更或许可不明", "初筛专用": "法律/医疗，只做整理", "授权测试": "攻防双用途", "不采用": "归档/不可用"}
for k, v in cnt.most_common():
    L.append("| %s | %d | %s |" % (k, v, mean.get(k, "")))
L.append("")

for ring in sorted(by_ring):
    L.append("## %s（%d）" % (ring, len(by_ring[ring])))
    L.append("")
    L.append("| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |")
    L.append("|---|---|---|---|---|---|---|")
    for r in by_ring[ring]:
        lic = r.get("license") or "—"
        upd = r.get("pushed") or "—"
        if r.get("days") is not None:
            upd += "（%dd）" % r["days"]
        L.append("| [%s](https://github.com/%s) | %d %s | %s | %s | %s | %s | **%s**：%s |" % (
            r["repo"], r["repo"], r["stars"], r.get("tier", ""), upd, lic,
            r.get("skill_count") or "—", r["fills"], r["verdict"], r["why"]))
    L.append("")

L.append("## 建议先看的 12 个")
L.append("")
first = [r for r in rows if r["verdict"] == "可先试用"][:12]
for i, r in enumerate(first, 1):
    L.append("%d. [%s](https://github.com/%s) — %d★，%d 个 SKILL.md，补：%s。" % (
        i, r["repo"], r["repo"], r["stars"], r.get("skill_count") or 0, r["fills"]))
L.append("")
L.append("## 需要条件或暂不采用")
L.append("")
for r in rows:
    if r["verdict"] in ("观望", "观望·重叠", "初筛专用", "授权测试", "不采用"):
        L.append("- **%s**（%s）：%s" % (r["repo"], r["verdict"], r["why"]))
L.append("")
L.append("## 方法限制")
L.append("")
L.append("- `更新` 是 GitHub `pushed_at`，不等于“有人维护”；`SKILL` 数是仓库里 SKILL.md 的文件数，含嵌套与重复。")
L.append("- `重叠` 只比对候选仓库的样例 skill 名与已装 189 个 id，可能漏。")
L.append("- 没读 README 全文、没跑过、没审计依赖；判断是初筛，不是结论。")
L.append("- 你圈定“要试”的之后，再逐个做：读 README → SkillSpector/安全审计 → 挑子集安装 → 单节点试用 → 再决定是否进共享库。")
L.append("")

open(os.path.join(OUT, "reports", "CANDIDATE-REVIEW-20261129.md"), "w", encoding="utf-8").write("\n".join(L))
print("review written, candidates:", len(rows), "counts:", dict(cnt))
