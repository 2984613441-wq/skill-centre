# 复合能力圈 v2（20 圈 · 含圈间影响）

> 生成：2026-11-29 · `scripts/build_capability_map.py`。
> 现有 = 本机已装（来自 `registry/skills.json`）；候选 = 联网找到、**尚未安装**的上游（来自 `registry/new-sources.json`）。
> 候选门槛：**≥1000★**（S≥50k / A≥10k / B≥1k），且仓库里能数到 SKILL.md；低星不纳入。

## 总览

| 圈 | 层 | 现有 | 候选仓库 | 主要上游 |
|---|---|---|---|---|
| **R0 协作与治理内核** | 内核 | 33 | 3 | 本机自建 + obra/superpowers |
| **R1 软件工程交付** | 内核 | 37 | 8 | openai/skills + obra/superpowers + ponytail |
| **R2 学术研究全链路** | 专业生产 | 22 | 6 | Yuan1z0825/nature-skills |
| **R3 数学建模竞赛** | 专业生产 | 14 | 0 | jihe520/MathModelAgent |
| **R4 办公与文档生产** | 专业生产 | 22 | 0 | anthropics/skills + iOfficeAI/OfficeCLI |
| **R5 MATLAB/Simulink 仿真** | 专业生产 | 17 | 0 | matlab/simulink-agentic-toolkit |
| **R6 知识管理** | 生活/平台 | 11 | 6 | kepano/obsidian-skills + 本机 |
| **R7 平台与自动化** | 生活/平台 | 14 | 1 | DSH 生态 + 腾讯 + npm |
| **R8 数据分析与 BI** | 专业生产 | 3 | 1 | openai/skills（部分）+ OfficeCLI（部分） |
| **R9 投资与金融** | 专业生产 | 3 | 6 | 本机自建 + iOfficeAI/OfficeCLI |
| **R10 内容与增长** | 增长 | 4 | 10 | 本机自建（中文内容） |
| **R11 电商与运营** | 增长 | 1 | 2 | 本机自建（小鹅通） |
| **R12 教育与学习** | 增长 | 4 | 1 | 本机自建 |
| **R13 设计与前端** | 专业生产 | 3 | 12 | 本机自建 + DSH |
| **R14 硬件与嵌入式** | 专业生产 | 2 | 0 | 本机自建 + MathWorks |
| **R15 创意与多媒体** | 生活/平台 | 5 | 7 | openai/skills + 本机 |
| **R16 法律与合规** | 专业生产 | 0 | 1 | （空缺） |
| **R17 医疗与健康** | 生活/平台 | 0 | 1 | （空缺） |
| **R18 职业与 HR** | 增长 | 1 | 1 | 本机自建 |
| **R19 产品与项目** | 增长 | 7 | 1 | openai/skills |

## R0 协作与治理内核（内核 · 现有 33）

**定位**：把「想清楚 → 派活 → 交接 → 沉淀」固定成流程。

**现有**：`ai-collab-v2`、`ai-kingdom`、`four-node-handoff`、`project-conversation`、`skill-selection`、`ai-workbench-entry`、`source-command-menu`、`4-role-dev-pipeline`、`pre-work-alignment`、`design-and-plan`、`adaptive-dispatch`、`capability-dispatch`、`experience-capture`、`experience-retrieve`、`neat-freak`、`deep-reflect`、`proposal-discussion`、`decision-clarity`、`ascetic-breaker`、`skill-comply`、`skill-optimizer`、`skill-router`、`skill-security-audit`、`workflow-guidance`、`skill-list-docx`、`filing-bug-reports`、`using-skills`、`using-superpowers`、`writing-skills`、`skill-creator`、`skill-issue`、`find-skills`、`define-goal`、`cavecrew`、`caveman`、`caveman-compress`、`caveman-stats`、`megacave`、`ultracave`、`cavecrew-juliusbrussee`、`caveman-juliusbrussee`、`caveman-commit`、`caveman-compress-juliusbrussee`、`caveman-discover`、`caveman-evidence-review`、`caveman-explore`、`caveman-help`、`caveman-learn`、`caveman-manage`、`caveman-optimize`、`caveman-review`、`caveman-setup`、`caveman-stats-juliusbrussee`、`investigate-first`、`lean-build`、`megacave-juliusbrussee`、`migration`、`safe-refactor`、`surgical-patch`、`ultracave-juliusbrussee`、`verify-and-stop`

**输入自 / 输出到**：— → 全部

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 123638 S | Apache-2.0 | token 压缩 skill + 本地代理 | `npx skills add JuliusBrussee/caveman` |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 62974 S | MIT | 输出别埋答案：ADHD 友好格式 | `npx skills add ayghri/i-have-adhd` |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | 28151 A | Apache-2.0 | skill 安全扫描（漏洞/恶意模式/注入） | `npx skills add NVIDIA/SkillSpector` |

- **JuliusBrussee/caveman**：cavecrew；caveman-compress；caveman-stats；caveman；megacave；ultracave；caveman-commit；caveman-discover
  - 注意：123k★，省上下文
- **ayghri/i-have-adhd**：i-have-adhd
  - 注意：62k★，单 skill
- **NVIDIA/SkillSpector**：skill-inspector；as3_self_reference；e2_shell_env_harvest；malicious_skill；mcp_clean_skill；mcp_mismatched_skill；mcp_overprivileged_skill；mcp_poisoned_tool
  - 注意：装任何第三方 skill 前先跑它

## R1 软件工程交付（内核 · 现有 37）

**定位**：设计→TDD→调试→审查→验证→合并/部署，一条链落到具体 skill。

**现有**：`plan-execute`、`test-driven-development`、`systematic-debugging`、`code-review`、`verification-before-completion`、`finishing-a-development-branch`、`using-git-worktrees`、`dispatching-parallel-agents`、`ponytail`、`ponytail-review`、`ponytail-debt`、`ponytail-audit`、`ponytail-gain`、`ponytail-help`、`karpathy-guidelines`、`cli-creator`、`aspnet-core`、`winui-app`、`chatgpt-apps`、`jupyter-notebook`、`gh-address-comments`、`gh-fix-ci`、`yeet`、`security-best-practices`、`security-threat-model`、`security-ownership-map`、`migrate-to-codex`、`playwright-interactive`、`screenshot`、`sentry`、`cloudflare-deploy`、`netlify-deploy`、`render-deploy`、`vercel-deploy`、`ros-shoot-race-method`、`reverse-engineer-anything`、`dev-expert__skillhub`、`mp-code-review`、`mp-codebase-design`、`mp-diagnosing-bugs`、`mp-implement`、`code-review-and-quality`、`debugging-and-error-recovery`、`documentation-and-adrs`、`simplify-codebase`、`test-value`

**计划内但未装**：`receiving-code-review`

**输入自 / 输出到**：R0、R5、R14 → R7、R13、R15、R19

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | 335280 S | MIT | 真实工程师的 .agents 技能集：TS/测试/评审/重构 | `npx skills add mattpocock/skills` |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 312778 S | MIT | harness 性能：skills/instincts/memory/security | `npx skills add affaan-m/ECC` |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 121202 S | MIT | 生产级工程技能（性能/可访问性/架构） | `npx skills add addyosmani/agent-skills` |
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 45432 A | MIT | 逆向/授权渗透路由 | `npx skills add zhaoxuya520/reverse-skill` |
| [wshobson/agents](https://github.com/wshobson/agents) | 43044 A | MIT | 插件/agent/skill/命令合集 | `npx skills add wshobson/agents` |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | 36917 A | Apache-2.0 | 817 个安全技能，映射 ATT&CK/NIST | `npx skills add mukul975/Anthropic-Cybersecurity-Skills` |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 30635 A | MIT | 410+ skills 合集 | `npx skills add alirezarezvani/claude-skills` |
| [SnailSploit/Claude-Red](https://github.com/SnailSploit/Claude-Red) | 11687 A | MIT | 攻防技能库 | `npx skills add SnailSploit/Claude-Red` |

- **mattpocock/skills**：engineering；in-progress；misc；productivity
  - 注意：335k★，最值得先读结构
- **affaan-m/ECC**：agent-introspection-debugging；agent-sort；api-design；article-writing；backend-patterns；benchmark-methodology；brand-discovery；brand-voice
  - 注意：1089 个 SKILL.md，体量大，先挑子集
- **addyosmani/agent-skills**：accessibility-engineering；api-and-interface-design；browser-testing-with-devtools；ci-cd-and-automation；code-review-and-quality；code-simplification；constraint-driven-development；context-engineering
  - 注意：121k★
- **zhaoxuya520/reverse-skill**：competition-ad-certificate-abuse；competition-agent-cloud；competition-android-hooking；competition-browser-persistence；competition-bundle-sourcemap-recovery；competition-cloud-metadata-path；competition-container-runtime；competition-crypto-mobile
  - 注意：45k★；双用途，只做授权测试
- **wshobson/agents**：screen-reader-testing；wcag-audit-patterns；multi-reviewer-patterns；parallel-debugging；parallel-feature-development；task-coordination-strategies；team-communication-protocols；team-composition-patterns
  - 注意：185 skills，偏工程与基础设施
- **mukul975/Anthropic-Cybersecurity-Skills**：abusing-dpapi-for-credential-access；abusing-shadow-credentials-for-privesc；achieving-cmmc-level-2-compliance；acquiring-disk-image-with-dd-and-dcfldd；analyzing-active-directory-acl-abuse；analyzing-android-malware-with-apktool；analyzing-api-gateway-access-logs；analyzing-apt-group-with-mitre-navigator
  - 注意：36k★，合规映射可直接用
- **alirezarezvani/claude-skills**：changelog；chaos-experiment；competitive-matrix；content-strategist；cs-aeo；cs-agile-product-owner；cs-backend-engineer；cs-backend-review
  - 注意：501 SKILL.md，杂而全
- **SnailSploit/Claude-Red**：offensive-active-directory；offensive-netexec；offensive-ai-security；offensive-api-abuse；offensive-api-security；offensive-jwt；offensive-oauth；offensive-cicd-pipeline
  - 注意：11k★；双用途

## R2 学术研究全链路（专业生产 · 现有 22）

**定位**：检索→精读→写作→配图→润色→审稿→回复→转 Word/PPT。

**现有**：`academic-search`、`academic-cite`、`academic-read`、`academic-write`、`academic-polish`、`academic-figure`、`academic-review`、`academic-response`、`academic-data`、`academic-ppt`、`nature-downloader`、`nature-ref-verifier`、`nature-paper-xray`、`nature-paper-card`、`nature-paper-trans`、`nature-literature-pipeline`、`nature-statistics`、`nature-paper2word`、`nature-image2ppt`、`nature-shared`、`nature-proposal-writer`、`paper-spine`、`academic-paper`、`academic-paper-reviewer`、`academic-pipeline`、`deep-research`、`sr-screener`

**输入自 / 输出到**：R8 → R4、R13、R15

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 59000 S | NOASSERTION | research → write → review → revise | `npx skills add Imbad0202/academic-research-skills` |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 58918 S | MIT | AI Scientist：科研全流程技能 | `npx skills add K-Dense-AI/scientific-agent-skills` |
| [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep) | 20091 A | MIT | 自动 ML 研究（ARIS） | `npx skills add wanshuiyin/Auto-claude-code-research-in-sleep` |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | 14906 A | MIT | AI 研究与工程技能库 | `npx skills add Orchestra-Research/AI-Research-SKILLs` |
| [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) | 8661 B | MIT | ML/CV/NLP 论文写作 | `npx skills add Master-cai/Research-Paper-Writing-Skills` |
| [brycewang-stanford/Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) | 5197 B | NOASSERTION | 实证研究自动化 | `npx skills add brycewang-stanford/Auto-Empirical-Research-Skills` |

- **Imbad0202/academic-research-skills**：academic-paper-reviewer；academic-paper；academic-pipeline；deep-research；sr-screener
  - 注意：58k★
- **K-Dense-AI/scientific-agent-skills**：13c-metabolic-flux；adaptyv；aeon；alphagenome；analytical-method-validation；anndata；arbor；arboreto
  - 注意：177 skills，58k★
- **wanshuiyin/Auto-claude-code-research-in-sleep**：ablation-planner；alphaxiv；analyze-results；arxiv；auto-paper-improvement-loop；auto-review-loop-llm；auto-review-loop-minimax；auto-review-loop
  - 注意：197 skills，20k★
- **Orchestra-Research/AI-Research-SKILLs**：0-autoresearch-skill；litgpt；mamba；nanogpt；rwkv；torchtitan；huggingface-tokenizers；sentencepiece
  - 注意：98 skills
- **Master-cai/Research-Paper-Writing-Skills**：research-paper-writing
  - 注意：8.6k★

## R3 数学建模竞赛（专业生产 · 现有 14）

**定位**：按前缀数字就是流水线：选题→建模→代码→图→论文→验收。

**现有**：`1start-mathmodel`、`2analysis-modeling`、`3coding-visual`、`4drawio`、`5writing`、`6verity`、`math-modeling-algorithms`、`math-modeling-code-library`、`math-modeling-figures`、`math-modeling-prompt-templates`、`math-modeling-prompts`、`math-modeling-thinking`、`math-auto-max`、`paper-figure-mining`

**输入自 / 输出到**：R0 → R4、R8、R13

**候选上游**：本轮未找到 ≥1000★ 且含 SKILL.md 的仓库；不拿低星仓库凑数，下一轮定向搜。

## R4 办公与文档生产（专业生产 · 现有 22）

**定位**：Word/Excel/PPT/PDF 的读写改 + 场景化 + 格式转换。

**现有**：`docx`、`xlsx`、`pptx`、`pdf`、`officecli`、`officecli-docx`、`officecli-xlsx`、`officecli-pptx`、`officecli-academic-paper`、`officecli-data-dashboard`、`officecli-financial-model`、`officecli-pitch-deck`、`officecli-word-form`、`minimax-docx`、`ppt-master`、`ppt-fast-delivery`、`morph-ppt`、`morph-ppt-3d`、`markitdown-skill`、`pdf-image-text-extractor`、`knap`、`drawio`

**输入自 / 输出到**：R2、R3、R8、R9、R10、R19 → R10、R15

**候选上游**：本轮未找到 ≥1000★ 且含 SKILL.md 的仓库；不拿低星仓库凑数，下一轮定向搜。

## R5 MATLAB/Simulink 仿真（专业生产 · 现有 17）

**定位**：建模型→跑仿真→找瓶颈→写测试→出需求规格，覆盖 MBD 闭环。

**现有**：`matlab-debugging`、`matlab-review-code`、`matlab-testing`、`matlab-create-live-script`、`matlab-install-products`、`matlab-list-products`、`building-simulink-models`、`simulating-simulink-models`、`simulink-debug-commandline`、`simulink-interactions`、`simulink-profile-initialization`、`simulink-profiler-analyzer`、`simulink-solver-profiler-analyzer`、`testing-simulink-models`、`specifying-mbd-algorithms`、`specifying-plant-models`、`generate-requirement-drafts`

**输入自 / 输出到**：R14 → R1、R14

**候选上游**：本轮未找到 ≥1000★ 且含 SKILL.md 的仓库；不拿低星仓库凑数，下一轮定向搜。

## R6 知识管理（生活/平台 · 现有 11）

**定位**：笔记、画布、网页提取、读书、资讯、第二大脑。

**现有**：`obsidian`、`obsidian-cli`、`obsidian-bases`、`obsidian-markdown`、`obsidian-headless`、`json-canvas`、`defuddle`、`weread-skills`、`aihot`、`github-ip-finder`、`knap`、`graphify`、`understand`、`understand-chat`、`understand-dashboard`、`understand-diff`、`understand-domain`、`understand-explain`、`understand-figma`、`understand-knowledge`、`understand-onboard`

**输入自 / 输出到**：R7 → R0、R2、R10、R12

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | 154838 S | Apache-2.0 | 代码/文档/SQL/PDF → 知识图谱 | `npx skills add Graphify-Labs/graphify` |
| [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 120562 S | Apache-2.0 | 跨会话持久上下文 | `npx skills add thedotmack/claude-mem` |
| [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) | 94878 S | MIT | 代码 → 交互知识图谱 | `npx skills add Egonex-AI/Understand-Anything` |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 80563 S | — | 生态索引（864 SKILL.md） | `npx skills add ComposioHQ/awesome-claude-skills` |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 54877 S | MIT | Obsidian 官方技能（Markdown/Bases/Canvas） | `npx skills add obsidianmd/obsidian-skills` |
| [AgriciDaniel/claude-obsidian](https://github.com/AgriciDaniel/claude-obsidian) | 16826 A | MIT | 自组织第二大脑 | `npx skills add AgriciDaniel/claude-obsidian` |

- **Graphify-Labs/graphify**：graphify
  - 注意：154k★
- **thedotmack/claude-mem**：community-sweep；agent-cost-report；install；mem-search；host-observer；mem-setup；dashboard-chat-best-practices；eve-chat-template-eve
  - 注意：120k★
- **Egonex-AI/Understand-Anything**：understand-chat；understand-dashboard；understand-diff；understand-domain；understand-explain；understand-figma；understand-knowledge；understand-onboard
  - 注意：94k★
- **ComposioHQ/awesome-claude-skills**：artifacts-builder；brand-guidelines；canvas-design；changelog-generator；competitive-ads-extractor；-21risk-automation；-2chat-automation；ably-automation
  - 注意：80k★，清单
- **obsidianmd/obsidian-skills**：defuddle；json-canvas；knap；obsidian-bases；obsidian-cli；obsidian-headless；obsidian-markdown
  - 注意：54k★
- **AgriciDaniel/claude-obsidian**：autoresearch；canvas；defuddle；obsidian-bases；obsidian-markdown；save；think；wiki-cli
  - 注意：16k★

## R7 平台与自动化（生活/平台 · 现有 14）

**定位**：把能力接到 DSH 本体、浏览器、钉钉、低代码、n8n。

**现有**：`dsh-genui`、`dsh-plugin-install`、`ruflo`、`agent-bus`、`browser-skill`、`dingtalk-unified`、`openviking`、`yao-engine`、`nocobase`、`modlens`、`distilly`、`xiaoe-entitlement-query`、`ima-skills`、`openai-docs`、`release`、`ctx-doctor`、`ctx-stats`、`ctx-upgrade`、`ctx-doctor-mksglu`、`ctx-stats-mksglu`、`ctx-upgrade-mksglu`

**输入自 / 输出到**：R1 → R6、R8、R10、R11

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [mksglu/context-mode](https://github.com/mksglu/context-mode) | 34587 A | NOASSERTION | 把工具输出移出上下文（SQLite FTS5） | `npx skills add mksglu/context-mode` |

- **mksglu/context-mode**：release；ctx-doctor；ctx-stats；ctx-upgrade
  - 注意：34k★，本地插件

## R8 数据分析与 BI（专业生产 · 现有 3）

**定位**：SQL/表格 → 清洗 → 指标 → 图 → 业务结论/看板。

**现有**：`officecli-data-dashboard`、`math-modeling-figures`、`xlsx`、`user-research-skill`

**输入自 / 输出到**：R2、R3、R9、R11、R17 → R4、R9、R19

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [cookiy-ai/user-research-skill](https://github.com/cookiy-ai/user-research-skill) | 1577 B | MIT | 用户研究：访谈/问卷/量化 | `npx skills add cookiy-ai/user-research-skill` |


## R9 投资与金融（专业生产 · 现有 3）

**定位**：行情/财报/基金/估值/组合，从数据到决策备忘录。

**现有**：`a-stock-data`、`zhengxi-views`、`officecli-financial-model`、`trader-alerts`、`trader-analyst`、`trader-broker`、`trader-budget`、`trader-entry`、`trader-exit`、`trader-news`、`trader-pelosi`、`trader-risk`、`trader-scanner`、`trader-timemachine`

**输入自 / 输出到**：R8 → R4、R10、R19

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 10100 A | MIT | 日内交易分析 | `npx skills add Jakeschincariol/day-trader-skill` |
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 8935 B | MIT | 交易分析技能集 | `npx skills add tradermonty/claude-trading-skills` |
| [AlphaGBM/skills](https://github.com/AlphaGBM/skills) | 3224 B | MIT | 量化/因子技能 | `npx skills add AlphaGBM/skills` |
| [RKiding/Awesome-finance-skills](https://github.com/RKiding/Awesome-finance-skills) | 3148 B | Apache-2.0 | 金融技能清单 | `npx skills add RKiding/Awesome-finance-skills` |
| [ginlix-ai/LangAlpha](https://github.com/ginlix-ai/LangAlpha) | 2351 B | Apache-2.0 | 金融分析 agent 技能 | `npx skills add ginlix-ai/LangAlpha` |
| [questflowai/investorskills](https://github.com/questflowai/investorskills) | 1950 B | MIT | 投资人视角分析 | `npx skills add questflowai/investorskills` |


## R10 内容与增长（增长 · 现有 4）

**定位**：选题→写稿→配图→分发→投放→归因→留存。

**现有**：`khazix-writer`、`aihot`、`hv-analysis`、`skill-comply`、`humanizer`、`ai-visibility`、`backlink-check`、`competitor-gap`、`content-brief`、`keyword-research`、`rank-tracking`、`seo-audit`、`seo-vs-ads`、`release-skills`、`baoyu-article-illustrator`、`baoyu-comic`、`baoyu-compress-image`、`baoyu-cover-image`、`baoyu-danger-gemini-web`、`baoyu-danger-x-to-markdown`、`baoyu-diagram`、`baoyu-electron-extract`、`baoyu-format-markdown`、`baoyu-image-gen`、`baoyu-infographic`、`baoyu-markdown-to-html`、`baoyu-podcast-summary`、`baoyu-post-to-wechat`、`baoyu-post-to-weibo`、`baoyu-post-to-x`、`baoyu-slide-deck`、`baoyu-translate`、`baoyu-url-to-markdown`、`baoyu-wechat-summary`、`baoyu-xhs-images`、`baoyu-youtube-transcript`

**输入自 / 输出到**：R6、R8、R9、R13、R15 → R11、R18、R19

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 74875 S | MIT | 去 AI 味写作 | `npx skills add blader/humanizer` |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 63312 S | MIT | CRO/文案/SEO/分析/增长工程 | `npx skills add coreyhaines31/marketingskills` |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 33200 A | MIT | 26 子技能 + 19 子代理的 SEO | `npx skills add AgriciDaniel/claude-seo` |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28046 A | MIT | 封面/文章配图/漫画/信息图 | `npx skills add JimLiu/baoyu-skills` |
| [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | 11420 A | MIT | 12 个广告平台的投放运营 | `npx skills add AgriciDaniel/claude-ads` |
| [Ryze-AI-Adgent/open-seo-mcp-skills](https://github.com/Ryze-AI-Adgent/open-seo-mcp-skills) | 10704 A | MIT | SEO/GEO MCP + 技能 | `npx skills add Ryze-AI-Adgent/open-seo-mcp-skills` |
| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 10273 A | MIT | 运营 Instagram：Reels/钩子/研究 | `npx skills add Jakeschincariol/instagram-agent-skill` |
| [zenstory-ai/oh-story-claudecode](https://github.com/zenstory-ai/oh-story-claudecode) | 8998 B | MIT | 网文写作：扫榜/拆文/大纲/去 AI 味 | `npx skills add zenstory-ai/oh-story-claudecode` |
| [irinabuht12-oss/marketing-skills](https://github.com/irinabuht12-oss/marketing-skills) | 8500 B | — | 49 个营销技能 | `npx skills add irinabuht12-oss/marketing-skills` |
| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 8274 B | MIT | 社交研究/评论挖掘/竞品拆解 | `npx skills add ScrapeCreators/social-media-research-skills` |

- **coreyhaines31/marketingskills**：ab-testing；ad-creative；ads；ai-seo；analytics；aso；attribution；churn-prevention
  - 注意：63k★，53 skills，带触发评测
- **AgriciDaniel/claude-seo**：seo-ahrefs；seo-image-gen；seo-bing；seo-dataforseo；seo-firecrawl；seo-matomo；seo-posthog；seo-profound
  - 注意：33k★
- **JimLiu/baoyu-skills**：release-skills；baoyu-article-illustrator；baoyu-comic；baoyu-compress-image；baoyu-cover-image；baoyu-danger-gemini-web；baoyu-danger-x-to-markdown；baoyu-diagram
  - 注意：28k★，中文友好
- **AgriciDaniel/claude-ads**：ads；ads-amazon；ads-apple；ads-attribution；ads-audit；ads-budget；ads-competitor；ads-create
  - 注意：11k★
- **Ryze-AI-Adgent/open-seo-mcp-skills**：ai-visibility；backlink-check；competitor-gap；content-brief；keyword-research；rank-tracking；seo-audit；seo-vs-ads
  - 注意：10.7k★
- **Jakeschincariol/instagram-agent-skill**：ig-audit；ig-caption；ig-carousel；ig-comment；ig-dm；ig-human；ig-plan；ig-profile
  - 注意：10k★
- **zenstory-ai/oh-story-claudecode**：browser-cdp；story-cover；story-deslop；story-import；story-long-analyze；story-long-scan；story-long-write；story-publish
  - 注意：9k★，中文
- **irinabuht12-oss/marketing-skills**：ab-test-analyzer；ab-test-setup-and-analysis；account-structure-review；ad-copy-variant-generator；ad-extension-audit；ad-spend-allocator；ai-visibility-audit；anomaly-detection
  - 注意：8.5k★
- **ScrapeCreators/social-media-research-skills**：ad-library-teardown；audience-research；comment-mining；competitor-social-research；content-repurposing；creator-profile-teardown；influencer-prospecting；outlier-post-finder
  - 注意：8.3k★

## R11 电商与运营（增长 · 现有 1）

**定位**：选品/投放/详情页/库存/履约/利润，DTC 全链路。

**现有**：`xiaoe-entitlement-query`、`ecommerce-visual-copywriting-skill`

**输入自 / 输出到**：R8、R10 → R8、R9、R18

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [nexscope-ai/eCommerce-Skills](https://github.com/nexscope-ai/eCommerce-Skills) | 1572 B | MIT | 电商运营技能集 | `npx skills add nexscope-ai/eCommerce-Skills` |
| [feichanggege/ecommerce-visual-copywriting-skill](https://github.com/feichanggege/ecommerce-visual-copywriting-skill) | 1553 B | MIT | 电商视觉文案 | `npx skills add feichanggege/ecommerce-visual-copywriting-skill` |


## R12 教育与学习（增长 · 现有 4）

**定位**：备课、课程对齐、评估、学习科学、个别化支持。

**现有**：`trae-learning-prompts`、`interrogative-learning`、`special-language-weak`、`cangjie-skill`

**输入自 / 输出到**：R6 → R10、R18

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [GarethManning/education-agent-skills](https://github.com/GarethManning/education-agent-skills) | 1049 B | NOASSERTION | 教育技能：备课/评估/课程 | `npx skills add GarethManning/education-agent-skills` |


## R13 设计与前端（专业生产 · 现有 3）

**定位**：设计系统、视觉规范、React/Next 性能、可访问性、UI 验收。

**现有**：`drawio`、`dsh-genui`、`screenshot`、`taste-skill`、`unslop`、`archify`、`archify-review`、`archify-tuning`、`archify-pr`、`banner-design`、`brand`、`design`、`design-system`、`slides`、`ui-styling`、`ui-ux-pro-max`、`banner-design-nextlevelbuilder`、`brand-nextlevelbuilder`、`design-nextlevelbuilder`、`design-system-nextlevelbuilder`、`slides-nextlevelbuilder`、`ui-styling-nextlevelbuilder`

**输入自 / 输出到**：R1、R2、R3、R10、R15 → R4、R10、R11

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 155804 S | MIT | 专业 UI/UX 设计智能 | `npx skills add nextlevelbuilder/ui-ux-pro-max-skill` |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 122881 S | MIT | 品味：艺术指导/参考图/浏览器校验 | `npx skills add Leonxlnx/taste-skill` |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 118807 S | Apache-2.0 | 设计词汇：polish/bolder/critique/audit | `npx skills add pbakaus/impeccable` |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | 110141 S | Apache-2.0 | 设计 agent 工作台 | `npx skills add nexu-io/open-design` |
| [tt-a1i/archify](https://github.com/tt-a1i/archify) | 101362 S | Apache-2.0 | 想法/代码 → 图（10 种） | `npx skills add tt-a1i/archify` |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 62757 S | MIT | 反 AI-slop 的设计技能 | `npx skills add Nutlope/hallmark` |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 35136 A | — | 前端规范/React 性能/写作规范 | `npx skills add vercel-labs/agent-skills` |
| [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) | 31223 A | MIT | 中文交付设计：网页/原型/海报/PPTX | `npx skills add alchaincyf/huashu-design` |
| [heydamir/unslop](https://github.com/heydamir/unslop) | 23400 A | CC-BY-4.0 | 把 AI 味 UI 改成设计过的界面 | `npx skills add heydamir/unslop` |
| [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 15999 A | MIT | 网页设计/知识检索/生图 | `npx skills add ConardLi/garden-skills` |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 14095 A | Apache-2.0 | Stitch MCP 配套 UI 技能 | `npx skills add google-labs-code/stitch-skills` |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 8065 B | MIT | Logo 设计流程/SVG | `npx skills add kaankiziltug/logo-design-skill` |

- **nextlevelbuilder/ui-ux-pro-max-skill**：banner-design；brand；design-system；design；slides；ui-styling；ui-ux-pro-max
  - 注意：155k★，13 skills
- **Leonxlnx/taste-skill**：taste-skill
  - 注意：122k★
- **pbakaus/impeccable**：impeccable；audit
  - 注意：118k★，27 skills
- **nexu-io/open-design**：od-contribute；sample-plugin；aster-atelier；audio-jingle；blog-post；clinical-case-report；contact-widget；critique
  - 注意：110k★，565 SKILL.md
- **tt-a1i/archify**：archify-review；archify-tuning；simplify-codebase；test-value；archify-pr；archify
  - 注意：101k★
- **Nutlope/hallmark**：hallmark
  - 注意：62k★
- **vercel-labs/agent-skills**：composition-patterns；deploy-to-vercel；react-best-practices；react-native-skills；react-view-transitions；vercel-cli-with-tokens；vercel-optimize；web-design-guidelines
  - 注意：35k★，9 skills
- **heydamir/unslop**：unslop
  - 注意：23k★
- **ConardLi/garden-skills**：beautiful-article；gpt-image-2；kb-retriever；motion-showreel；web-design-engineer；web-video-presentation
  - 注意：16k★
- **google-labs-code/stitch-skills**：react-components；react-native；react-vite-dashboard；remotion；shadcn-ui；code-to-design；extract-design-md；extract-static-html
  - 注意：14k★
- **kaankiziltug/logo-design-skill**：logo-design
  - 注意：8k★

## R14 硬件与嵌入式（专业生产 · 现有 2）

**定位**：引脚/外设/固件/ROS/控制，和仿真圈闭环。

**现有**：`ros-shoot-race-method`、`simulink-interactions`

**输入自 / 输出到**：R5 → R1、R5

**候选上游**：本轮未找到 ≥1000★ 且含 SKILL.md 的仓库；不拿低星仓库凑数，下一轮定向搜。

## R15 创意与多媒体（生活/平台 · 现有 5）

**定位**：3D、游戏、音乐、视频、动效、图片生成与理解。

**现有**：`morph-ppt`、`morph-ppt-3d`、`speech`、`transcribe`、`modlens`、`directing-stickman-videos`、`captions-overlay`、`changelog-video`、`cut-the-curve`、`motion-doctrine`、`oversized-cursor`、`seam-craft`、`captions-overlay-heygen-com`、`changelog-video-heygen-com`、`cut-the-curve-heygen-com`、`motion-doctrine-heygen-com`、`oversized-cursor-heygen-com`、`seam-craft-heygen-com`、`canopy-part-title`、`code-slice-hero`、`cuboid-carousel`、`frost-sequence-camera-orbit`、`glass-shard-title`、`orbit-card`、`wireframe-portal-title`、`figma`、`hyperframes`、`hyperframes-cli`、`hyperframes-registry`、`media-use`、`remotion-to-hyperframes`、`reverse-any-video`、`slideshow`、`style-sampling`

**输入自 / 输出到**：R2、R4、R13 → R10、R13、R4

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [heygen-com/hyperframes](https://github.com/heygen-com/hyperframes) | 92432 S | Apache-2.0 | 开源 AI 视频编辑器 | `npx skills add heygen-com/hyperframes` |
| [OpenMontageInc/OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | 84222 S | AGPL-3.0 | agantic 视频生产：12 管线/100+ 工具 | `npx skills add OpenMontageInc/OpenMontage` |
| [Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) | 41367 A | MIT | 游戏工作室：49 agents/75 skills | `npx skills add Donchitos/Claude-Code-Game-Studios` |
| [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | 23447 A | Apache-2.0 | 产品宣传片（Remotion） | `npx skills add Vincentwei1021/video-shotcraft` |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 12507 A | MIT | 42 个 FFmpeg 工具 + MCP | `npx skills add kajisho5/ffmpeg-skill` |
| [rehan-remade/universal-modder](https://github.com/rehan-remade/universal-modder) | 9949 B | MIT | 游戏 mod 技能 | `npx skills add rehan-remade/universal-modder` |
| [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director) | 9027 B | MIT | 脚本 → 火柴人动画 | `npx skills add kaomei/stickman-video-director` |

- **heygen-com/hyperframes**：captions-overlay；changelog-video；cut-the-curve；motion-doctrine；oversized-cursor；seam-craft；canopy-part-title；code-slice-hero
  - 注意：92k★
- **OpenMontageInc/OpenMontage**：3d-asset-generation；acestep；agents；ai-video-gen；atlas-cloud；avatar-video；azure-speech-to-text；azure-text-to-speech
  - 注意：84k★，AGPL
- **Donchitos/Claude-Code-Game-Studios**：adopt；architecture-decision；architecture-review；art-bible；asset-audit；asset-spec；balance-check；brainstorm
  - 注意：41k★
- **kajisho5/ffmpeg-skill**：build-artifacts；ci-pipeline-synthesizer；code-review；concurrent-branches；cross-surface-changes；defect-reports；destructive-operations；edge-probe
  - 注意：12.5k★
- **rehan-remade/universal-modder**：asset-pipeline；blitz3d-decomp；fal-assets；game-automation；game-recon；game-research-websearch；mashup-mods；mod-any-game
  - 注意：9.9k★
- **kaomei/stickman-video-director**：directing-stickman-videos
  - 注意：9k★

## R16 法律与合规（专业生产 · 现有 0）

**定位**：合同初筛、条款风险、合规清单、留痕。

**现有**：无（这是本次要补的空白圈）

**输入自 / 输出到**：R0 → R19、R1

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [zubair-trabzada/ai-legal-claude](https://github.com/zubair-trabzada/ai-legal-claude) | 1871 B | — | 法律文书/合同审阅 | `npx skills add zubair-trabzada/ai-legal-claude` |


## R17 医疗与健康（生活/平台 · 现有 0）

**定位**：健康数据、临床资料整理、可穿戴数据解读（只做辅助）。

**现有**：无（这是本次要补的空白圈）

**输入自 / 输出到**：R8 → R6、R8

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [aipoch/medical-research-skills](https://github.com/aipoch/medical-research-skills) | 2098 B | MIT | 医学研究技能 | `npx skills add aipoch/medical-research-skills` |


## R18 职业与 HR（增长 · 现有 1）

**定位**：简历/面试/作品集；招聘侧 JD/筛选/面试题。

**现有**：`user-speaking-style`、`executive-resume-writer`、`interview-prep-generator`、`job-description-analyzer`、`linkedin-profile-optimizer`、`offer-comparison-analyzer`、`portfolio-case-study-writer`、`reference-list-builder`、`academic-cv-builder`、`application-form-filler`、`career-changer-translator`、`cold-email-writer`、`cover-letter-generator`、`creative-portfolio-resume`、`executive-resume-writer-paramchoudhary`、`interview-prep-generator-paramchoudhary`、`job-description-analyzer-paramchoudhary`、`linkedin-profile-optimizer-paramchoudhary`、`offer-comparison-analyzer-paramchoudhary`、`portfolio-case-study-writer-paramchoudhary`、`reference-list-builder-paramchoudhary`、`resume-ats-optimizer`、`resume-bullet-writer`、`resume-formatter`、`resume-quantifier`、`resume-section-builder`、`resume-tailor`、`resume-version-manager`、`salary-negotiation-prep`、`tech-resume-optimizer`

**输入自 / 输出到**：R10、R12 → R10、R19

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) | 3387 B | MIT | 简历/面试/JD 分析/offer 对比/作品集 | `npx skills add Paramchoudhary/ResumeSkills` |


## R19 产品与项目（增长 · 现有 7）

**定位**：PRD、路线图、需求拆解、进度与协作（Notion/Linear）。

**现有**：`prd`、`linear`、`notion-knowledge-capture`、`notion-meeting-intelligence`、`notion-research-documentation`、`notion-spec-to-implementation`、`openai-docs`

**输入自 / 输出到**：R8、R9、R18 → R1、R10

**候选上游（未安装）**

| 仓库 | ★ | 许可证 | 补什么 | 装法 |
|---|---|---|---|---|
| [mohitagw15856/pm-claude-skills](https://github.com/mohitagw15856/pm-claude-skills) | 1616 B | MIT | 产品管理技能 | `npx skills add mohitagw15856/pm-claude-skills` |


## 圈与圈怎么相互影响

| 从 | 到 | 流动的东西 |
|---|---|---|
| R0 | 全部 | 规则、分级、交接、复盘：每个圈开工前/收尾都走这里 |
| R2 | R4 | 论文写完转 Word（nature-paper2word） |
| R2 | R13 | 论文配图规范（academic-figure） |
| R2 | R15 | 论文/组会 PPT（academic-ppt） |
| R3 | R8 | 数模的数据清洗与统计 |
| R3 | R13 | 技术路线图/算法结构图（4drawio） |
| R3 | R4 | 数模论文排版（5writing/6verity） |
| R8 | R9 | 行情/财报数据 → 估值 |
| R8 | R11 | 电商指标 → 投放/库存决策 |
| R8 | R19 | 产品指标 → 路线图 |
| R9 | R4 | 投资备忘录/财报摘要（officecli-financial-model） |
| R9 | R10 | 市场观点 → 内容（zhengxi-views 风格） |
| R10 | R13 | 封面/配图/信息图（baoyu/设计规范） |
| R10 | R11 | 内容 → 商品详情/广告素材 |
| R10 | R18 | 个人品牌/作品集 |
| R11 | R8 | 订单/漏斗/留存回流数据 |
| R11 | R9 | 利润/现金流 → 财务模型 |
| R12 | R10 | 课程/学习内容 → 公开内容 |
| R13 | R4 | 设计稿 → 文档/PPT 模板 |
| R13 | R15 | 设计 → 3D/动效 |
| R14 | R5 | 硬件在环/plant model |
| R5 | R14 | 控制算法 → 固件 |
| R5 | R1 | 代码生成/测试 |
| R15 | R10 | 视频/音乐/3D 资产 → 内容 |
| R16 | R19 | 合同条款 → 项目范围/风险 |
| R16 | R0 | 合规红线 → 协作规则 |
| R17 | R8 | 健康数据 → 指标/趋势 |
| R18 | R12 | 岗位能力 → 学习计划 |
| R19 | R1 | 需求 → 实现 |
| R19 | R10 | 产品故事 → 发布内容 |
| R6 | R0 | 经验/知识 → 规则与复盘 |
| R7 | R6 | 自动化采集 → 知识库 |
| R7 | R8 | n8n/浏览器 → 数据管道 |
| R1 | R7 | 部署/CI → 平台自动化 |

### 四条跨圈主链

1. **研究 → 发表**：R2 学术 → R13 设计（配图）→ R4 文档（Word/PPT）→ R10 内容（宣传）。
2. **数据 → 决策 → 钱**：R8 数据分析 → R9 金融/估值 → R19 产品决策 → R4 报告。
3. **增长飞轮**：R10 内容 → R13 视觉 → R11 电商转化 → R8 数据归因 → 回到 R10 选题。
4. **硬件产品闭环**：R14 嵌入式 → R5 仿真验证 → R1 固件/交付 → R15 演示资产 → R10 发布。

### 三条约束

- **R0 是闸门**：任何圈开工前走 `pre-work-alignment`/`design-and-plan`，收尾走 `experience-capture`+`neat-freak`。
- **R16/R17 是刹车**：法律与医疗圈只做初筛/整理，不出专业结论；缺这两个圈时，相关任务应显式降级为「资料整理」。
- **R7 是放大器**：平台/自动化圈不生产内容，只把其他圈的重复动作变成脚本/工作流。

## 扩展路线（高星优先，三批）

### 第一批：S 级（≥50k★），先装/先读结构

| 仓库 | ★ | 圈 | 补什么 |
|---|---|---|---|
| `mattpocock/skills` | 335k | R1 | 真实工程师的 .agents 技能集，39 个 |
| `affaan-m/ECC` | 313k | R1/R0 | harness 性能，1089 个（先挑，别全装） |
| `nextlevelbuilder/ui-ux-pro-max-skill` | 156k | R13 | UI/UX 设计智能，13 个 |
| `Leonxlnx/taste-skill` | 123k | R13/R15 | 品味/艺术指导 |
| `JuliusBrussee/caveman` | 124k | R0/R7 | token 压缩，省上下文 |
| `addyosmani/agent-skills` | 121k | R1 | 生产级工程技能，26 个 |
| `pbakaus/impeccable` | 119k | R13 | 设计词汇/评审，27 个 |
| `nexu-io/open-design` | 110k | R13/R15 | 设计工作台，565 个 |
| `blader/humanizer` | 75k | R10/R2 | 去 AI 味写作 |
| `coreyhaines31/marketingskills` | 63k | R10 | 增长工程，53 个，带触发评测 |
| `Imbad0202/academic-research-skills` | 59k | R2 | 研究→写作→审稿→修回 |
| `K-Dense-AI/scientific-agent-skills` | 59k | R2/R8 | AI Scientist，177 个 |
| `obsidianmd/obsidian-skills` | 55k | R6 | Obsidian 官方 7 个 |
| `NVIDIA/SkillSpector` | 28k | R0 | 装任何第三方 skill 前先跑它的安全扫描 |

### 第二批：A/B 级（1k–50k★），按圈挑子集

| 圈 | 候选 |
|---|---|
| R1 工程 | `wshobson/agents`(43k/185)、`alirezarezvani/claude-skills`(31k/501)、`mukul975/Anthropic-Cybersecurity-Skills`(37k/818)、`zhaoxuya520/reverse-skill`(45k)、`SnailSploit/Claude-Red`(12k) |
| R13 设计 | `tt-a1i/archify`(101k)、`Nutlope/hallmark`(63k)、`heydamir/unslop`(23k)、`google-labs-code/stitch-skills`(14k)、`alchaincyf/huashu-design`(31k)、`ConardLi/garden-skills`(16k)、`kaankiziltug/logo-design-skill`(8k) |
| R10 增长 | `AgriciDaniel/claude-seo`(33k/40)、`AgriciDaniel/claude-ads`(11k/34)、`irinabuht12-oss/marketing-skills`(8.5k/49)、`Ryze-AI-Adgent/open-seo-mcp-skills`(11k)、`ScrapeCreators/social-media-research-skills`(8.3k)、`Jakeschincariol/instagram-agent-skill`(10k)、`zenstory-ai/oh-story-claudecode`(9k)、`JimLiu/baoyu-skills`(28k) |
| R9 金融 | `Jakeschincariol/day-trader-skill`(10k/11)、`tradermonty/claude-trading-skills`(9k/94)、`AlphaGBM/skills`(3.2k)、`RKiding/Awesome-finance-skills`(3.1k)、`questflowai/investorskills`(2k)、`ginlix-ai/LangAlpha`(2.4k) |
| R6 知识 | `Graphify-Labs/graphify`(155k)、`thedotmack/claude-mem`(121k/47)、`Egonex-AI/Understand-Anything`(95k)、`AgriciDaniel/claude-obsidian`(17k)、`ComposioHQ/awesome-claude-skills`(81k/864 清单) |
| R8 数据 | `cookiy-ai/user-research-skill`(1.6k) + K-Dense/Bryce 里的数据部分 |
| R11 电商 | `nexscope-ai/eCommerce-Skills`(1.6k/162)、`feichanggege/ecommerce-visual-copywriting-skill`(1.6k) |
| R12 教育 | `GarethManning/education-agent-skills`(1k/165) |
| R16 法律 | `zubair-trabzada/ai-legal-claude`(1.9k/14) |
| R17 医疗 | `aipoch/medical-research-skills`(2.1k/605) |
| R18 职业 | `Paramchoudhary/ResumeSkills`(3.4k/29) |
| R19 产品 | `mohitagw15856/pm-claude-skills`(1.6k) |

### 第三批：大件或要环境

| 候选 | 圈 | 前置/风险 |
|---|---|---|
| `OpenMontageInc/OpenMontage`(84k/141) | R15 | **AGPL-3.0**，商用要评估 |
| `heygen-com/hyperframes`(92k/29) | R15 | 视频编辑环境 |
| `Vincentwei1021/video-shotcraft`(23k) | R15 | Remotion |
| `kajisho5/ffmpeg-skill`(12.5k/19) | R15 | 本机 ffmpeg |
| `Donchitos/Claude-Code-Game-Studios`(41k/78) | R15 | 49 agents，先挑 |
| `rehan-remade/universal-modder`(10k/39) | R15 | 游戏 mod，版权风险 |
| `brycewang-stanford/Auto-Empirical-Research-Skills`(5.2k/1263) | R2/R8 | 体量极大 |

### 星低的不进库

上一轮列的 `SkillMedev/data-analyst-toolkit`(0★)、`JG236/claude-education-skills`(0★)、`shopchief`(0★)、`claudius-ars/embedded-agent-skills`(22★)、`ship-mobile-app`(8★)、`design-system-skills`(0★)、`second-brain-builder`(0★)、`code-katz/roadmap`(0★)、`ssurmic/claude-investment-skills`(3★)、`evolsb/claude-legal-skill`(522★) 等，**已从候选表移除**；它们作为“低星不采用”记录在 `registry/rejected-low-star.json`。

### 装之前三道闸

1. **许可证**：`—` 表示无 license 文件（默认保留所有权利，只能本地自用，不能随库分发）；AGPL 的 OpenMontage 商用要单独评估。
2. **权限**：会读文件/跑命令/联网的，先过 `NVIDIA/SkillSpector` 或本地 `skill-security-audit`。
3. **专业边界**：R16 法律、R17 医疗只做初筛与整理，不输出专业结论。
