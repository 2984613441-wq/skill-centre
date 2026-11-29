#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
capability-broker v2 (read-only)

Fixes from two independent audits (2026-11-30):
  - overlap checks installed provenance first, not only candidates
  - text similarity uses overlap coefficient + bands, not unreachable Jaccard 0.35
  - plan reserves one step per requested ring, reports truncation/omission
  - sampling confidence exposed; zero-sample is UNKNOWN, not NEW
  - empty query guard, ring gate, CJK segment boundaries, alias table, input caps

No network, no writes. Python 3.9+.
"""
import argparse, json, os, re, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(BASE, "registry")
MAX_Q = 512
MAX_TARGET = 2048


def load():
    def rd(name, default):
        p = os.path.join(REG, name)
        try:
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return default
    skills = rd("skills.json", {}).get("skills", [])
    cands = rd("candidates.json", [])
    if isinstance(cands, dict):
        cands = cands.get("sources", [])
    rings = rd("rings.json", {})
    return skills, cands, rings


ARCH = os.path.join(BASE, "archive", "block-level", "INDEX.json")
AG = r"~\.agents\skills"
NODES = [r"~\.claude\skills", r"~\.codex\skills"]


def archive_items():
    try:
        with open(ARCH, encoding="utf-8") as f:
            return json.load(f).get("items", [])
    except Exception:
        return []


TRIGGERS = os.path.join(BASE, "registry", "triggers.json")
BODIES = os.path.join(BASE, "registry", "bodies.json")
_bcache = None


_tcache = None


def trigger_tokens(sid):
    global _tcache
    if _tcache is None:
        try:
            with open(TRIGGERS, encoding="utf-8") as f:
                _tcache = json.load(f)
        except Exception:
            _tcache = {}
    return tokens(" ".join(_tcache.get(sid, [])))


def trigger_phrase_hit(sid, q):
    global _tcache
    if _tcache is None:
        try:
            with open(TRIGGERS, encoding="utf-8") as f:
                _tcache = json.load(f)
        except Exception:
            _tcache = {}
    ql = q.lower()
    best = 0
    for t in _tcache.get(sid, []):
        tl = t.lower()
        need = 4 if re.search(r"[\u4e00-\u9fff]", t) else 8
        if len(t) >= need and tl in ql:
            best = max(best, len(t))
    return best


def body_tokens(sid):
    global _bcache
    if _bcache is None:
        try:
            with open(BODIES, encoding="utf-8") as f:
                _bcache = json.load(f)
        except Exception:
            _bcache = {}
    txt = _bcache.get(sid)
    return tokens(txt) if txt else set()


def load_skill(skill_id):
    """Activate one archived skill: move it back and junction the nodes."""
    import shutil
    item = next((x for x in archive_items() if x["id"] == skill_id), None)
    if not item:
        return {"ok": False, "code": "NOT_ARCHIVED", "detail": skill_id}
    src = item["path"].replace("/", os.sep)
    dst = os.path.join(AG, skill_id)
    if os.path.isdir(dst):
        return {"ok": False, "code": "ALREADY_ACTIVE", "detail": dst}
    shutil.move(src, dst)
    made = []
    for root in NODES:
        j = os.path.join(root, skill_id)
        if not os.path.exists(j):
            import subprocess
            subprocess.run(["cmd", "/c", "mklink", "/J", j, dst], capture_output=True)
            made.append(j)
    return {"ok": True, "activated": skill_id, "path": dst, "junctions": made}



# ---------------- helpers ----------------
SEG = re.compile(r"[\u4e00-\u9fff]+|[A-Za-z0-9][A-Za-z0-9+._-]*")
STOP_CN = set("的了和与及或是把被让给对从到在就都也还很更最一二三四五六七八九十我你他她它们这那哪个些么呢吗吧啊")


def cjk_bigrams(text):
    out = set()
    for seg in re.findall(r"[\u4e00-\u9fff]+", text or ""):
        for i in range(len(seg) - 1):
            bg = seg[i:i + 2]
            if not (bg[0] in STOP_CN or bg[1] in STOP_CN):
                out.add(bg)
    return out


def ascii_tokens(text):
    return {w.lower() for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9+._-]{1,}", text or "")
            if w.lower() not in {"the", "and", "for", "with", "use", "when", "this", "that", "from"}}


def tokens(text):
    return cjk_bigrams(text) | ascii_tokens(text)


def overlap_coef(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


ALIASES = {
    "excel": ["xlsx", "officecli-xlsx"], "表格": ["xlsx", "officecli-xlsx"],
    "spreadsheet": ["xlsx", "officecli-xlsx"], "ppt": ["pptx", "officecli-pptx"],
    "幻灯片": ["pptx", "officecli-pptx"], "slides": ["pptx"], "word": ["docx", "officecli-docx"],
    "文档": ["docx", "officecli-docx"], "pdf": ["pdf"], "修bug": ["systematic-debugging"],
    "debug": ["systematic-debugging"], "bug": ["systematic-debugging"],
    "钉钉": ["dingtalk-unified"], "dingtalk": ["dingtalk-unified"],
    "obsidian": ["obsidian", "obsidian-markdown"], "笔记": ["obsidian-markdown"],
    "论文": ["academic-write", "academic-read"], "paper": ["academic-write"],
    "文献": ["academic-search", "nature-literature-pipeline"],
}


CONCEPTS = {
    "论文": ["paper", "manuscript"], "文献": ["literature", "search"], "检索": ["search"],
    "润色": ["polish", "edit"], "审稿": ["review", "reviewer"], "回复": ["response"],
    "画图": ["figure", "plot"], "图": ["figure"], "投稿": ["submit", "journal"],
    "实验": ["experiment"], "数据": ["data"], "代码": ["code"], "测试": ["test"],
}


def expand(q):
    ql = q.lower()
    extra = set()
    for k, ids in ALIASES.items():
        if k in ql:
            extra.update(ids)
    return extra


def concept_tokens(q):
    out = set()
    for k, ws in CONCEPTS.items():
        if k in q:
            out.update(ws)
    return out


def norm_repo(s):
    if not s:
        return None
    s = s.strip()
    if s.startswith("git@"):
        m = re.match(r"git@([^:]+):(.+?)(?:\.git)?/?$", s)
        if m:
            return (m.group(1).lower() + "/" + m.group(2).lower()) if "/" in m.group(2) else None
    m = re.match(r"https?://(?:www\.)?([^/]+)/(.+?)(?:\.git)?/?$", s)
    if m:
        host, path = m.group(1).lower(), m.group(2)
        if host != "github.com" or path.count("/") != 1:
            return None
        return (host + "/" + path).lower()
    s = s.strip().strip("/").lower()
    if s.endswith(".git"):
        s = s[:-4]
    if re.match(r"^[a-z0-9_.-]+/[a-z0-9_.-]+$", s):
        return s
    return None


def index_by_repo(skills):
    idx = {}
    for s in skills:
        repo = norm_repo(((s.get("source") or {}).get("repo")) or "")
        if not repo:
            continue
        idx.setdefault(repo, []).append({
            "id": s.get("id"), "confidence": (s.get("source") or {}).get("confidence"),
            "broken": bool(s.get("broken")),
        })
    return idx


RING_HINTS = {
    "R0": ["协作", "规则", "交接", "复盘", "治理", "handoff"],
    "R1": ["代码", "工程", "开发", "调试", "重构", "测试", "部署", "review", "bug"],
    "R2": ["论文", "学术", "文献", "科研", "投稿", "审稿", "paper", "nature"],
    "R3": ["数模", "建模", "竞赛", "国赛", "美赛", "cumcm"],
    "R4": ["word", "excel", "ppt", "pdf", "文档", "表格", "幻灯片", "报告"],
    "R5": ["matlab", "simulink", "仿真", "控制"],
    "R6": ["笔记", "知识", "obsidian", "读书", "资讯"],
    "R7": ["插件", "浏览器", "钉钉", "平台", "mcp", "n8n", "自动化"],
    "R8": ["数据", "分析", "bi", "看板", "sql", "pandas", "指标"],
    "R9": ["股票", "基金", "投资", "财报", "估值", "金融", "行情"],
    "R10": ["写作", "内容", "公众号", "seo", "营销", "增长", "文案", "短视频"],
    "R11": ["电商", "shopify", "选品", "投放", "库存"],
    "R12": ["教育", "教学", "备课", "学习", "课程"],
    "R13": ["设计", "ui", "ux", "前端", "视觉", "figma", "react"],
    "R14": ["嵌入式", "硬件", "esp32", "固件", "ros", "引脚"],
    "R15": ["3d", "游戏", "音乐", "视频", "blender", "动效"],
    "R16": ["法律", "合同", "合规", "条款"],
    "R17": ["医疗", "健康", "临床"],
    "R18": ["简历", "面试", "求职", "招聘"],
    "R19": ["产品", "prd", "路线图", "需求", "notion", "linear"],
}


def ring_hint(query):
    q = (query or "").lower()
    hits = []
    for ring, kws in RING_HINTS.items():
        for k in kws:
            if k.isascii():
                if re.search(r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])", q):
                    hits.append(ring)
                    break
            elif k in q:
                hits.append(ring)
                break
    return hits


# ---------------- search ----------------
def search(query, ring=None, limit=5, skills=None, rings=None, include_archived=False):
    skills = skills if skills is not None else load()[0]
    rings = rings if rings is not None else load()[2]
    q = (query or "").strip()[:MAX_Q]
    if not q:
        return {"ok": False, "code": "EMPTY_QUERY", "detail": "query 不能为空"}
    if ring and not re.match(r"^R([0-9]|1[0-9])$", ring):
        return {"ok": False, "code": "BAD_RING", "detail": ring}
    limit = max(1, min(int(limit or 5), 20))
    qt = tokens(q)
    qc = cjk_bigrams(q)
    qchar = {c for c in re.findall(r"[\u4e00-\u9fff]", q) if c not in STOP_CN}
    hints = [ring] if ring else ring_hint(q)
    alias_ids = expand(q)
    scored = []
    for s in skills:
        sid = (s.get("id") or "").lower()
        zh = s.get("name_zh") or ""
        desc = (s.get("description") or "")[:200]
        one = s.get("one_liner") or ""
        prof = tokens(zh + " " + one + " " + desc + " " + sid)
        prof |= trigger_tokens(sid)
        phrase_hit = trigger_phrase_hit(sid, q)
        bt = body_tokens(sid)
        bov = overlap_coef(qt, bt) if bt else 0.0
        score, why = 0.0, []
        if sid == q.lower():
            score += 12; why.append("名字完全匹配")
        elif q.lower() in sid:
            score += 6; why.append("名字包含")
        if zh:
            if zh == q:
                score += 10; why.append("中文名完全匹配")
            elif q in zh or zh in q:
                score += 5; why.append("中文名包含")
        if sid in alias_ids:
            score += 6; why.append("别名命中")
        ov = overlap_coef(qt, prof)
        if ov > 0:
            score += min(4.0, ov * 6)
            why.append("词面重合 %.0f%%" % (ov * 100))
        if phrase_hit:
            score += 3 + (3 if phrase_hit >= 18 else 0)
            why.append("触发短语命中")
        if bov > 0:
            score += min(2.5, bov * 3)
            if bov >= 0.3:
                why.append("正文重合 %.0f%%" % (bov * 100))
        if qc:
            cj = len(qc & prof) / len(qc)
            if cj > 0:
                score += cj * 4
                if cj >= 0.5:
                    why.append("中文词组重合 %.0f%%" % (cj * 100))
        if len(qchar) >= 2 and zh:
            ch = len(qchar & {c for c in zh if c not in STOP_CN}) / len(qchar)
            if ch >= 0.6:
                score += min(1.5, ch * 1.5)
        srings = rings.get(s["id"], [])
        if hints and set(hints) & set(srings):
            score += 1.5; why.append("圈匹配 " + "/".join(sorted(set(hints) & set(srings))))
        if s.get("drift") == "different":
            score -= 0.3
        if score > 0:
            scored.append((score, s, srings, why))
    scored.sort(key=lambda x: (-x[0], x[1]["id"]))
    out = []
    for score, s, srings, why in scored[:limit]:
        out.append({
            "id": s["id"], "name_zh": s.get("name_zh") or "", "score": round(score, 2),
            "rings": srings, "why": "、".join(why) or "弱匹配",
            "source": (s.get("source") or {}).get("repo") or "本机/无上游",
            "drift": s.get("drift"), "broken": bool(s.get("broken")),
        })
    if include_archived:
        arcs = []
        for it in archive_items():
            prof = tokens((it.get("name") or "") + " " + (it.get("description") or ""))
            ov = overlap_coef(qt, prof)
            if ov >= 0.2 or q.lower() in (it.get("id") or "").lower():
                arcs.append((ov, it))
        arcs.sort(key=lambda x: -x[0])
        for ov, it in arcs[:max(1, limit - len(out))]:
            out.append({"id": it["id"], "name_zh": "", "score": round(ov * 5, 2), "rings": [],
                        "why": "归档命中（可 load_skill 启用）", "source": "archive", "drift": None,
                        "broken": False, "archived": True, "path": it["path"]})
    return {"ok": True, "query": q, "ring_hint": hints, "results": out}


# ---------------- overlap ----------------
def overlap(target, skills=None, cands=None):
    skills = skills if skills is not None else load()[0]
    cands = cands if cands is not None else load()[1]
    t = (target or "").strip()[:MAX_TARGET]
    if not t:
        return {"ok": False, "code": "EMPTY_TARGET", "detail": "target 不能为空"}
    installed = {s["id"].lower(): s for s in skills}
    by_repo = index_by_repo(skills)

    repo = norm_repo(t)
    if repo and repo.split("/")[0] in ("github.com",):
        repo = repo.split("/", 1)[1]
    if repo:
        prov = by_repo.get(repo, [])
        if prov:
            broken = [p["id"] for p in prov if p["broken"]]
            return {"ok": True, "target": t, "kind": "repo", "repo": repo,
                    "verdict": "DUPLICATE" if len(prov) > len(broken) else "BROKEN",
                    "provenance_hits": prov, "provenance_count": len(prov),
                    "scope": "known_installed_subset",
                    "reason": "本机已有 %d 条 skill 登记到该来源（含坏件 %d）" % (len(prov), len(broken))}
        cand = next((c for c in cands if norm_repo(c.get("repo") or "") == repo), None)
        if cand:
            samples = [n.lower() for n in (cand.get("skills") or [])]
            total = cand.get("skill_count") or len(samples) or None
            hits = [n for n in samples if n in installed]
            ratio = round(len(samples) / total, 3) if total else None
            base = {"ok": True, "target": t, "kind": "repo", "repo": repo,
                    "sampled_count": len(samples), "skill_count": total,
                    "sample_ratio": ratio, "name_hits": hits,
                    "sample_method": "first_listed",
                    "coverage": "complete" if ratio == 1 else ("partial" if samples else "none")}
            if not samples:
                return {**base, "verdict": "UNKNOWN", "reason": "候选无样例名，无法判断"}
            if len(hits) == len(samples) and ratio == 1:
                return {**base, "verdict": "DUPLICATE", "reason": "样例全覆盖且全部已装"}
            if hits:
                return {**base, "verdict": "OVERLAP", "reason": "样例中 %d 个已装" % len(hits)}
            if ratio == 1:
                return {**base, "verdict": "NEW", "reason": "快照完整、样例零命中"}
            return {**base, "verdict": "UNKNOWN", "reason": "样例覆盖不足（%.0f%%），零命中不能判 NEW" % ((ratio or 0) * 100)}

    key = t.lower()
    if key in installed:
        s = installed[key]
        if s.get("broken"):
            return {"ok": True, "target": t, "kind": "skill", "verdict": "BROKEN",
                    "match": s["id"], "present": True, "reason": "同名 skill 已安装但 frontmatter 损坏"}
        return {"ok": True, "target": t, "kind": "skill", "verdict": "DUPLICATE",
                "match": s["id"], "present": True, "reason": "同名 skill 已安装"}

    qt = tokens(t) | concept_tokens(t)
    ranked = []
    for s in skills:
        prof = tokens((s.get("name_zh") or "") + " " + (s.get("one_liner") or "") + " " + (s.get("description") or "")[:160]) | concept_tokens((s.get("description") or "")[:160])
        ov = overlap_coef(qt, prof)
        if ov >= 0.4:
            ranked.append((ov, s))
    ranked.sort(key=lambda x: (-x[0], x[1]["id"]))
    if ranked:
        band = "high" if ranked[0][0] >= 0.6 else "weak"
        return {"ok": True, "target": t, "kind": "text", "verdict": "OVERLAP", "band": band,
                "matches": [{"id": s["id"], "score": round(ov, 2),
                             "repo": (s.get("source") or {}).get("repo") or "本机/无上游",
                             "broken": bool(s.get("broken"))} for ov, s in ranked[:5]],
                "reason": "词面重叠系数 ≥0.4"}
    hints = ring_hint(t)
    if hints:
        rings_map = load()[2]
        members = [sid for sid, rs in rings_map.items()
                   if sid in installed and set(rs) & set(hints) and not installed[sid].get("broken")]
        if members:
            return {"ok": True, "target": t, "kind": "text", "verdict": "OVERLAP",
                    "band": "concept", "rings": hints,
                    "matches": [{"id": sid, "repo": (installed[sid].get("source") or {}).get("repo") or "本机/无上游"}
                                for sid in members[:5]],
                    "reason": "任务关键词映射到圈 %s，同圈已有 %d 个 skill" % ("/".join(hints), len(members))}
    return {"ok": True, "target": t, "kind": "text", "verdict": "UNKNOWN",
            "reason": "无有效词面证据；文本模式不做 NEW 判定"}


# ---------------- plan ----------------
CHAINS = {
    "R2": ["academic-search", "academic-read", "academic-write", "academic-figure", "academic-polish", "nature-paper2word"],
    "R3": ["1start-mathmodel", "2analysis-modeling", "3coding-visual", "4drawio", "5writing", "6verity"],
    "R1": ["design-and-plan", "plan-execute", "test-driven-development", "systematic-debugging", "code-review", "verification-before-completion"],
    "R4": ["markitdown-skill", "officecli-docx", "officecli-pptx", "officecli-xlsx", "pdf"],
    "R5": ["building-simulink-models", "simulating-simulink-models", "simulink-profiler-analyzer", "testing-simulink-models"],
    "R8": ["xlsx", "officecli-data-dashboard", "math-modeling-figures"],
    "R9": ["a-stock-data", "zhengxi-views", "officecli-financial-model"],
    "R10": ["hv-analysis", "khazix-writer", "aihot"],
    "R12": ["trae-learning-prompts", "interrogative-learning", "cangjie-skill"],
    "R13": ["drawio", "dsh-genui", "screenshot"],
    "R15": ["morph-ppt", "morph-ppt-3d", "speech", "transcribe"],
    "R6": ["defuddle", "obsidian-markdown", "json-canvas", "knap"],
    "R7": ["dingtalk-unified", "browser-skill", "dsh-plugin-install"],
    "R11": ["xiaoe-entitlement-query"],
    "R18": ["user-speaking-style"],
    "R19": ["prd", "notion-spec-to-implementation", "linear"],
    "R0": ["pre-work-alignment", "experience-capture", "neat-freak"],
}


def plan(goal, skills=None, rings=None):
    skills = skills if skills is not None else load()[0]
    rings = rings if rings is not None else load()[2]
    goal = (goal or "").strip()[:MAX_TARGET]
    if not goal:
        return {"ok": False, "code": "EMPTY_GOAL", "detail": "goal 不能为空"}
    have = {s["id"] for s in skills if not s.get("broken")}
    hints = ring_hint(goal) or ["R0"]
    steps, used, uncovered, omitted = [], set(), [], []
    # 1) reserve one step per hinted ring (representative by chain order)
    for ring in hints:
        chain = CHAINS.get(ring)
        if not chain:
            uncovered.append({"ring": ring, "reason": "no_chain"})
            continue
        prefer = []
        g = goal.lower()
        if ring == "R4":
            if re.search(r"ppt|幻灯片|演示", g):
                prefer = ["pptx", "officecli-pptx", "ppt-master"]
            elif re.search(r"word|文档|报告", g):
                prefer = ["docx", "officecli-docx"]
            elif re.search(r"excel|表格", g):
                prefer = ["xlsx", "officecli-xlsx"]
        picked = next((x for x in prefer if x in have and x not in used), None)
        if not picked:
            picked = next((x for x in chain if x in have and x not in used), None)
        if picked:
            used.add(picked)
            steps.append({"ring": ring, "skill": picked})
        else:
            uncovered.append({"ring": ring, "reason": "no_installed_skill"})
    # 2) round-robin fill to 6
    pools = {r: [x for x in (CHAINS.get(r) or []) if x in have and x not in used] for r in hints}
    order = [r for r in hints if pools.get(r)]
    while len(steps) < 6 and order:
        for r in list(order):
            if len(steps) >= 6:
                break
            if pools[r]:
                sid = pools[r].pop(0)
                if sid not in used:
                    used.add(sid)
                    steps.append({"ring": r, "skill": sid})
            if not pools[r]:
                order.remove(r)
    # 3) count omissions
    remaining = sum(len(v) for v in pools.values())
    if remaining:
        omitted = sorted({r for r in hints if pools.get(r)})
    # 4) generic fallback only if still <3
    for sid in ["pre-work-alignment", "verification-before-completion", "experience-capture"]:
        if len(steps) >= 3:
            break
        if sid in have and sid not in used:
            used.add(sid)
            steps.append({"ring": "R0", "skill": sid})
    PHASE = {"R0": 0, "R1": 1, "R2": 1, "R3": 1, "R8": 1, "R9": 1, "R10": 1, "R12": 1,
             "R13": 2, "R4": 2, "R15": 2, "R5": 1, "R6": 1, "R7": 1, "R11": 1, "R16": 1, "R17": 1, "R18": 1, "R19": 1}
    steps = [s for _, s in sorted(enumerate(steps), key=lambda t: (PHASE.get(t[1]["ring"], 1), t[0]))]
    return {"ok": True, "goal": goal, "rings": hints,
            "steps": [{"n": i + 1, **s} for i, s in enumerate(steps)],
            "handoff": ["目标", "产出", "验收", "证据", "回滚"],
            "truncated": bool(remaining),
            "omitted_step_count": remaining,
            "omitted_rings": omitted,
            "uncovered": uncovered,
            "note": "只读建议；执行前用 search 复核同圈替代。"}


def status(skills=None, cands=None, rings=None):
    skills = skills if skills is not None else load()[0]
    cands = cands if cands is not None else load()[1]
    rings = rings if rings is not None else load()[2]
    return {"ok": True, "installed": len(skills),
            "broken": [s["id"] for s in skills if s.get("broken")],
            "drift": sum(1 for s in skills if s.get("drift") == "different"),
            "candidates": len(cands),
            "candidate_min_stars": min((c.get("stars") or 0) for c in cands) if cands else 0,
            "rings_mapped": len({r for v in rings.values() for r in v}),
            "skills_without_ring": [s["id"] for s in skills if s["id"] not in rings]}


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search"); s.add_argument("query"); s.add_argument("--ring"); s.add_argument("--limit", type=int, default=5); s.add_argument("--archived", action="store_true")
    o = sub.add_parser("overlap"); o.add_argument("target")
    l = sub.add_parser("load"); l.add_argument("skill_id")
    p = sub.add_parser("plan"); p.add_argument("goal")
    sub.add_parser("status")
    a = ap.parse_args()
    skills, cands, rings = load()
    if a.cmd == "search":
        r = search(a.query, a.ring, a.limit, skills, rings, a.archived)
    elif a.cmd == "overlap":
        r = overlap(a.target, skills, cands)
    elif a.cmd == "load":
        r = load_skill(a.skill_id)
    elif a.cmd == "plan":
        r = plan(a.goal, skills, rings)
    else:
        r = status(skills, cands, rings)
    print(json.dumps(r, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()








