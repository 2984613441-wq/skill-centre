#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Render human-facing index / report / README from registry/*.json."""
import json, os, re
from collections import defaultdict, OrderedDict

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(OUT, "registry")

def read_json(name, default=None):
    p = os.path.join(REG, name)
    if not os.path.exists(p):
        return default
    return json.load(open(p, encoding="utf-8"))

skills = read_json("skills.json")["skills"]
sources = read_json("sources.json")["sources"]
stats = read_json("stats.json")

CATS = ["🏆 比赛", "📚 学术论文", "💻 代码", "🛠️ 干活", "🌱 生活"]

# ------- category fallback for skills the Chinese index doesn't know yet
CODE = {"aspnet-core","chatgpt-apps","cli-creator","cloudflare-deploy","gh-address-comments","gh-fix-ci",
        "jupyter-notebook","migrate-to-codex","netlify-deploy","playwright-interactive","render-deploy",
        "security-best-practices","security-ownership-map","security-threat-model","sentry","vercel-deploy",
        "winui-app","yeet","code-review","skill-comply","skill-optimizer","skill-router",
        "skill-security-audit","agent-bus","workflow-guidance","ros-shoot-race-method","filing-bug-reports",
        "prd","sqlite","dsh-plugin-install"}
OFFICE = {"officecli","docx","pdf","pptx","xlsx","minimax-docx","morph-ppt","morph-ppt-3d","ppt-master",
          "ppt-fast-delivery","officecli-academic-paper","officecli-data-dashboard","officecli-financial-model",
          "officecli-pitch-deck","officecli-word-form","officecli-docx","officecli-pptx","officecli-xlsx",
          "paper-spine","nature-paper2word","pdf-image-text-extractor","markitdown-skill","knap"}
COLLAB = {"ai-kingdom","ai-collab-v2","four-node-handoff","project-conversation","skill-selection",
          "skill-list-docx","ai-workbench-entry","source-command-menu","4-role-dev-pipeline",
          "pre-work-alignment","design-and-plan","adaptive-dispatch","capability-dispatch",
          "experience-capture","experience-retrieve","neat-freak","deep-reflect","proposal-discussion",
          "decision-clarity","ascetic-breaker","hv-analysis","zhengxi-views","xiaoe-entitlement-query",
          "ima-skills","picgo-upload","openviking","ruflo","yao-engine","nocobase","distilly","user-speaking-style"}
LIFE = {"aihot","cangjie-skill","interrogative-learning","khazix-writer","trae-learning-prompts",
        "special-language-weak","obsidian","obsidian-headless","obsidian-cli","obsidian-bases",
        "obsidian-markdown","json-canvas","defuddle","github-ip-finder","weread-skills","screenshot",
        "speech","transcribe","notion-knowledge-capture","notion-meeting-intelligence",
        "notion-research-documentation","notion-spec-to-implementation","linear","drawio"}

def derive_cat(r):
    sid = r["id"]
    if r["category"]:
        return r["category"], False
    if sid.startswith(("matlab-", "simulink-", "building-", "simulating-", "specifying-", "testing-", "generate-requirement")):
        return "💻 代码", True
    if sid in CODE or sid.startswith(("gh-", "security-", "skill-")):
        return "💻 代码", True
    if sid in OFFICE:
        return "🛠️ 干活", True
    if sid in COLLAB or sid.startswith(("dsh-", "ai-", "experience-")):
        return "🛠️ 干活", True
    if sid in LIFE:
        return "🌱 生活", True
    return "🛠️ 干活", True

CONF_LABEL = {
    "VERIFIED_LOCAL": "✅ 已核实（安装锁/仓库克隆/用户映射）",
    "REPO_LISTED": "✅ 仓库同名列",
    "CITED": "🔗 正文自称",
    "INFERRED": "🟡 推定（作者/系列/商铺）",
    "MARKETPLACE": "🏪 商铺（无 GitHub）",
    "MARKETPLACE_EXACT": "🏪 插件目录同名",
    "LOCAL": "🏠 无上游记录（本机自建或本地改写）",
    "UNKNOWN": "❔ 未知",
}
SHORT = {"VERIFIED_LOCAL": "✅", "REPO_LISTED": "✅", "CITED": "🔗", "INFERRED": "🟡",
         "MARKETPLACE": "🏪", "MARKETPLACE_EXACT": "🏪", "LOCAL": "🏠", "UNKNOWN": "❔"}
DRIFT = {"identical": "", "different": "Δ"}

def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ")

# ---------------- index
lines = []
lines.append("# Skill 索引（中文 · 上游可溯源版）")
lines.append("")
lines.append("> 生成：2026-11-29 · 由 `scripts/build_index.py` 从 `registry/skills.json` 渲染，勿手改。")
lines.append("> 范围：本机 5 个 Skill 根目录（`.agents` / `.claude` / `.cc-switch` / `.dsh` / `.codex`）的并集，共 **%d** 个。" % stats["total"])
lines.append("> 图例：✅ 已核实 / 🔗 正文自称 / 🟡 推定 / 🏪 商铺 / 🏠 本机自建 / ❔ 未知；**Δ** = 各副本正文不一致（漂移）。")
lines.append("> `†` = 类别由关键词推定（原中文索引未收录）。")
lines.append("")
by_cat = defaultdict(list)
for r in skills:
    c, derived = derive_cat(r)
    r["_cat"], r["_derived"] = c, derived
    by_cat[c].append(r)

ordered = [c for c in CATS if c in by_cat] + [c for c in by_cat if c not in CATS]
for c in ordered:
    rows = sorted(by_cat[c], key=lambda x: (x["subcategory"], x["id"]))
    lines.append("## %s（%d）" % (c, len(rows)))
    lines.append("")
    lines.append("| 中文名 | Skill ID | 干什么 | 上游 | 状态 |")
    lines.append("|---|---|---|---|---|")
    for r in rows:
        cn = esc(r["name_zh"]) or "—"
        if r["_derived"]:
            cn += " †"
        src = r["source"]["repo"]
        if not src and r["source"]["marketplace"]:
            src = "🏪 " + r["source"]["marketplace"]["name"]
        src = src or "—"
        state = SHORT.get(r["source"]["confidence"], "?") + (" Δ" if r["drift"] == "different" else "")
        if r["broken"]:
            state += " ⚠坏"
        lines.append("| %s | `%s` | %s | %s | %s |" % (cn, r["id"], esc(r["one_liner"]) or esc(r["description"][:40]), esc(src), state))
    lines.append("")

lines.append("---")
lines.append("")
lines.append("## 置信度说明")
lines.append("")
for k in ["VERIFIED_LOCAL", "REPO_LISTED", "CITED", "INFERRED", "MARKETPLACE", "LOCAL", "UNKNOWN"]:
    n = sum(1 for r in skills if r["source"]["confidence"] == k)
    if n:
        lines.append("- %s：%d 个" % (CONF_LABEL[k], n))
lines.append("")
lines.append("## 未解决")
lines.append("")
for r in skills:
    if r["source"]["confidence"] == "UNKNOWN":
        lines.append("- `%s`：无安装记录 / 无本地克隆 / 正文无仓库引用" % r["id"])
lines.append("")
open(os.path.join(OUT, "index", "SKILL-INDEX-CN.md"), "w", encoding="utf-8").write("\n".join(lines))

# ---------------- provenance report
rep = []
rep.append("# 上游溯源报告（2026-11-29）")
rep.append("")
rep.append("## 一、总量")
rep.append("")
rep.append("| 指标 | 值 |")
rep.append("|---|---|")
rep.append("| Skill 总数（5 根并集） | %d |" % stats["total"])
rep.append("| 有 GitHub 上游 | %d |" % stats["with_repo"])
rep.append("| 有许可证信息 | %d |" % stats["with_license"])
rep.append("| 上游仓库/商铺 | %d |" % stats["repos"])
rep.append("| 正文漂移（多副本不一致） | %d |" % len(stats["drift"]))
rep.append("| frontmatter 损坏 | %d |" % len(stats["broken"]))
rep.append("")
rep.append("置信度分布：" + "、".join("%s=%d" % (k, v) for k, v in stats["by_confidence"].items()))
rep.append("")
rep.append("## 二、上游仓库 / 商铺")
rep.append("")
rep.append("| 上游 | 许可证 | 技能数 | 提交 | 置信 |")
rep.append("|---|---|---|---|---|")
for key, s in sorted(sources.items(), key=lambda kv: -len(kv[1]["skills"])):
    rep.append("| %s | %s | %d | %s | %s |" % (
        (("[%s](%s)" % (key, s["url"])) if s.get("url") else key),
        s.get("license") or "—", len(s["skills"]), s.get("commit") or "—",
        "/".join(SHORT.get(c, c) for c in s["confidence"])))
rep.append("")
rep.append("## 三、正文漂移（同一 Skill 在不同根目录内容不同）")
rep.append("")
rep.append("共 %d 个。处理建议：先定“规范副本”（canonical_root 字段），其余根目录改为 junction 或按发布清单同步。" % len(stats["drift"]))
rep.append("")
rep.append("```")
for sid in stats["drift"]:
    r = next(x for x in skills if x["id"] == sid)
    hs = {k: v["sha256"][:8] for k, v in r["roots"].items()}
    rep.append("%-38s canonical=%-8s %s" % (sid, r["canonical_root"], "  ".join("%s:%s" % (k, v) for k, v in hs.items())))
rep.append("```")
rep.append("")
rep.append("## 四、frontmatter 损坏（会静默从可选列表消失）")
rep.append("")
for sid in stats["broken"]:
    r = next(x for x in skills if x["id"] == sid)
    rep.append("- `%s`：canonical=%s，%s" % (sid, r["canonical_root"],
               "缺 name" if not r["description"] and not r["name_zh"] else "缺 description/name"))
rep.append("")
rep.append("注：这些条目在 `.agents` 副本里缺 frontmatter，但其他根目录有合法副本；需要以合法副本为准回填。")
rep.append("")
rep.append("## 五、本机自建 / 无上游")
rep.append("")
locals_ = [r for r in skills if r["source"]["confidence"] == "LOCAL"]
rep.append("共 %d 个，未找到可复核上游。若其中有外部来源，请在 `registry/overrides.json` 的 `groups` 补一条并重跑脚本。" % len(locals_))
rep.append("")
rep.append("`" + "`、`".join(sorted(r["id"] for r in locals_)) + "`")
rep.append("")
rep.append("## 六、方法与限制")
rep.append("")
rep.append("- 数据源：5 个 Skill 根目录实扫；`.claude/skill-sources.json`；`.agents/.skill-lock.json`；`.claude/skill-cache/*`（5 个 git clone，含 remote/commit）；`.agents/marketplaces/ponytail`；`.claude/plugins/plugin-directory-cache-v2.json`（3784 条插件记录）；`cc-switch.db` 的 `skills`/`skill_repos` 表；GitHub API 目录列表；公开网页检索。")
rep.append("- 包级哈希 = SKILL.md 的 SHA-256；文件数/字节数按整包统计。junction 会被跟随，所以 `.dsh`/`.codex` 的哈希通常等于其目标。")
rep.append("- 置信度是“证据等级”，不是“正确率”：`REPO_LISTED` 只证明上游仓库有同名目录，不证明本地副本与上游同版本；`INFERRED` 可能错，需抽查。")
rep.append("- 未读 SKILL.md 正文全文，只取 frontmatter + URL；因此“正文自称”可能漏。许可证只读仓库/LISENSE 首行或 frontmatter，未做法务级核对。")
rep.append("- 未联网校验每一个仓库的可达性、分支、最新 commit；`commit` 仅对本地 clone 有效。")
rep.append("")
open(os.path.join(OUT, "reports", "PROVENANCE-20261129.md"), "w", encoding="utf-8").write("\n".join(rep))

print("index + report written")

