#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Render the expanded capability map (20 rings) + cross-ring influence matrix."""
import json, os
from collections import OrderedDict

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = json.load(open(os.path.join(OUT, "registry", "skills.json"), encoding="utf-8"))["skills"]
by_id = {s["id"]: s for s in skills}
newdoc = json.load(open(os.path.join(OUT, "registry", "new-sources.json"), encoding="utf-8"))
new = newdoc["sources"]
cand_by_ring = {}
for c in new:
    cand_by_ring.setdefault(c["ring"], []).append(c)

RINGS = [
    # id, name, layer, purpose, existing ids, upstream summary, inputs, outputs
    ("R0", "协作与治理内核", "内核", "把「想清楚 → 派活 → 交接 → 沉淀」固定成流程。",
     ["ai-collab-v2","ai-kingdom","four-node-handoff","project-conversation","skill-selection","ai-workbench-entry",
      "source-command-menu","4-role-dev-pipeline","pre-work-alignment","design-and-plan","adaptive-dispatch",
      "capability-dispatch","experience-capture","experience-retrieve","neat-freak","deep-reflect",
      "proposal-discussion","decision-clarity","ascetic-breaker","skill-comply","skill-optimizer",
      "skill-router","skill-security-audit","workflow-guidance","skill-list-docx","filing-bug-reports",
      "using-skills","using-superpowers","writing-skills","skill-creator","skill-issue","find-skills","define-goal"],
     "本机自建 + obra/superpowers", [], ["全部"]),

    ("R1", "软件工程交付", "内核", "设计→TDD→调试→审查→验证→合并/部署，一条链落到具体 skill。",
     ["plan-execute","test-driven-development","systematic-debugging","code-review","receiving-code-review",
      "verification-before-completion","finishing-a-development-branch","using-git-worktrees",
      "dispatching-parallel-agents","ponytail","ponytail-review","ponytail-debt","ponytail-audit",
      "ponytail-gain","ponytail-help","karpathy-guidelines","cli-creator","aspnet-core","winui-app",
      "chatgpt-apps","jupyter-notebook","gh-address-comments","gh-fix-ci","yeet","security-best-practices",
      "security-threat-model","security-ownership-map","migrate-to-codex","playwright-interactive","screenshot",
      "sentry","cloudflare-deploy","netlify-deploy","render-deploy","vercel-deploy","ros-shoot-race-method",
      "reverse-engineer-anything","dev-expert__skillhub"],
     "openai/skills + obra/superpowers + ponytail", ["R0", "R5", "R14"], ["R7", "R13", "R15", "R19"]),

    ("R2", "学术研究全链路", "专业生产", "检索→精读→写作→配图→润色→审稿→回复→转 Word/PPT。",
     ["academic-search","academic-cite","academic-read","academic-write","academic-polish","academic-figure",
      "academic-review","academic-response","academic-data","academic-ppt","nature-downloader",
      "nature-ref-verifier","nature-paper-xray","nature-paper-card","nature-paper-trans",
      "nature-literature-pipeline","nature-statistics","nature-paper2word","nature-image2ppt",
      "nature-shared","nature-proposal-writer","paper-spine"],
     "Yuan1z0825/nature-skills", ["R8"], ["R4", "R13", "R15"]),

    ("R3", "数学建模竞赛", "专业生产", "按前缀数字就是流水线：选题→建模→代码→图→论文→验收。",
     ["1start-mathmodel","2analysis-modeling","3coding-visual","4drawio","5writing","6verity",
      "math-modeling-algorithms","math-modeling-code-library","math-modeling-figures",
      "math-modeling-prompt-templates","math-modeling-prompts","math-modeling-thinking","math-auto-max",
      "paper-figure-mining"],
     "jihe520/MathModelAgent", ["R0"], ["R4", "R8", "R13"]),

    ("R4", "办公与文档生产", "专业生产", "Word/Excel/PPT/PDF 的读写改 + 场景化 + 格式转换。",
     ["docx","xlsx","pptx","pdf","officecli","officecli-docx","officecli-xlsx","officecli-pptx",
      "officecli-academic-paper","officecli-data-dashboard","officecli-financial-model",
      "officecli-pitch-deck","officecli-word-form","minimax-docx","ppt-master","ppt-fast-delivery",
      "morph-ppt","morph-ppt-3d","markitdown-skill","pdf-image-text-extractor","knap","drawio"],
     "anthropics/skills + iOfficeAI/OfficeCLI", ["R2", "R3", "R8", "R9", "R10", "R19"], ["R10", "R15"]),

    ("R5", "MATLAB/Simulink 仿真", "专业生产", "建模型→跑仿真→找瓶颈→写测试→出需求规格，覆盖 MBD 闭环。",
     ["matlab-debugging","matlab-review-code","matlab-testing","matlab-create-live-script",
      "matlab-install-products","matlab-list-products","building-simulink-models","simulating-simulink-models",
      "simulink-debug-commandline","simulink-interactions","simulink-profile-initialization",
      "simulink-profiler-analyzer","simulink-solver-profiler-analyzer","testing-simulink-models",
      "specifying-mbd-algorithms","specifying-plant-models","generate-requirement-drafts"],
     "matlab/simulink-agentic-toolkit", ["R14"], ["R1", "R14"]),

    ("R6", "知识管理", "生活/平台", "笔记、画布、网页提取、读书、资讯、第二大脑。",
     ["obsidian","obsidian-cli","obsidian-bases","obsidian-markdown","obsidian-headless","json-canvas",
      "defuddle","weread-skills","aihot","github-ip-finder","knap"],
     "kepano/obsidian-skills + 本机", ["R7"], ["R0", "R2", "R10", "R12"]),

    ("R7", "平台与自动化", "生活/平台", "把能力接到 DSH 本体、浏览器、钉钉、低代码、n8n。",
     ["dsh-genui","dsh-plugin-install","ruflo","agent-bus","browser-skill","dingtalk-unified","openviking",
      "yao-engine","nocobase","modlens","distilly","xiaoe-entitlement-query","ima-skills","openai-docs"],
     "DSH 生态 + 腾讯 + npm", ["R1"], ["R6", "R8", "R10", "R11"]),

    ("R8", "数据分析与 BI", "专业生产", "SQL/表格 → 清洗 → 指标 → 图 → 业务结论/看板。",
     ["officecli-data-dashboard","math-modeling-figures","xlsx"],
     "openai/skills（部分）+ OfficeCLI（部分）", ["R2", "R3", "R9", "R11", "R17"], ["R4", "R9", "R19"]),

    ("R9", "投资与金融", "专业生产", "行情/财报/基金/估值/组合，从数据到决策备忘录。",
     ["a-stock-data","zhengxi-views","officecli-financial-model"],
     "本机自建 + iOfficeAI/OfficeCLI", ["R8"], ["R4", "R10", "R19"]),

    ("R10", "内容与增长", "增长", "选题→写稿→配图→分发→投放→归因→留存。",
     ["khazix-writer","aihot","hv-analysis","skill-comply"],
     "本机自建（中文内容）", ["R6", "R8", "R9", "R13", "R15"], ["R11", "R18", "R19"]),

    ("R11", "电商与运营", "增长", "选品/投放/详情页/库存/履约/利润，DTC 全链路。",
     ["xiaoe-entitlement-query"],
     "本机自建（小鹅通）", ["R8", "R10"], ["R8", "R9", "R18"]),

    ("R12", "教育与学习", "增长", "备课、课程对齐、评估、学习科学、个别化支持。",
     ["trae-learning-prompts","interrogative-learning","special-language-weak","cangjie-skill"],
     "本机自建", ["R6"], ["R10", "R18"]),

    ("R13", "设计与前端", "专业生产", "设计系统、视觉规范、React/Next 性能、可访问性、UI 验收。",
     ["drawio","dsh-genui","screenshot"],
     "本机自建 + DSH", ["R1", "R2", "R3", "R10", "R15"], ["R4", "R10", "R11"]),

    ("R14", "硬件与嵌入式", "专业生产", "引脚/外设/固件/ROS/控制，和仿真圈闭环。",
     ["ros-shoot-race-method","simulink-interactions"],
     "本机自建 + MathWorks", ["R5"], ["R1", "R5"]),

    ("R15", "创意与多媒体", "生活/平台", "3D、游戏、音乐、视频、动效、图片生成与理解。",
     ["morph-ppt","morph-ppt-3d","speech","transcribe","modlens"],
     "openai/skills + 本机", ["R2", "R4", "R13"], ["R10", "R13", "R4"]),

    ("R16", "法律与合规", "专业生产", "合同初筛、条款风险、合规清单、留痕。",
     [],
     "（空缺）", ["R0"], ["R19", "R1"]),

    ("R17", "医疗与健康", "生活/平台", "健康数据、临床资料整理、可穿戴数据解读（只做辅助）。",
     [],
     "（空缺）", ["R8"], ["R6", "R8"]),

    ("R18", "职业与 HR", "增长", "简历/面试/作品集；招聘侧 JD/筛选/面试题。",
     ["user-speaking-style"],
     "本机自建", ["R10", "R12"], ["R10", "R19"]),

    ("R19", "产品与项目", "增长", "PRD、路线图、需求拆解、进度与协作（Notion/Linear）。",
     ["prd","linear","notion-knowledge-capture","notion-meeting-intelligence","notion-research-documentation",
      "notion-spec-to-implementation","openai-docs"],
     "openai/skills", ["R8", "R9", "R18"], ["R1", "R10"]),
]

EDGES = [
    ("R0","全部","规则、分级、交接、复盘：每个圈开工前/收尾都走这里"),
    ("R2","R4","论文写完转 Word（nature-paper2word）"),
    ("R2","R13","论文配图规范（academic-figure）"),
    ("R2","R15","论文/组会 PPT（academic-ppt）"),
    ("R3","R8","数模的数据清洗与统计"),
    ("R3","R13","技术路线图/算法结构图（4drawio）"),
    ("R3","R4","数模论文排版（5writing/6verity）"),
    ("R8","R9","行情/财报数据 → 估值"),
    ("R8","R11","电商指标 → 投放/库存决策"),
    ("R8","R19","产品指标 → 路线图"),
    ("R9","R4","投资备忘录/财报摘要（officecli-financial-model）"),
    ("R9","R10","市场观点 → 内容（zhengxi-views 风格）"),
    ("R10","R13","封面/配图/信息图（baoyu/设计规范）"),
    ("R10","R11","内容 → 商品详情/广告素材"),
    ("R10","R18","个人品牌/作品集"),
    ("R11","R8","订单/漏斗/留存回流数据"),
    ("R11","R9","利润/现金流 → 财务模型"),
    ("R12","R10","课程/学习内容 → 公开内容"),
    ("R13","R4","设计稿 → 文档/PPT 模板"),
    ("R13","R15","设计 → 3D/动效"),
    ("R14","R5","硬件在环/plant model"),
    ("R5","R14","控制算法 → 固件"),
    ("R5","R1","代码生成/测试"),
    ("R15","R10","视频/音乐/3D 资产 → 内容"),
    ("R16","R19","合同条款 → 项目范围/风险"),
    ("R16","R0","合规红线 → 协作规则"),
    ("R17","R8","健康数据 → 指标/趋势"),
    ("R18","R12","岗位能力 → 学习计划"),
    ("R19","R1","需求 → 实现"),
    ("R19","R10","产品故事 → 发布内容"),
    ("R6","R0","经验/知识 → 规则与复盘"),
    ("R7","R6","自动化采集 → 知识库"),
    ("R7","R8","n8n/浏览器 → 数据管道"),
    ("R1","R7","部署/CI → 平台自动化"),
]

def anchor_ring(r):
    return r[0]

lines = []
lines.append("# 复合能力圈 v2（20 圈 · 含圈间影响）")
lines.append("")
lines.append("> 生成：2026-11-29 · `scripts/build_capability_map.py`。")
lines.append("> 现有 = 本机已装（来自 `registry/skills.json`）；候选 = 联网找到、**尚未安装**的上游（来自 `registry/new-sources.json`）。")
lines.append("> 候选门槛：**≥1000★**（S≥50k / A≥10k / B≥1k），且仓库里能数到 SKILL.md；低星不纳入。")
lines.append("")

# overview
lines.append("## 总览")
lines.append("")
lines.append("| 圈 | 层 | 现有 | 候选仓库 | 主要上游 |")
lines.append("|---|---|---|---|---|")
for rid, name, layer, purpose, ids, upstream, ins, outs in RINGS:
    have = [i for i in ids if i in by_id]
    cands = cand_by_ring.get(rid, [])
    lines.append("| **%s %s** | %s | %d | %d | %s |" % (rid, name, layer, len(have), len(cands), upstream))
lines.append("")

for rid, name, layer, purpose, ids, upstream, ins, outs in RINGS:
    have = [i for i in ids if i in by_id]
    missing = [i for i in ids if i not in by_id]
    cands = cand_by_ring.get(rid, [])
    lines.append("## %s %s（%s · 现有 %d）" % (rid, name, layer, len(have)))
    lines.append("")
    lines.append("**定位**：%s" % purpose)
    lines.append("")
    if have:
        lines.append("**现有**：" + "、".join("`%s`" % i for i in have))
    else:
        lines.append("**现有**：无（这是本次要补的空白圈）")
    lines.append("")
    if missing:
        lines.append("**计划内但未装**：" + "、".join("`%s`" % i for i in missing))
        lines.append("")
    lines.append("**输入自 / 输出到**：%s → %s" % ("、".join(ins) or "—", "、".join(outs) or "—"))
    lines.append("")
    if cands:
        lines.append("**候选上游（未安装）**")
        lines.append("")
        lines.append("| 仓库 | ★ | 许可证 | 补什么 | 装法 |")
        lines.append("|---|---|---|---|---|")
        for c in cands:
            lines.append("| [%s](https://github.com/%s) | %s %s | %s | %s | `%s` |" % (
                c["repo"], c["repo"], c.get("stars", "—"), c.get("tier", ""),
                c.get("license") or "—", c["fills"], c["install"]))
        lines.append("")
        for c in cands:
            if c.get("skills"):
                lines.append("- **%s**：%s" % (c["repo"], "；".join(c["skills"][:8])))
                if c.get("note"):
                    lines.append("  - 注意：%s" % c["note"])
        lines.append("")
    else:
        lines.append("**候选上游**：本轮未找到 ≥1000★ 且含 SKILL.md 的仓库；不拿低星仓库凑数，下一轮定向搜。")
        lines.append("")

# matrix
lines.append("## 圈与圈怎么相互影响")
lines.append("")
lines.append("| 从 | 到 | 流动的东西 |")
lines.append("|---|---|---|")
for a, b, what in EDGES:
    lines.append("| %s | %s | %s |" % (a, b, what))
lines.append("")
lines.append("### 四条跨圈主链")
lines.append("")
lines.append("1. **研究 → 发表**：R2 学术 → R13 设计（配图）→ R4 文档（Word/PPT）→ R10 内容（宣传）。")
lines.append("2. **数据 → 决策 → 钱**：R8 数据分析 → R9 金融/估值 → R19 产品决策 → R4 报告。")
lines.append("3. **增长飞轮**：R10 内容 → R13 视觉 → R11 电商转化 → R8 数据归因 → 回到 R10 选题。")
lines.append("4. **硬件产品闭环**：R14 嵌入式 → R5 仿真验证 → R1 固件/交付 → R15 演示资产 → R10 发布。")
lines.append("")
lines.append("### 三条约束")
lines.append("")
lines.append("- **R0 是闸门**：任何圈开工前走 `pre-work-alignment`/`design-and-plan`，收尾走 `experience-capture`+`neat-freak`。")
lines.append("- **R16/R17 是刹车**：法律与医疗圈只做初筛/整理，不出专业结论；缺这两个圈时，相关任务应显式降级为「资料整理」。")
lines.append("- **R7 是放大器**：平台/自动化圈不生产内容，只把其他圈的重复动作变成脚本/工作流。")
lines.append("")
lines.append("## 扩展路线（高星优先，三批）")
lines.append("")
lines.append("### 第一批：S 级（≥50k★），先装/先读结构")
lines.append("")
lines.append("| 仓库 | ★ | 圈 | 补什么 |")
lines.append("|---|---|---|---|")
lines.append("| `mattpocock/skills` | 335k | R1 | 真实工程师的 .agents 技能集，39 个 |")
lines.append("| `affaan-m/ECC` | 313k | R1/R0 | harness 性能，1089 个（先挑，别全装） |")
lines.append("| `nextlevelbuilder/ui-ux-pro-max-skill` | 156k | R13 | UI/UX 设计智能，13 个 |")
lines.append("| `Leonxlnx/taste-skill` | 123k | R13/R15 | 品味/艺术指导 |")
lines.append("| `JuliusBrussee/caveman` | 124k | R0/R7 | token 压缩，省上下文 |")
lines.append("| `addyosmani/agent-skills` | 121k | R1 | 生产级工程技能，26 个 |")
lines.append("| `pbakaus/impeccable` | 119k | R13 | 设计词汇/评审，27 个 |")
lines.append("| `nexu-io/open-design` | 110k | R13/R15 | 设计工作台，565 个 |")
lines.append("| `blader/humanizer` | 75k | R10/R2 | 去 AI 味写作 |")
lines.append("| `coreyhaines31/marketingskills` | 63k | R10 | 增长工程，53 个，带触发评测 |")
lines.append("| `Imbad0202/academic-research-skills` | 59k | R2 | 研究→写作→审稿→修回 |")
lines.append("| `K-Dense-AI/scientific-agent-skills` | 59k | R2/R8 | AI Scientist，177 个 |")
lines.append("| `obsidianmd/obsidian-skills` | 55k | R6 | Obsidian 官方 7 个 |")
lines.append("| `NVIDIA/SkillSpector` | 28k | R0 | 装任何第三方 skill 前先跑它的安全扫描 |")
lines.append("")
lines.append("### 第二批：A/B 级（1k–50k★），按圈挑子集")
lines.append("")
lines.append("| 圈 | 候选 |")
lines.append("|---|---|")
lines.append("| R1 工程 | `wshobson/agents`(43k/185)、`alirezarezvani/claude-skills`(31k/501)、`mukul975/Anthropic-Cybersecurity-Skills`(37k/818)、`zhaoxuya520/reverse-skill`(45k)、`SnailSploit/Claude-Red`(12k) |")
lines.append("| R13 设计 | `tt-a1i/archify`(101k)、`Nutlope/hallmark`(63k)、`heydamir/unslop`(23k)、`google-labs-code/stitch-skills`(14k)、`alchaincyf/huashu-design`(31k)、`ConardLi/garden-skills`(16k)、`kaankiziltug/logo-design-skill`(8k) |")
lines.append("| R10 增长 | `AgriciDaniel/claude-seo`(33k/40)、`AgriciDaniel/claude-ads`(11k/34)、`irinabuht12-oss/marketing-skills`(8.5k/49)、`Ryze-AI-Adgent/open-seo-mcp-skills`(11k)、`ScrapeCreators/social-media-research-skills`(8.3k)、`Jakeschincariol/instagram-agent-skill`(10k)、`zenstory-ai/oh-story-claudecode`(9k)、`JimLiu/baoyu-skills`(28k) |")
lines.append("| R9 金融 | `Jakeschincariol/day-trader-skill`(10k/11)、`tradermonty/claude-trading-skills`(9k/94)、`AlphaGBM/skills`(3.2k)、`RKiding/Awesome-finance-skills`(3.1k)、`questflowai/investorskills`(2k)、`ginlix-ai/LangAlpha`(2.4k) |")
lines.append("| R6 知识 | `Graphify-Labs/graphify`(155k)、`thedotmack/claude-mem`(121k/47)、`Egonex-AI/Understand-Anything`(95k)、`AgriciDaniel/claude-obsidian`(17k)、`ComposioHQ/awesome-claude-skills`(81k/864 清单) |")
lines.append("| R8 数据 | `cookiy-ai/user-research-skill`(1.6k) + K-Dense/Bryce 里的数据部分 |")
lines.append("| R11 电商 | `nexscope-ai/eCommerce-Skills`(1.6k/162)、`feichanggege/ecommerce-visual-copywriting-skill`(1.6k) |")
lines.append("| R12 教育 | `GarethManning/education-agent-skills`(1k/165) |")
lines.append("| R16 法律 | `zubair-trabzada/ai-legal-claude`(1.9k/14) |")
lines.append("| R17 医疗 | `aipoch/medical-research-skills`(2.1k/605) |")
lines.append("| R18 职业 | `Paramchoudhary/ResumeSkills`(3.4k/29) |")
lines.append("| R19 产品 | `mohitagw15856/pm-claude-skills`(1.6k) |")
lines.append("")
lines.append("### 第三批：大件或要环境")
lines.append("")
lines.append("| 候选 | 圈 | 前置/风险 |")
lines.append("|---|---|---|")
lines.append("| `OpenMontageInc/OpenMontage`(84k/141) | R15 | **AGPL-3.0**，商用要评估 |")
lines.append("| `heygen-com/hyperframes`(92k/29) | R15 | 视频编辑环境 |")
lines.append("| `Vincentwei1021/video-shotcraft`(23k) | R15 | Remotion |")
lines.append("| `kajisho5/ffmpeg-skill`(12.5k/19) | R15 | 本机 ffmpeg |")
lines.append("| `Donchitos/Claude-Code-Game-Studios`(41k/78) | R15 | 49 agents，先挑 |")
lines.append("| `rehan-remade/universal-modder`(10k/39) | R15 | 游戏 mod，版权风险 |")
lines.append("| `brycewang-stanford/Auto-Empirical-Research-Skills`(5.2k/1263) | R2/R8 | 体量极大 |")
lines.append("")
lines.append("### 星低的不进库")
lines.append("")
lines.append("上一轮列的 `SkillMedev/data-analyst-toolkit`(0★)、`JG236/claude-education-skills`(0★)、`shopchief`(0★)、`claudius-ars/embedded-agent-skills`(22★)、`ship-mobile-app`(8★)、`design-system-skills`(0★)、`second-brain-builder`(0★)、`code-katz/roadmap`(0★)、`ssurmic/claude-investment-skills`(3★)、`evolsb/claude-legal-skill`(522★) 等，**已从候选表移除**；它们作为“低星不采用”记录在 `registry/rejected-low-star.json`。")
lines.append("")
lines.append("### 装之前三道闸")
lines.append("")
lines.append("1. **许可证**：`—` 表示无 license 文件（默认保留所有权利，只能本地自用，不能随库分发）；AGPL 的 OpenMontage 商用要单独评估。")
lines.append("2. **权限**：会读文件/跑命令/联网的，先过 `NVIDIA/SkillSpector` 或本地 `skill-security-audit`。")
lines.append("3. **专业边界**：R16 法律、R17 医疗只做初筛与整理，不输出专业结论。")
lines.append("")
open(os.path.join(OUT, "index", "CAPABILITY-RINGS.md"), "w", encoding="utf-8").write("\n".join(lines))

# candidates json passthrough with rings
json.dump({"updated": newdoc["updated"], "sources": new}, open(os.path.join(OUT, "registry", "candidates.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

print("rings=%d candidates=%d existing=%d" % (len(RINGS), len(new), len(skills)))


