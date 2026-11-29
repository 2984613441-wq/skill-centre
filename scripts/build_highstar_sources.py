#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build registry/new-sources.json from high-star repos only (stars >= 1000)."""
import json, os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tree = json.load(open(r"E:\deepseek-harness\_probe\highstar-skills.json", encoding="utf-8"))

# repo -> (ring, also, fills, note)
GAP = {
    "Jakeschincariol/day-trader-skill": (10100, "MIT", 11),
    "tradermonty/claude-trading-skills": (8935, "MIT", 94),
    "brycewang-stanford/Auto-Empirical-Research-Skills": (5197, "NOASSERTION", 1263),
    "AlphaGBM/skills": (3224, "MIT", 28),
    "RKiding/Awesome-finance-skills": (3148, "Apache-2.0", 10),
    "ginlix-ai/LangAlpha": (2351, "Apache-2.0", 44),
    "Jakeschincariol/trader-skill": (2198, "MIT", 11),
    "aipoch/medical-research-skills": (2098, "MIT", 605),
    "questflowai/investorskills": (1950, "MIT", 63),
    "zubair-trabzada/ai-legal-claude": (1871, None, 14),
    "mohitagw15856/pm-claude-skills": (1616, "MIT", 3193),
    "nexscope-ai/eCommerce-Skills": (1572, "MIT", 162),
    "feichanggege/ecommerce-visual-copywriting-skill": (1553, "MIT", 1),
    "GarethManning/education-agent-skills": (1049, "NOASSERTION", 165),
    "Paramchoudhary/ResumeSkills": (3387, "MIT", 29),
    "cookiy-ai/user-research-skill": (1577, "MIT", 1),
}
MAP = {
    # R0 / R1 工程与治理
    "mattpocock/skills": ("R1", ["R0"], "真实工程师的 .agents 技能集：TS/测试/评审/重构", "335k★，最值得先读结构"),
    "affaan-m/ECC": ("R1", ["R0", "R7"], "harness 性能：skills/instincts/memory/security", "1089 个 SKILL.md，体量大，先挑子集"),
    "addyosmani/agent-skills": ("R1", [], "生产级工程技能（性能/可访问性/架构）", "121k★"),
    "wshobson/agents": ("R1", ["R19"], "插件/agent/skill/命令合集", "185 skills，偏工程与基础设施"),
    "alirezarezvani/claude-skills": ("R1", ["R0"], "410+ skills 合集", "501 SKILL.md，杂而全"),
    "mukul975/Anthropic-Cybersecurity-Skills": ("R1", ["R16"], "817 个安全技能，映射 ATT&CK/NIST", "36k★，合规映射可直接用"),
    "zhaoxuya520/reverse-skill": ("R1", [], "逆向/授权渗透路由", "45k★；双用途，只做授权测试"),
    "SnailSploit/Claude-Red": ("R1", [], "攻防技能库", "11k★；双用途"),
    "NVIDIA/SkillSpector": ("R0", ["R1"], "skill 安全扫描（漏洞/恶意模式/注入）", "装任何第三方 skill 前先跑它"),
    "JuliusBrussee/caveman": ("R0", ["R7"], "token 压缩 skill + 本地代理", "123k★，省上下文"),
    "ayghri/i-have-adhd": ("R0", [], "输出别埋答案：ADHD 友好格式", "62k★，单 skill"),
    # R2 学术
    "K-Dense-AI/scientific-agent-skills": ("R2", ["R8"], "AI Scientist：科研全流程技能", "177 skills，58k★"),
    "Imbad0202/academic-research-skills": ("R2", [], "research → write → review → revise", "58k★"),
    "Orchestra-Research/AI-Research-SKILLs": ("R2", [], "AI 研究与工程技能库", "98 skills"),
    "wanshuiyin/Auto-claude-code-research-in-sleep": ("R2", [], "自动 ML 研究（ARIS）", "197 skills，20k★"),
    "brycewang-stanford/Auto-Empirical-Research-Skills": ("R2", ["R8"], "实证研究自动化", "1263 SKILL.md，体量极大"),
    "LeonChaoX/qinyan-academic-skills": ("R2", [], "中文学术技能包", "187 skills"),
    "Master-cai/Research-Paper-Writing-Skills": ("R2", [], "ML/CV/NLP 论文写作", "8.6k★"),
    # R4 / R13 设计文档
    "nextlevelbuilder/ui-ux-pro-max-skill": ("R13", ["R4"], "专业 UI/UX 设计智能", "155k★，13 skills"),
    "vercel-labs/agent-skills": ("R13", ["R1"], "前端规范/React 性能/写作规范", "35k★，9 skills"),
    "pbakaus/impeccable": ("R13", [], "设计词汇：polish/bolder/critique/audit", "118k★，27 skills"),
    "nexu-io/open-design": ("R13", ["R15"], "设计 agent 工作台", "110k★，565 SKILL.md"),
    "tt-a1i/archify": ("R13", ["R4"], "想法/代码 → 图（10 种）", "101k★"),
    "Nutlope/hallmark": ("R13", [], "反 AI-slop 的设计技能", "62k★"),
    "heydamir/unslop": ("R13", [], "把 AI 味 UI 改成设计过的界面", "23k★"),
    "google-labs-code/stitch-skills": ("R13", [], "Stitch MCP 配套 UI 技能", "14k★"),
    "kaankiziltug/logo-design-skill": ("R13", [], "Logo 设计流程/SVG", "8k★"),
    "alchaincyf/huashu-design": ("R13", ["R4"], "中文交付设计：网页/原型/海报/PPTX", "31k★"),
    "ConardLi/garden-skills": ("R13", ["R10"], "网页设计/知识检索/生图", "16k★"),
    "Leonxlnx/taste-skill": ("R13", ["R15"], "品味：艺术指导/参考图/浏览器校验", "122k★"),
    "JimLiu/baoyu-skills": ("R10", ["R15", "R4"], "封面/文章配图/漫画/信息图", "28k★，中文友好"),
    # R10 内容增长
    "coreyhaines31/marketingskills": ("R10", ["R13"], "CRO/文案/SEO/分析/增长工程", "63k★，53 skills，带触发评测"),
    "AgriciDaniel/claude-seo": ("R10", [], "26 子技能 + 19 子代理的 SEO", "33k★"),
    "AgriciDaniel/claude-ads": ("R10", ["R11"], "12 个广告平台的投放运营", "11k★"),
    "irinabuht12-oss/marketing-skills": ("R10", [], "49 个营销技能", "8.5k★"),
    "Ryze-AI-Adgent/open-seo-mcp-skills": ("R10", [], "SEO/GEO MCP + 技能", "10.7k★"),
    "ScrapeCreators/social-media-research-skills": ("R10", [], "社交研究/评论挖掘/竞品拆解", "8.3k★"),
    "Jakeschincariol/instagram-agent-skill": ("R10", ["R11"], "运营 Instagram：Reels/钩子/研究", "10k★"),
    "zenstory-ai/oh-story-claudecode": ("R10", [], "网文写作：扫榜/拆文/大纲/去 AI 味", "9k★，中文"),
    "blader/humanizer": ("R10", ["R2"], "去 AI 味写作", "74k★"),
    # R9 金融
    "Jakeschincariol/day-trader-skill": ("R9", ["R8"], "日内交易分析", "10k★，11 skills"),
    "tradermonty/claude-trading-skills": ("R9", ["R8"], "交易分析技能集", "8.9k★，94 skills"),
    "AlphaGBM/skills": ("R9", ["R8"], "量化/因子技能", "3.2k★"),
    "RKiding/Awesome-finance-skills": ("R9", [], "金融技能清单", "3.1k★，清单"),
    "questflowai/investorskills": ("R9", ["R19"], "投资人视角分析", "1.9k★，63 skills"),
    "ginlix-ai/LangAlpha": ("R9", ["R8"], "金融分析 agent 技能", "2.3k★，44 skills"),
    # R11 电商
    "nexscope-ai/eCommerce-Skills": ("R11", ["R10"], "电商运营技能集", "1.5k★，162 skills"),
    "feichanggege/ecommerce-visual-copywriting-skill": ("R11", ["R10"], "电商视觉文案", "1.5k★，中文"),
    # R12 教育
    "GarethManning/education-agent-skills": ("R12", [], "教育技能：备课/评估/课程", "1k★，165 skills"),
    # R16 法律
    "zubair-trabzada/ai-legal-claude": ("R16", [], "法律文书/合同审阅", "1.8k★；只做初筛"),
    # R17 医疗
    "aipoch/medical-research-skills": ("R17", ["R2"], "医学研究技能", "2k★，605 skills；需专业复核"),
    # R19 产品
    "mohitagw15856/pm-claude-skills": ("R19", ["R1"], "产品管理技能", "1.6k★，3193 SKILL.md"),
    "cookiy-ai/user-research-skill": ("R8", ["R19"], "用户研究：访谈/问卷/量化", "1.6k★，单 skill"),
    # R18 职业
    "Paramchoudhary/ResumeSkills": ("R18", [], "简历/面试/JD 分析/offer 对比/作品集", "3.4k★，29 skills"),
    # R15 创意
    "Donchitos/Claude-Code-Game-Studios": ("R15", ["R1"], "游戏工作室：49 agents/75 skills", "41k★"),
    "OpenMontageInc/OpenMontage": ("R15", [], "agantic 视频生产：12 管线/100+ 工具", "84k★，AGPL"),
    "heygen-com/hyperframes": ("R15", [], "开源 AI 视频编辑器", "92k★"),
    "Vincentwei1021/video-shotcraft": ("R15", ["R10"], "产品宣传片（Remotion）", "23k★"),
    "kajisho5/ffmpeg-skill": ("R15", [], "42 个 FFmpeg 工具 + MCP", "12.5k★"),
    "kaomei/stickman-video-director": ("R15", ["R10"], "脚本 → 火柴人动画", "9k★"),
    "rehan-remade/universal-modder": ("R15", [], "游戏 mod 技能", "9.9k★"),
    # R6 知识
    "obsidianmd/obsidian-skills": ("R6", [], "Obsidian 官方技能（Markdown/Bases/Canvas）", "54k★"),
    "AgriciDaniel/claude-obsidian": ("R6", [], "自组织第二大脑", "16k★"),
    "Egonex-AI/Understand-Anything": ("R6", ["R1"], "代码 → 交互知识图谱", "94k★"),
    "Graphify-Labs/graphify": ("R6", ["R1", "R8"], "代码/文档/SQL/PDF → 知识图谱", "154k★"),
    "thedotmack/claude-mem": ("R6", ["R7"], "跨会话持久上下文", "120k★"),
    "mksglu/context-mode": ("R7", ["R6"], "把工具输出移出上下文（SQLite FTS5）", "34k★，本地插件"),
    "ComposioHQ/awesome-claude-skills": ("R6", ["R0"], "生态索引（864 SKILL.md）", "80k★，清单"),
}

def sample_skills(repo):
    t = tree.get(repo) or {}
    paths = t.get("paths") or []
    names = []
    for p in paths:
        parts = p.split("/")
        if "skills" in parts:
            i = parts.index("skills")
            if i + 1 < len(parts):
                nm = parts[i + 1]
                if nm not in names and nm != "SKILL.md":
                    names.append(nm)
        elif len(parts) >= 2:
            nm = parts[-2]
            if nm not in names:
                names.append(nm)
    return names[:10]

srcs = []
for repo, (ring, also, fills, note) in MAP.items():
    t = tree.get(repo) or {}
    stars = t.get("stars") or (GAP.get(repo) or (None,))[0]
    if not stars or stars < 1000:
        continue
    tier = "S" if stars >= 50000 else ("A" if stars >= 10000 else "B")
    srcs.append({
        "repo": repo, "ring": ring, "also": also, "stars": stars, "tier": tier,
        "license": t.get("license") or (GAP.get(repo) or (0, None))[1],
        "skill_count": t.get("skill_count") or (GAP.get(repo) or (0, None, 0))[2],
        "skills": sample_skills(repo),
        "fills": fills, "note": note,
        "install": "npx skills add %s" % repo,
    })

srcs.sort(key=lambda x: (-x["stars"]))
json.dump({"updated": "2026-11-29", "threshold": "stars >= 1000 (S>=50k, A>=10k, B>=1k)",
           "query": "GitHub search (26 queries) + git tree SKILL.md 计数；只做候选，不自动安装",
           "sources": srcs},
          open(os.path.join(OUT, "registry", "new-sources.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

json.dump(srcs, open(os.path.join(OUT, "registry", "candidates.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("sources:", len(srcs), "min stars:", min(s["stars"] for s in srcs), "max:", max(s["stars"] for s in srcs))

