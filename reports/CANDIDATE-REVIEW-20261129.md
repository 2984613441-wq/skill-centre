# 候选 skill 适用性初筛（2026-11-29）

> 只做初筛：**没有安装、没有读全文、没有试用**。判断依据是仓库元数据（★、最近推送、许可证、SKILL 数）与已装库的重名比对。
> 你要判断“合不合适”，先过下面 5 个问题，再看每圈的表。

## 先问自己 5 个问题

1. **我做不做这类工作？** 圈再热，不用就是负担。
2. **它补的是缺口还是重复？** 表里 `重叠` 列会标出与已装重名的 skill。
3. **许可能不能接受？** 无 LICENSE = 默认保留所有权利，只能本地自用；AGPL 商用要单独评估。
4. **依赖我有没有？** API key、Blender、ffmpeg、Figma token、数据库……装之前先看 `fills/note`。
5. **我愿意维护吗？** 1000+ 个 SKILL.md 的仓库，全装等于给自己加一个垃圾场。

## 总览

| 判断 | 数量 | 含义 |
|---|---|---|
| 可先试用 | 36 | S/A 级、许可清晰、近期更新，值得先装 1-2 个 |
| 可试用（小） | 16 | B 级，小范围试 |
| 试用·挑子集 | 7 | 体量大，只挑需要的子目录 |
| 观望 | 4 | 停更或许可不明 |
| 观望·重叠 | 2 | 与已装重名，先比对再决定 |
| 授权测试 | 2 | 攻防双用途 |

## R0（3）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 123638 S | 2026-11-29（0d） | Apache-2.0 | 28 | token 压缩 skill + 本地代理 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 62974 S | 2026-11-29（0d） | MIT | 2 | 输出别埋答案：ADHD 友好格式 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | 28151 A | 2026-11-29（0d） | Apache-2.0 | 34 | skill 安全扫描（漏洞/恶意模式/注入） | **可先试用**：S/A 级、许可清晰、近期有更新 |

## R1（8）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 335280 S | 2026-11-29（0d） | MIT | 39 | 真实工程师的 .agents 技能集：TS/测试/评审/重构 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 121202 S | 2026-11-24（5d） | MIT | 26 | 生产级工程技能（性能/可访问性/架构） | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [wshobson/agents](https://github.com/wshobson/agents) | 43044 A | 2026-11-24（5d） | MIT | 185 | 插件/agent/skill/命令合集 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 312778 S | 2026-11-23（6d） | MIT | 1089 | harness 性能：skills/instincts/memory/security | **试用·挑子集**：SKILL.md 1089 个，全装会淹没现有库 |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | 36917 A | 2026-08-31（90d） | Apache-2.0 | 818 | 817 个安全技能，映射 ATT&CK/NIST | **试用·挑子集**：SKILL.md 818 个，全装会淹没现有库 |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 30635 A | 2026-11-27（2d） | MIT | 501 | 410+ skills 合集 | **试用·挑子集**：SKILL.md 501 个，全装会淹没现有库 |
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 45432 A | 2026-11-14（15d） | MIT | 89 | 逆向/授权渗透路由 | **授权测试**：攻防双用途，只做授权测试 |
| [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red) | 11687 A | 2026-11-17（12d） | MIT | 79 | 攻防技能库 | **授权测试**：攻防双用途，只做授权测试 |

## R10（10）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 74875 S | 2026-11-19（10d） | MIT | 1 | 去 AI 味写作 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 63312 S | 2026-11-26（3d） | MIT | 53 | CRO/文案/SEO/分析/增长工程 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 33200 A | 2026-11-26（3d） | MIT | 40 | 26 子技能 + 19 子代理的 SEO | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28046 A | 2026-11-20（9d） | MIT | 23 | 封面/文章配图/漫画/信息图 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | 11420 A | 2026-11-01（28d） | MIT | 34 | 12 个广告平台的投放运营 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Ryze-AI-Adgent/open-seo-mcp-skills](https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills) | 10704 A | 2026-10-27（33d） | MIT | 8 | SEO/GEO MCP + 技能 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 10273 A | 2026-09-13（77d） | MIT | 13 | 运营 Instagram：Reels/钩子/研究 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) | 8998 B | 2026-11-29（0d） | MIT | 14 | 网文写作：扫榜/拆文/大纲/去 AI 味 | **可试用（小）**：B 级，先小范围试 |
| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 8274 B | 2026-08-26（95d） | MIT | 13 | 社交研究/评论挖掘/竞品拆解 | **可试用（小）**：B 级，先小范围试 |
| [irinabuht12-oss/marketing-skills](https://github.com/irinabuht12-oss/marketing-skills) | 8500 B | 2026-10-27（33d） | — | 49 | 49 个营销技能 | **观望**：无 LICENSE 文件（默认保留所有权利） |

## R11（2）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [nexscope-ai/eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills) | 1572 B | 2026-11-11（18d） | MIT | 162 | 电商运营技能集 | **可试用（小）**：B 级，先小范围试 |
| [feichanggege/ecommerce-visual-copywriting-skill](https://github.com/feichanggege/ecommerce-visual-copywriting-skill) | 1553 B | 2026-10-30（30d） | MIT | 1 | 电商视觉文案 | **可试用（小）**：B 级，先小范围试 |

## R12（1）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills) | 1049 B | 2026-11-03（26d） | NOASSERTION | 165 | 教育技能：备课/评估/课程 | **可试用（小）**：B 级，先小范围试 |

## R13（12）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 155804 S | 2026-11-28（1d） | MIT | 13 | 专业 UI/UX 设计智能 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 122881 S | 2026-11-26（3d） | MIT | 1 | 品味：艺术指导/参考图/浏览器校验 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 118807 S | 2026-11-29（0d） | Apache-2.0 | 27 | 设计词汇：polish/bolder/critique/audit | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 101362 S | 2026-11-29（0d） | Apache-2.0 | 6 | 想法/代码 → 图（10 种） | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 62757 S | 2026-11-11（18d） | MIT | 1 | 反 AI-slop 的设计技能 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | 31223 A | 2026-11-23（6d） | MIT | 1 | 中文交付设计：网页/原型/海报/PPTX | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [heydamir/unslop](https://github.com/heydamir/unslop) | 23400 A | 2026-11-15（14d） | CC-BY-4.0 | 1 | 把 AI 味 UI 改成设计过的界面 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 15999 A | 2026-11-19（10d） | MIT | 6 | 网页设计/知识检索/生图 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 14095 A | 2026-11-28（1d） | Apache-2.0 | 16 | Stitch MCP 配套 UI 技能 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 8065 B | 2026-11-13（16d） | MIT | 1 | Logo 设计流程/SVG | **可试用（小）**：B 级，先小范围试 |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | 110141 S | 2026-11-29（0d） | Apache-2.0 | 565 | 设计 agent 工作台 | **试用·挑子集**：SKILL.md 565 个，全装会淹没现有库 |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 35136 A | 2026-11-20（9d） | — | 9 | 前端规范/React 性能/写作规范 | **观望**：无 LICENSE 文件（默认保留所有权利） |

## R15（7）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 92432 S | 2026-11-29（0d） | Apache-2.0 | 29 | 开源 AI 视频编辑器 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 84222 S | 2026-11-16（13d） | AGPL-3.0 | 141 | agantic 视频生产：12 管线/100+ 工具 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | 41367 A | 2026-11-09（20d） | MIT | 78 | 游戏工作室：49 agents/75 skills | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 23447 A | 2026-11-29（0d） | Apache-2.0 | 1 | 产品宣传片（Remotion） | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 12507 A | 2026-11-29（0d） | MIT | 19 | 42 个 FFmpeg 工具 + MCP | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [rehan-remade/universal-modder](https://github.com/rehan-remade/universal-modder) | 9949 B | 2026-11-29（0d） | MIT | 39 | 游戏 mod 技能 | **可试用（小）**：B 级，先小范围试 |
| [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) | 9027 B | 2026-11-28（1d） | MIT | 1 | 脚本 → 火柴人动画 | **可试用（小）**：B 级，先小范围试 |

## R16（1）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [zubair-trabzada/ai-legal-claude](https://github.com/zubair-trabzada/ai-legal-claude) | 1871 B | 2026-03-27（247d） | — | 14 | 法律文书/合同审阅 | **观望**：无 LICENSE 文件（默认保留所有权利） |

## R17（1）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [aipoch/medical-research-skills](https://github.com/aipoch/medical-research-skills) | 2098 B | 2026-11-20（9d） | MIT | 605 | 医学研究技能 | **试用·挑子集**：SKILL.md 605 个，全装会淹没现有库 |

## R18（1）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) | 3387 B | 2026-06-19（163d） | MIT | 29 | 简历/面试/JD 分析/offer 对比/作品集 | **可试用（小）**：B 级，先小范围试 |

## R19（1）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1616 B | 2026-11-29（0d） | MIT | 3193 | 产品管理技能 | **试用·挑子集**：SKILL.md 3193 个，全装会淹没现有库 |

## R2（6）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 59000 S | 2026-11-28（1d） | NOASSERTION | 5 | research → write → review → revise | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 58918 S | 2026-11-23（6d） | MIT | 177 | AI Scientist：科研全流程技能 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 20091 A | 2026-11-27（2d） | MIT | 197 | 自动 ML 研究（ARIS） | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | 14906 A | 2026-10-11（49d） | MIT | 98 | AI 研究与工程技能库 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) | 8661 B | 2026-06-23（159d） | MIT | 1 | ML/CV/NLP 论文写作 | **可试用（小）**：B 级，先小范围试 |
| [brycewang-stanford/Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) | 5197 B | 2026-11-24（5d） | NOASSERTION | 1263 | 实证研究自动化 | **试用·挑子集**：SKILL.md 1263 个，全装会淹没现有库 |

## R6（6）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 154838 S | 2026-11-28（1d） | Apache-2.0 | 1 | 代码/文档/SQL/PDF → 知识图谱 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 120562 S | 2026-11-29（0d） | Apache-2.0 | 47 | 跨会话持久上下文 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | 94878 S | 2026-11-25（4d） | MIT | 9 | 代码 → 交互知识图谱 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 54877 S | 2026-11-26（3d） | MIT | 7 | Obsidian 官方技能（Markdown/Bases/Canvas） | **观望·重叠**：与已装重名 7 个：defuddle、json-canvas、knap、obsidian-bases |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) | 16826 A | 2026-10-25（35d） | MIT | 16 | 自组织第二大脑 | **观望·重叠**：与已装重名 3 个：defuddle、obsidian-bases、obsidian-markdown |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 80563 S | 2026-09-18（72d） | — | 864 | 生态索引（864 SKILL.md） | **观望**：无 LICENSE 文件（默认保留所有权利） |

## R7（1）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | 34587 A | 2026-11-29（0d） | NOASSERTION | 13 | 把工具输出移出上下文（SQLite FTS5） | **可先试用**：S/A 级、许可清晰、近期有更新 |

## R8（1）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [cookiy-ai/user-research-skill](https://github.com/cookiy-ai/user-research-skill) | 1577 B | 2026-11-12（17d） | MIT | 1 | 用户研究：访谈/问卷/量化 | **可试用（小）**：B 级，先小范围试 |

## R9（6）

| 候选 | ★ | 更新 | 许可 | SKILL | 补什么 | 判断 / 原因 |
|---|---|---|---|---|---|---|
| [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 10100 A | 2026-10-20（40d） | MIT | 11 | 日内交易分析 | **可先试用**：S/A 级、许可清晰、近期有更新 |
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 8935 B | 2026-11-29（0d） | MIT | 94 | 交易分析技能集 | **可试用（小）**：B 级，先小范围试 |
| [AlphaGBM/skills](https://github.com/AlphaGBM/skills) | 3224 B | 2026-11-28（1d） | MIT | 28 | 量化/因子技能 | **可试用（小）**：B 级，先小范围试 |
| [RKiding/Awesome-finance-skills](https://github.com/RKiding/Awesome-finance-skills) | 3148 B | 2026-03-29（245d） | Apache-2.0 | 10 | 金融技能清单 | **可试用（小）**：B 级，先小范围试 |
| [ginlix-ai/LangAlpha](https://github.com/ginlix-ai/LangAlpha) | 2351 B | 2026-11-29（0d） | Apache-2.0 | 44 | 金融分析 agent 技能 | **可试用（小）**：B 级，先小范围试 |
| [questflowai/investorskills](https://github.com/questflowai/investorskills) | 1950 B | 2026-08-23（98d） | MIT | 63 | 投资人视角分析 | **可试用（小）**：B 级，先小范围试 |

## 建议先看的 12 个

1. [mattpocock/skills](https://github.com/mattpocock/skills) — 335280★，39 个 SKILL.md，补：真实工程师的 .agents 技能集：TS/测试/评审/重构。
2. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) — 155804★，13 个 SKILL.md，补：专业 UI/UX 设计智能。
3. [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) — 154838★，1 个 SKILL.md，补：代码/文档/SQL/PDF → 知识图谱。
4. [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) — 123638★，28 个 SKILL.md，补：token 压缩 skill + 本地代理。
5. [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) — 122881★，1 个 SKILL.md，补：品味：艺术指导/参考图/浏览器校验。
6. [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) — 121202★，26 个 SKILL.md，补：生产级工程技能（性能/可访问性/架构）。
7. [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) — 120562★，47 个 SKILL.md，补：跨会话持久上下文。
8. [pbakaus/impeccable](https://github.com/pbakaus/impeccable) — 118807★，27 个 SKILL.md，补：设计词汇：polish/bolder/critique/audit。
9. [tt-a1i/archify](https://github.com/tt-a1i/archify) — 101362★，6 个 SKILL.md，补：想法/代码 → 图（10 种）。
10. [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) — 94878★，9 个 SKILL.md，补：代码 → 交互知识图谱。
11. [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) — 92432★，29 个 SKILL.md，补：开源 AI 视频编辑器。
12. [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) — 84222★，141 个 SKILL.md，补：agantic 视频生产：12 管线/100+ 工具。

## 需要条件或暂不采用

- **obsidianmd/obsidian-skills**（观望·重叠）：与已装重名 7 个：defuddle、json-canvas、knap、obsidian-bases
- **AgriciDaniel/claude-obsidian**（观望·重叠）：与已装重名 3 个：defuddle、obsidian-bases、obsidian-markdown
- **ComposioHQ/awesome-claude-skills**（观望）：无 LICENSE 文件（默认保留所有权利）
- **vercel-labs/agent-skills**（观望）：无 LICENSE 文件（默认保留所有权利）
- **irinabuht12-oss/marketing-skills**（观望）：无 LICENSE 文件（默认保留所有权利）
- **zubair-trabzada/ai-legal-claude**（观望）：无 LICENSE 文件（默认保留所有权利）
- **zhaoxuya520/reverse-skill**（授权测试）：攻防双用途，只做授权测试
- **SnailSploit/Claude-Red**（授权测试）：攻防双用途，只做授权测试

## 方法限制

- `更新` 是 GitHub `pushed_at`，不等于“有人维护”；`SKILL` 数是仓库里 SKILL.md 的文件数，含嵌套与重复。
- `重叠` 只比对候选仓库的样例 skill 名与已装 189 个 id，可能漏。
- 没读 README 全文、没跑过、没审计依赖；判断是初筛，不是结论。
- 你圈定“要试”的之后，再逐个做：读 README → SkillSpector/安全审计 → 挑子集安装 → 单节点试用 → 再决定是否进共享库。
