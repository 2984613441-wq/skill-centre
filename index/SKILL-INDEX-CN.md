# Skill 索引（中文 · 上游可溯源版）

> 生成：2026-11-29 · 由 `scripts/build_index.py` 从 `registry/skills.json` 渲染，勿手改。
> 范围：本机 5 个 Skill 根目录（`.agents` / `.claude` / `.cc-switch` / `.dsh` / `.codex`）的并集，共 **189** 个。
> 图例：✅ 已核实 / 🔗 正文自称 / 🟡 推定 / 🏪 商铺 / 🏠 本机自建 / ❔ 未知；**Δ** = 各副本正文不一致（漂移）。
> `†` = 类别由关键词推定（原中文索引未收录）。

## 🏆 比赛（33）

| 中文名 | Skill ID | 干什么 | 上游 | 状态 |
|---|---|---|---|---|
| 加引用 | `academic-cite` | 分段找支撑文献、导出 EndNote/RIS | Yuan1z0825/nature-skills | ✅ |
| 数据可用性声明 | `academic-data` | Data Availability、仓库选择 | Yuan1z0825/nature-skills | ✅ |
| 配图 | `academic-figure` | Python 或 R 出投稿级图 | Yuan1z0825/nature-skills | ✅ |
| 论文润色 | `academic-polish` | 中译英、语言润色、LaTeX 排版救火 | Yuan1z0825/nature-skills | ✅ |
| 论文做 PPT | `academic-ppt` | 组会/文献汇报用 | Yuan1z0825/nature-skills | ✅ |
| 读论文 | `academic-read` | 中英对照全文、图表归位 | Yuan1z0825/nature-skills | ✅ |
| 回审稿意见 | `academic-response` | 逐点回复、返修信 | Yuan1z0825/nature-skills | ✅ |
| 模拟审稿 | `academic-review` | 审稿人视角评估，含旧 nature-reviewer 的专项 refs 与 5 个测试 | Yuan1z0825/nature-skills | ✅ |
| 找文献 | `academic-search` | 多源检索、引文核对、格式转换 | Yuan1z0825/nature-skills | ✅ |
| 论文写作 | `academic-write` | 从零起草摘要/引言/讨论 | Yuan1z0825/nature-skills | ✅ |
| 文献下载 | `nature-downloader` | 合法全文、CNKI 机构访问、OA 检索 | Yuan1z0825/nature-skills | ✅ Δ |
| 图片转 PPT | `nature-image2ppt` | 截图/扫描 PDF 还原可编辑 PPT | Yuan1z0825/nature-skills | ✅ |
| 文献流水线 | `nature-literature-pipeline` | 多源检索→打分→精读→归档，带 cron | Yuan1z0825/nature-skills | ✅ |
| 精读卡 | `nature-paper-card` | 方法拆解、证据链、局限、研究想法 | Yuan1z0825/nature-skills | ✅ |
| 论文翻译 | `nature-paper-trans` | 英文 PDF 逐页译中文、保版式 | Yuan1z0825/nature-skills | ✅ |
| 精读 X-ray | `nature-paper-xray` | 还原作者真实思路，不只看摘要 | Yuan1z0825/nature-skills | ✅ |
| 转 Word | `nature-paper2word` | 学术 MD → 期刊格式 Word，OMML 公式、三线表、GB/T 7714 | Yuan1z0825/nature-skills | ✅ |
| 引用验证 | `nature-ref-verifier` | 逐条多源交叉验证，查卷年/DOI 冲突 | Yuan1z0825/nature-skills | ✅ |
| （共享包） | `nature-shared` | nature 系列内部共享规范，不单独触发 | Yuan1z0825/nature-skills | ✅ |
| 统计审查 | `nature-statistics` | 实验单元、检验、图注统计 | Yuan1z0825/nature-skills | ✅ |
| 搭论文骨架 | `paper-spine` | 期刊/会议/报告通用 | — | 🏠 Δ |
| 启动数模流程 | `1start-mathmodel` | 询问偏好、生成 plan.md/todo.md、按阶段调度 | jihe520/MathModelAgent | 🟡 |
| 赛题分析建模 | `2analysis-modeling` | 拆赛题、读附件、选模型、定变量假设 | jihe520/MathModelAgent | 🟡 Δ |
| 编程求解出图 | `3coding-visual` | 写可复现代码、验证约束、出数据图 | jihe520/MathModelAgent | 🟡 Δ |
| 技术路线图 | `4drawio` | 流程图、算法结构图、系统架构图 | jihe520/MathModelAgent | 🟡 Δ |
| 论文写作排版 | `5writing` | Typst/LaTeX 模板、章节组织、编译 | jihe520/MathModelAgent | 🟡 Δ |
| 验证验收 | `6verity` | 章节/引用/数值一致性/可复现/编译就绪检查 | jihe520/MathModelAgent | 🟡 Δ |
| 算法选型 | `math-modeling-algorithms` | 预测/评价/优化/分类/聚类 怎么选 | jihe520/MathModelAgent | 🟡 Δ |
| 代码库 | `math-modeling-code-library` | 现成的 MATLAB/Python 实现 | jihe520/MathModelAgent | 🟡 Δ |
| 出图 | `math-modeling-figures` | 24 种图型 + 中文字体配置 | jihe520/MathModelAgent | 🟡 |
| 提示词模板 | `math-modeling-prompt-templates` | 美赛 MCM/ICM 各题型模板 | jihe520/MathModelAgent | 🟡 |
| 调 DeepSeek 求解 | `math-modeling-prompts` | 子问题求解、答案等价性校验 | jihe520/MathModelAgent | 🟡 |
| 挖别人论文的图 | `paper-figure-mining` | 评估哪些图能借用改编 | jihe520/MathModelAgent | 🟡 |

## 📚 学术论文（1）

| 中文名 | Skill ID | 干什么 | 上游 | 状态 |
|---|---|---|---|---|
| 开题报告 | `nature-proposal-writer` | FILE_EXISTS / 研究计划/申请书（触发名 `researchwrite`） | — | 🏠 |

## 💻 代码（58）

| 中文名 | Skill ID | 干什么 | 上游 | 状态 |
|---|---|---|---|---|
| — † | `gh-address-comments` | Help address review/issue comments on th | openai/skills | ✅ |
| — † | `gh-fix-ci` | Use when a user asks to debug or fix fai | openai/skills | ✅ |
| — † | `jupyter-notebook` | Use when the user asks to create, scaffo | openai/skills | ✅ |
| — † | `migrate-to-codex` | Migrate supported instruction files, ski | openai/skills | ✅ |
| — † | `netlify-deploy` | Deploy web projects to Netlify using the | openai/skills | ✅ |
| — † | `playwright-interactive` | Persistent browser and Electron interact | openai/skills | ✅ |
| — † | `render-deploy` | Deploy applications to Render by analyzi | openai/skills | ✅ |
| — † | `ros-shoot-race-method` | ROS Noetic / Gazebo 射击比赛的可复用工作方法。用户提到 RO | — | 🏠 |
| — † | `security-best-practices` | Perform language and framework specific  | openai/skills | ✅ |
| — † | `security-ownership-map` | Analyze git repositories to build a secu | openai/skills | ✅ |
| — † | `security-threat-model` | Repository-grounded threat modeling that | openai/skills | ✅ |
| — † | `sentry` | Use when the user asks to inspect Sentry | openai/skills | ✅ |
| — † | `skill-creator` | Create new skills, modify and improve ex | anthropics/skills | ✅ Δ |
| — † | `skill-list-docx` | 把本机 .claude / .agents / .dsh 三个 skill 目录 | — | 🏠 |
| — † | `skill-selection` | 为当前任务或项目阶段从可用技能库查找 Skill，核对当前条件并动态调整搭配，用 | — | 🏠 |
| — † | `vercel-deploy` | Deploy applications and websites to Verc | openai/skills | ✅ |
| — † | `winui-app` | Bootstrap, develop, and design modern Wi | openai/skills | ✅ |
| — † | `workflow-guidance` | Apply the user's established Codex workf | — | 🏠 Δ |
| — † | `yeet` | Use only when the user explicitly asks t | openai/skills | ✅ |
| 建 Simulink 模型 | `building-simulink-models` | 改结构、参数、端口、连线 | matlab/simulink-agentic-toolkit | 🟡 |
| 从模型出需求草稿 | `generate-requirement-drafts` | 由 Simulink 模型起草需求文档 | matlab/simulink-agentic-toolkit | 🟡 |
| MATLAB 活脚本 | `matlab-create-live-script` | 带公式和图的教程文档 | matlab/simulink-agentic-toolkit | 🟡 |
| MATLAB 调试 | `matlab-debugging` | 断点、工作区检查、错误诊断 | matlab/simulink-agentic-toolkit | 🟡 |
| 装 MATLAB 产品 | `matlab-install-products` | 命令行用 mpm 装 MATLAB/工具箱 | matlab/simulink-agentic-toolkit | 🟡 |
| 列 MATLAB 产品 | `matlab-list-products` | 看某个安装目录里装了哪些产品 | matlab/simulink-agentic-toolkit | 🟡 |
| MATLAB 审代码 | `matlab-review-code` | 按 MathWorks 规范审 | matlab/simulink-agentic-toolkit | 🟡 |
| MATLAB 测试 | `matlab-testing` | 单元测试、覆盖率 | matlab/simulink-agentic-toolkit | 🟡 |
| 跑 Simulink | `simulating-simulink-models` | 参数扫描、数据探索 | matlab/simulink-agentic-toolkit | 🟡 |
| Simulink 调试 | `simulink-debug-commandline` | 特定模块结果不对时 | matlab/simulink-agentic-toolkit | 🟡 |
| Simulink 当前上下文 | `simulink-interactions` | 说"这个模型/这个模块"时定位到当前选中的 | matlab/simulink-agentic-toolkit | 🟡 |
| Simulink 初始化分析 | `simulink-profile-initialization` | 分析模型编译/初始化阶段慢在哪 | matlab/simulink-agentic-toolkit | 🟡 |
| Simulink 测速 | `simulink-profiler-analyzer` | 找仿真瓶颈 | matlab/simulink-agentic-toolkit | 🟡 |
| Simulink 求解器分析 | `simulink-solver-profiler-analyzer` | 跑 Solver Profiler 并解读结果 | matlab/simulink-agentic-toolkit | 🟡 |
| 算法规格（MBD） | `specifying-mbd-algorithms` | 基于模型设计写系统/架构/实现/测试规格 | matlab/simulink-agentic-toolkit | 🟡 |
| 被控对象规格 | `specifying-plant-models` | 闭环仿真用的 plant 模型规格 | matlab/simulink-agentic-toolkit | 🟡 |
| Simulink 测试 | `testing-simulink-models` | Gherkin 式通过/失败测试 | matlab/simulink-agentic-toolkit | 🟡 |
| ASP.NET Core | `aspnet-core` | 无版本，正文已读 / Blazor/Razor Pages/MVC/Minimal API；默认 .NET 10 / — | openai/skills | ✅ |
| ChatGPT Apps SDK | `chatgpt-apps` | 无版本，正文已读 / ChatGPT Apps（MCP server + widget UI） / 须搭配 `openai-docs` | openai/skills | ✅ |
| 命令行工具生成 | `cli-creator` | 无版本，正文已读 / 从 API 文档/OpenAPI 生成可复用 CLI；Rust/TS/Python / — | openai/skills | ✅ |
| P8 编程专家 | `dev-expert__skillhub` | v2.1.0，正文已读 / 复杂全栈工程；六步闭环 / GPL-3.0；`@标识` 显式调用跳路由 | 🏪 SkillHub (skillhub.cn) | 🏪 |
| 目标定义 | `define-goal` | FILE_EXISTS，正文已读 / 把模糊意图转成可量化目标+验收标准 | openai/skills | ✅ |
| 四角色流水线 | `4-role-dev-pipeline` | 规划→生成→审核→你决策，说"开发XXX"就走这条 | — | 🏠 |
| 设计与计划 | `design-and-plan` | Part A 探清需求出 spec；Part B 有 spec 了拆成可执行任务 | — | 🏠 |
| 收尾开发分支 | `finishing-a-development-branch` | 实现完、测试过，决定怎么合并 | obra/superpowers | ✅ Δ |
| 执行计划 | `plan-execute` | 照着计划干；逐任务 subagent / 并行派发 / 当前会话三种模式 | obra/superpowers | ✅ |
| 系统性调试 | `systematic-debugging` | 遇 bug 先按流程查，别瞎猜 | obra/superpowers | ✅ Δ |
| 测试驱动 | `test-driven-development` | 先写测试再写实现 | obra/superpowers | ✅ Δ |
| 隔离工作区 | `using-git-worktrees` | 做功能要和当前工作区隔离时用 | obra/superpowers | ✅ Δ |
| 完工前验证 | `verification-before-completion` | 说"做完了"之前必须跑验证 | obra/superpowers | ✅ |
| 代码审查 | `code-review` | 审别人的、也处理别人审我的；发起复核与接收反馈两节，别假装同意 | anthropics/claude-plugins-official | 🟡 |
| 提 bug 报告 | `filing-bug-reports` | 写成别人能复现的 | — | 🏠 |
| 少犯 LLM 常见错 | `karpathy-guidelines` | 别过度复杂、改动要小 | multica-ai/andrej-karpathy-skills | 🔗 |
| 少写代码 | `ponytail` | 7 层决策梯度，能不写就不写 | DietrichGebert/ponytail | ✅ |
| 全仓审计 | `ponytail-audit` | 整个仓库扫一遍 | DietrichGebert/ponytail | ✅ |
| 收技术债 | `ponytail-debt` | 盘点欠的债 | DietrichGebert/ponytail | ✅ |
| ponytail 收益 | `ponytail-gain` | 显示 ponytail 实测省了多少代码和成本 | DietrichGebert/ponytail | ✅ |
| ponytail 速查 | `ponytail-help` | ponytail 各模式和命令一览 | DietrichGebert/ponytail | ✅ |
| 查过度工程 | `ponytail-review` | 找出不必要的抽象 | DietrichGebert/ponytail | ✅ |

## 🛠️ 干活（72）

| 中文名 | Skill ID | 干什么 | 上游 | 状态 |
|---|---|---|---|---|
| — † | `_references` | 共享规范知识库。包含数学建模竞赛的写作规范、题型防错速查、图表规范等参考内容。其 | — | 🏠 |
| — † | `a-stock-data` | A股全栈数据工具包 — 覆盖行情(mootdx+腾讯+百度K线)、研报(东财+同 | simonlin1212/a-stock-data | 🔗 |
| — † | `ai-kingdom` | Route substantive Codex work through AI  | — | 🏠 Δ |
| — † | `ai-workbench-entry` | Use when a user gives a substantive or m | — | 🏠 |
| — † | `dispatching-parallel-agents` | Use when facing 2+ independent tasks tha | obra/superpowers | ✅ |
| — † | `docx` | Use this skill whenever the user wants t | anthropics/skills | ✅ Δ |
| — † | `dsh-genui` | Render structured interactive UI inline  | Max-Null/dsh-genui | ✅ |
| — † | `find-skills` | Helps users discover and install agent s | — | 🏠 |
| — † | `ima-skills` |  | — | 🏠 ⚠坏 |
| — † | `math-auto-max` | 数学建模竞赛全流程工程化辅助（CUMCM/MCM/ICM/中文建模赛事），覆盖选 | jihe520/MathModelAgent | 🟡 |
| — † | `math-modeling-thinking` | 数学建模竞赛的通用思维方法论与解题逻辑框架。当用户提到"建模思路"、"建模逻辑" | jihe520/MathModelAgent | 🟡 |
| — † | `nocobase` | 使用 NocoBase（nocobase v2.2.4，低代码开发平台）——已克 | nocobase/nocobase | 🟡 |
| — † | `officecli` | Create, analyze, proofread, and modify O | iOfficeAI/OfficeCLI | 🔗 |
| — † | `officecli-docx` | Use this skill any time a .docx file is  | iOfficeAI/OfficeCLI | 🔗 Δ |
| — † | `officecli-pptx` | Use this skill any time a .pptx file is  | iOfficeAI/OfficeCLI | 🔗 Δ |
| — † | `officecli-xlsx` | Use this skill any time a .xlsx file is  | iOfficeAI/OfficeCLI | 🔗 Δ |
| — † | `openai-docs` | Use when the user asks how to build with | openai/skills | ✅ |
| — † | `openviking` | 使用 OpenViking（ov CLI v0.4.14，已全局安装）——AI  | 🏪 npm @openviking/cli | 🏪 |
| — † | `pdf-image-text-extractor` | 从图片或 PDF 文档中识别并提取文字内容，支持多种图片格式和 PDF 文件，自 | — | 🏠 |
| — † | `picgo-upload` | 使用 PicGo CLI（picgo 命令，v3.0.2，已全局安装）把本地图片 | Molunerfinn/PicGo | 🟡 |
| — † | `ppt-fast-delivery` | Use when editing or redesigning an exist | — | 🏠 |
| — † | `pptx` | Use this skill any time a .pptx file is  | anthropics/skills | ✅ Δ |
| — † | `pre-work-alignment` | 在任何实施工作开始之前，先与用户进行结构化对齐检查——确认对目标、方案、范围、验 | — | 🏠 Δ |
| — † | `project-conversation` | 带用户从模糊想法走到可验收的项目方案。适用于需求澄清、项目或阶段启动、多方向分对 | — | 🏠 |
| — † | `reverse-engineer-anything` | Reverse engineer native, managed, Electr | morluto/rea | 🔗 |
| — † | `ruflo` | 使用 ruflo CLI（v3.38.20，企业级 AI agent 编排平台， | ruvnet/ruflo | ✅ |
| — † | `source-command-menu` | 总菜单——我全部能力的目录和用法速查 | — | 🏠 |
| — † | `user-speaking-style` | Count user messages within the current C | — | 🏠 |
| — † | `using-skills` | Use at the start of every conversation.  | obra/superpowers | ✅ |
| — † | `wps-office-suite__skillhub` | WPS Office 全家桶 - 四引擎（WPS/MS Office/Libre | 🏪 SkillHub (skillhub.cn) | 🏪 |
| — † | `xiaoe-entitlement-query` | 快速查询小鹅通平台用户拥有的课程、直播、圈子等权益信息。帮助运营和客服准确处理授 | — | 🏠 |
| — † | `xlsx` | Use this skill any time a spreadsheet fi | anthropics/skills | ✅ |
| — † | `yao-engine` | 使用 yao（YAO 低代码引擎，Go 编写）构建/运行低代码应用。yao 源码 | yaoapp/yao | 🟡 |
| 画图 | `drawio` | 流程图、UML、架构图 | — | 🏠 Δ |
| 文档转 MD | `markitdown-skill` | docx/pdf/图片/音频/网页 → markdown，含本地 pandoc 兜底 | microsoft/markitdown | 🔗 |
| Word（.NET OpenXML） | `minimax-docx` | v1.0.0，正文已读 / OpenXML 精确控制（样式/TOC/多节页眉）；XSD 验证是硬要求 / 需 .NET + C#；setup.sh 须先跑 | MiniMaxAI/minimax-docx | 🟡 |
| 动效 PPT | `morph-ppt` | 跨页平滑动画 | — | 🏠 Δ |
| 3D PPT | `morph-ppt-3d` | 带 GLB 模型 | — | 🏠 Δ |
| 学术 Word 论文 | `officecli-academic-paper` | 期刊/会议/学位论文章节的 .docx，带正式引用 | iOfficeAI/OfficeCLI | 🔗 Δ |
| 数据看板 | `officecli-data-dashboard` | 多元素 Excel 看板 | iOfficeAI/OfficeCLI | 🔗 Δ |
| 财务模型 | `officecli-financial-model` | 三表联动 | iOfficeAI/OfficeCLI | 🔗 Δ |
| 融资 PPT | `officecli-pitch-deck` | 投资人路演 | iOfficeAI/OfficeCLI | 🔗 Δ |
| Word 表单 | `officecli-word-form` | 可填写的真表单控件 | iOfficeAI/OfficeCLI | 🔗 Δ |
| PDF | `pdf` | 合并拆分、提取、OCR | anthropics/skills | ✅ |
| PPT 工作流 | `ppt-master` | 可编辑 PPTX、品牌模板、套模板填充、美化已有 PPT | hugohe3/ppt-master | 🔗 |
| 产品需求文档 | `prd` | 新功能 PRD | snarktank/ralph | ✅ |
| DSH 协作入口 | `ai-collab-v2` | DSH 协作系统 v2.0，跨节点任务分发 | — | 🏠 |
| 跨节点交接 | `four-node-handoff` | 写/读 handoff.yaml，七字段格式，接手方给回执 | — | 🏠 |
| 浏览器自动化 | `browser-skill` | v1.0.2，正文已读 / 操控真实 Chromium（含登录 cookie）；填表/点击/抓取 / 需 bsk CLI + 扩展 | 🏪 Tencent WorkBuddy/CodeBuddy skill store | 🏪 |
| Cloudflare 部署 | `cloudflare-deploy` | 无版本，正文已读 / Workers/Pages/D1/R2/AI/KV 等全平台部署 / 需 wrangler auth | openai/skills | ✅ |
| 钉钉 CLI 套件 | `dingtalk-unified` | v1.0.0，正文已读 / 钉钉全部产品能力（14 个域） / 需 `dws` CLI；`dws auth login` 先跑 | 🏪 Tencent CodeBuddy skill store | 🏪 |
| 人物蒸馏 | `distilly` | v1.0.0，正文已读 / 从飞书/钉钉/PDF 蒸馏同事/关系/名人 skill / 触发：`/distilly` | titanwings/distilly | 🔗 |
| DSH 插件安装 | `dsh-plugin-install` | v1.0.0，正文已读 / 为 DSH 安装/更新 cordis 插件；含挂起绕行方案 / Windows 专用；`dsh-web-all` 安装后 GUI 死锁，勿重装 | — | 🏠 |
| 视觉桥接 | `modlens` | v3.25.2 pin，正文已读 / 图片路径/URL/`[Image #1]` → 结构化 JSON / 需 node 22.19+/npx；有原生视觉时不用 | liustack/modlens | 🟡 |
| 破执检索 | `ascetic-breaker` | 别闷头硬推，先查外面有没有 | — | 🏠 |
| 理清决策 | `decision-clarity` | 左右为难、问题模糊时用 | — | 🏠 |
| 深度复盘 | `deep-reflect` | 跨任务找模式、清过时经验 | — | 🏠 Δ |
| 横纵分析 | `hv-analysis` | 纵看历史横比竞品，出 PDF 报告 | — | 🏠 Δ |
| 讨论方案 | `proposal-discussion` | 列选项、比权衡、定下一步 | — | 🏠 Δ |
| 存经验 | `experience-capture` | 做完写进经验库（**写**方向） | — | 🏠 Δ |
| 查经验 | `experience-retrieve` | 开工前先查（**读**方向） | — | 🏠 Δ |
| 整理文档 | `neat-freak` | 阶段收尾，同步文档和记忆 | — | 🏠 Δ |
| 成本质量选路 | `adaptive-dispatch` | 五档方案按成本质量权衡 | — | 🏠 Δ |
| 跨会话协作 | `agent-bus` | 和其他 Claude/Codex 会话互通 | MustaphaSteph/agent-bus | 🔗 Δ |
| 匹配能力节点 | `capability-dispatch` | 按关键词拉能力，不管成本 | — | 🏠 Δ |
| 实测遵守率 | `skill-comply` | 自动生成场景跑 agent，测 skill 实际被遵守的比率 | — | 🏠 Δ |
| 查为何不触发 | `skill-issue` | 给 SKILL.md 打 A-F 分、模拟触发、标冲突 | mishanefedov/skill-issue | 🔗 Δ |
| 优化触发 | `skill-optimizer` | 用真实会话数据诊断优化 SKILL.md | — | 🏠 Δ |
| 选 skill | `skill-router` | 不确定用哪个 skill 时提问推荐 | — | 🏠 Δ |
| 装前安全审计 | `skill-security-audit` | 装第三方 skill/MCP 前追踪代码、权限、凭证、数据流 | — | 🏠 Δ |
| 开局找 skill | `using-superpowers` | 开始对话时怎么找、怎么调用 skill | obra/superpowers | ✅ |
| 写/改 skill | `writing-skills` | 新建或修改 skill，上线前验证 | obra/superpowers | ✅ Δ |

## 🌱 生活（25）

| 中文名 | Skill ID | 干什么 | 上游 | 状态 |
|---|---|---|---|---|
| AI 日报 | `aihot` | 今天 AI 圈有什么，中文资讯 | — | 🏠 Δ |
| 拆书成技能 | `cangjie-skill` | 书/视频/课 → 可执行 skill | — | 🏠 Δ |
| 网页提取 | `defuddle` | 抓正文去广告，比 WebFetch 省 token | kepano/obsidian-skills | ✅ |
| GitHub 连不上 | `github-ip-finder` | 查最新 IP、改 hosts | 521xueweihan/GitHub520 | ✅ |
| 审讯式学习 | `interrogative-learning` | 让 AI 拷问我，暴露知识缺口 | — | 🏠 |
| Obsidian 画布 | `json-canvas` | .canvas 思维导图 | kepano/obsidian-skills | ✅ Δ |
| 写公众号 | `khazix-writer` | 长文，卡兹克风格 | — | 🏠 Δ |
| Obsidian 批量渲染 | `knap` | 模板 + JSON/CSV 批量生成 Markdown | — | 🏠 |
| — † | `linear` | Manage issues, projects & team workflows | openai/skills | ✅ |
| — † | `notion-knowledge-capture` | Capture conversations and decisions into | openai/skills | ✅ |
| — † | `notion-meeting-intelligence` | Prepare meeting materials with Notion co | openai/skills | ✅ |
| — † | `notion-research-documentation` | Research across Notion and synthesize in | openai/skills | ✅ |
| — † | `notion-spec-to-implementation` | Turn Notion specs into implementation pl | openai/skills | ✅ |
| — † | `obsidian` | Work with Obsidian vaults (plain Markdow | obsidianmd/obsidian-skills | 🟡 |
| Obsidian Bases | `obsidian-bases` | .base 文件：视图、筛选、公式 | kepano/obsidian-skills | ✅ Δ |
| Obsidian 笔记 | `obsidian-cli` | 读写仓库、管理笔记 | kepano/obsidian-skills | ✅ Δ |
| Obsidian 无头同步 | `obsidian-headless` | 命令行跑 Sync/Publish，不用桌面端 | obsidianmd/obsidian-skills | 🟡 |
| Obsidian 语法 | `obsidian-markdown` | wikilink、嵌入、callout、属性 | kepano/obsidian-skills | ✅ Δ |
| — † | `screenshot` | Use when the user explicitly asks for a  | openai/skills | ✅ |
| — † | `special-language-weak` | 为教师生成针对语言能力较弱学生（含跨语言儿童）的多维支持方案：课堂支持 + 作业 | — | 🏠 |
| — † | `speech` | Use when the user asks for text-to-speec | openai/skills | ✅ |
| 怎么学 | `trae-learning-prompts` | 学新东西的提问模板 | — | 🏠 |
| — † | `transcribe` | Transcribe audio files to text with opti | openai/skills | ✅ |
| 微信读书 | `weread-skills` | 搜书、书架、笔记划线 | Tencent/WeChatReading | ✅ Δ |
| 投资观点 | `zhengxi-views` | 郑希方法论 + 基金数据 | — | 🏠 |

---

## 置信度说明

- ✅ 已核实（安装锁/仓库克隆/用户映射）：3 个
- ✅ 仓库同名列：76 个
- 🔗 正文自称：17 个
- 🟡 推定（作者/系列/商铺）：39 个
- 🏪 商铺（无 GitHub）：5 个
- 🏠 无上游记录（本机自建或本地改写）：49 个

## 未解决

