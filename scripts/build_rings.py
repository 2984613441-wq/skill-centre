#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Render index/CAPABILITY-RINGS.md: composite capability circles from the registry."""
import json, os
from collections import Counter, OrderedDict

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = json.load(open(os.path.join(OUT, "registry", "skills.json"), encoding="utf-8"))["skills"]
by_id = {s["id"]: s for s in skills}

RINGS = [
    ("R0 协作与治理内核", "本机自建", [
        "ai-collab-v2", "ai-kingdom", "four-node-handoff", "project-conversation", "skill-selection",
        "ai-workbench-entry", "source-command-menu", "4-role-dev-pipeline", "pre-work-alignment",
        "design-and-plan", "adaptive-dispatch", "capability-dispatch", "experience-capture",
        "experience-retrieve", "neat-freak", "deep-reflect", "proposal-discussion", "decision-clarity",
        "ascetic-breaker", "skill-comply", "skill-optimizer", "skill-router", "skill-security-audit",
        "workflow-guidance", "skill-list-docx", "filing-bug-reports", "using-skills", "using-superpowers", "writing-skills", "skill-creator", "skill-issue"],
     "把「想清楚 → 派活 → 交接 → 沉淀」固定成流程；让其他七个圈不靠临场发挥。",
     "project-conversation → four-node-handoff → experience-capture → neat-freak"),
    ("R1 软件工程交付", "openai/skills + obra/superpowers + DietrichGebert/ponytail", [
        "design-and-plan", "plan-execute", "test-driven-development", "systematic-debugging", "code-review",
        "receiving-code-review", "verification-before-completion", "finishing-a-development-branch",
        "using-git-worktrees", "dispatching-parallel-agents", "ponytail", "ponytail-review", "ponytail-debt",
        "ponytail-audit", "ponytail-gain", "ponytail-help", "karpathy-guidelines", "cli-creator",
        "aspnet-core", "winui-app", "chatgpt-apps", "jupyter-notebook", "gh-address-comments", "gh-fix-ci",
        "yeet", "security-best-practices", "security-threat-model", "security-ownership-map", "prd",
        "migrate-to-codex", "playwright-interactive", "screenshot", "linear", "sentry", "cloudflare-deploy",
        "netlify-deploy", "render-deploy", "vercel-deploy", "ros-shoot-race-method", "define-goal", "reverse-engineer-anything", "dev-expert__skillhub"],
     "从设计、TDD、调试、审查、验证到合并与部署，一条链都能落到具体 skill，而不是只有「会写代码」。",
     "design-and-plan → plan-execute → test-driven-development → systematic-debugging → code-review → verification-before-completion → finishing-a-development-branch → vercel-deploy"),
    ("R2 学术论文全链路", "Yuan1z0825/nature-skills + 本机 paper-spine", [
        "academic-search", "academic-cite", "academic-read", "academic-write", "academic-polish",
        "academic-figure", "academic-review", "academic-response", "academic-data", "academic-ppt",
        "nature-downloader", "nature-ref-verifier", "nature-paper-xray", "nature-paper-card",
        "nature-paper-trans", "nature-literature-pipeline", "nature-statistics", "nature-paper2word",
        "nature-image2ppt", "nature-shared", "nature-proposal-writer", "paper-spine"],
     "检索 → 精读 → 写作 → 配图 → 润色 → 审稿 → 回复 → 转 Word/PPT，一条龙；这是最完整的复合圈。",
     "academic-search → academic-read → academic-write → academic-figure → academic-polish → academic-review → academic-response → nature-ref-verifier → nature-paper2word"),
    ("R3 数学建模竞赛", "jihe520/MathModelAgent", [
        "1start-mathmodel", "2analysis-modeling", "3coding-visual", "4drawio", "5writing", "6verity",
        "math-modeling-algorithms", "math-modeling-code-library", "math-modeling-figures",
        "math-modeling-prompt-templates", "math-modeling-prompts", "math-modeling-thinking",
        "math-auto-max", "paper-figure-mining"],
     "按前缀数字就是流水线顺序：选题分析→建模→代码→图→论文→验收；配套算法/代码/出图/提示词工具箱。",
     "1start-mathmodel → 2analysis-modeling → 3coding-visual → 4drawio → 5writing → 6verity"),
    ("R4 办公与文档生产", "anthropics/skills + iOfficeAI/OfficeCLI + 本机", [
        "docx", "xlsx", "pptx", "pdf", "officecli", "officecli-docx", "officecli-xlsx", "officecli-pptx",
        "officecli-academic-paper", "officecli-data-dashboard", "officecli-financial-model",
        "officecli-pitch-deck", "officecli-word-form", "minimax-docx", "ppt-master", "morph-ppt",
        "morph-ppt-3d", "ppt-fast-delivery", "markitdown-skill", "pdf-image-text-extractor", "drawio",
        "knap", "picgo-upload", "wps-office-suite__skillhub"],
     "Word/Excel/PPT/PDF 的读写改 + 场景化（论文、看板、财务模型、融资 deck、表单）+ 动效/3D + 格式转换。",
     "markitdown-skill → docx/officecli-docx → pptx/ppt-master → morph-ppt → picgo-upload"),
    ("R5 MATLAB/Simulink 仿真工程", "matlab/simulink-agentic-toolkit", [
        "matlab-debugging", "matlab-review-code", "matlab-testing", "matlab-create-live-script",
        "matlab-install-products", "matlab-list-products", "building-simulink-models",
        "simulating-simulink-models", "simulink-debug-commandline", "simulink-interactions",
        "simulink-profile-initialization", "simulink-profiler-analyzer", "simulink-solver-profiler-analyzer",
        "testing-simulink-models", "specifying-mbd-algorithms", "specifying-plant-models",
        "generate-requirement-drafts"],
     "MathWorks 官方 agentic toolkit：建模型→跑仿真→找瓶颈→写测试→出需求规格，覆盖 MBD 闭环。",
     "building-simulink-models → simulating-simulink-models → simulink-profiler-analyzer → testing-simulink-models → generate-requirement-drafts"),
    ("R6 知识与生活", "kepano/obsidian-skills + openai/skills + 本机", [
        "obsidian", "obsidian-cli", "obsidian-bases", "obsidian-markdown", "obsidian-headless", "json-canvas",
        "defuddle", "weread-skills", "aihot", "github-ip-finder", "cangjie-skill", "interrogative-learning",
        "trae-learning-prompts", "khazix-writer", "zhengxi-views", "hv-analysis", "special-language-weak",
        "speech", "transcribe", "user-speaking-style", "a-stock-data"],
     "笔记/画布/网页提取/读书/资讯/学习/写作/语音；把输入与输出都接到日常。",
     "defuddle → obsidian-markdown → json-canvas；weread-skills → cangjie-skill → khazix-writer"),
    ("R7 平台与外部系统扩展", "DSH 生态 + 腾讯/钉钉/SkillHub + 本机", [
        "dsh-genui", "dsh-plugin-install", "ruflo", "agent-bus", "browser-skill", "dingtalk-unified",
        "openviking", "yao-engine", "nocobase", "modlens", "distilly", "xiaoe-entitlement-query",
        "ima-skills", "notion-knowledge-capture", "notion-meeting-intelligence",
        "notion-research-documentation", "notion-spec-to-implementation", "openai-docs"],
     "把能力接到 DSH 本体（插件/GUI/多 agent）、浏览器、钉钉、Notion、低代码与各商铺。",
     "dsh-plugin-install → dsh-genui；browser-skill → dingtalk-unified/notion-*"),
]

lines = []
lines.append("# 复合能力圈（2026-11-29）")
lines.append("")
lines.append("> 由 `scripts/build_rings.py` 从 `registry/skills.json` 生成。这里的「圈」不是新目录，而是**跨仓库组合出的可交付能力**。")
lines.append("> 每个圈都标了主要上游；成员与许可证见 [`registry/skills.json`](../registry/skills.json)。")
lines.append("")

covered = set()
for title, upstream, ids, why, chain in RINGS:
    present = [i for i in ids if i in by_id]
    missing = [i for i in ids if i not in by_id]
    covered.update(present)
    repos = Counter(by_id[i]["source"]["repo"] or (by_id[i]["source"]["marketplace"] or {}).get("name") or "本机/无上游"
                    for i in present)
    lines.append("## %s（%d）" % (title, len(present)))
    lines.append("")
    lines.append("**上游**：%s" % upstream)
    lines.append("")
    lines.append("**为什么算一个圈**：%s" % why)
    lines.append("")
    lines.append("**典型链条**：`%s`" % chain)
    lines.append("")
    lines.append("| Skill | 中文名 | 上游 | 置信 |")
    lines.append("|---|---|---|---|")
    for i in present:
        s = by_id[i]
        src = s["source"]["repo"] or ((s["source"]["marketplace"] or {}).get("name")) or "本机/无上游"
        lines.append("| `%s` | %s | %s | %s |" % (i, s["name_zh"] or "—", src,
                                                   {"VERIFIED_LOCAL": "✅", "REPO_LISTED": "✅", "CITED": "🔗",
                                                    "INFERRED": "🟡", "MARKETPLACE": "🏪", "LOCAL": "🏠"}.get(s["source"]["confidence"], "?")))
    lines.append("")
    if missing:
        lines.append("> 未安装：`" + "`、`".join(missing) + "`")
        lines.append("")

rest = [s for s in skills if s["id"] not in covered and s["id"] != "_references"]
if rest:
    lines.append("## 未归圈（%d）" % len(rest))
    lines.append("")
    lines.append("这些 Skill 尚未分配到上面的复合链，保留在库里按单点用：")
    lines.append("")
    lines.append("`" + "`、`".join(sorted(s["id"] for s in rest)) + "`")
    lines.append("")

lines.append("## 圈与圈怎么叠加")
lines.append("")
lines.append("- **R2 + R4**：论文写完直接转 Word（`nature-paper2word`）或组会 PPT（`academic-ppt` / `ppt-master`）。")
lines.append("- **R3 + R4**：数模论文的图（`math-modeling-figures` / `4drawio`）直接进 LaTeX/Typst（`5writing`），再出 PDF/Word。")
lines.append("- **R1 + R7**：工程做完直接部署（`vercel-deploy` / `cloudflare-deploy`），用 `gh-fix-ci` 盯 CI。")
lines.append("- **R0 + 任意圈**：任何圈开工前用 `pre-work-alignment` / `design-and-plan`，收尾用 `experience-capture` + `neat-freak`。")
lines.append("")
open(os.path.join(OUT, "index", "CAPABILITY-RINGS.md"), "w", encoding="utf-8").write("\n".join(lines))
print("rings written; rings=%d covered=%d rest=%d" % (len(RINGS), len(covered), len(rest)))

