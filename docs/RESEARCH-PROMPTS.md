# 四层方案研究提示词（可直接粘贴给任意 AI）

> 用途：把 L1–L4 四个方向分别丢给 Claude / Codex / Grok 做中等深度研究，回收可比较的结论。
> 使用方式：一次粘一条；每条都是自包含的，不依赖前面的对话。
> 约束写死在提示词里：**只研究、不改文件、不安装、不配置**；结论必须带来源链接，不确定标 `UNVERIFIED`。

---

## P1 · L1 能力描述层（消歧，不是加 skill）

```text
你是 AI 能力路由方向的研究员。只做研究，不改任何文件、不安装、不配置。

【已实测背景】
- 本机 4 个 AI 节点共用一批 skill：.agents 187 个、.claude 198 个目录、.codex 186、.dsh 187、.grok 0。
- 已装 skill 187 个可解析；候选 67 个（≥1000★）。研究显示工具库超过约 60 个会出现“选择崩溃”。
- 目标不是再装 skill，而是让 187 个能力在路由时能被区分开。

【要研究】
1. 读 https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering 与 https://github.com/coleam00/context-engineering-intro
2. 读 https://zenodo.org/records/21274028（Description Engineering Mitigates Tool-Selection Collapse）与 https://browse-export.arxiv.org/abs/2610.11647（One Skill Too Many）
3. 回答：在 187 个 skill 的规模下，“描述消歧”具体要改什么？给出可执行的规则（命名、触发词、反例、边界、互斥声明）。

【产出格式】
1) 结论（≤5 条）
2) 消歧规则清单（每条含：改什么字段、示例 before/after、为什么能降低混淆）
3) 与本机现状的冲突（重名、近义、同圈过多）
4) 最小验证：只改 5 个 skill 的描述，怎么测“路由是否更准”
5) 风险与不适用场景
6) 建议：做 / 不做 / 先试点

【约束】
- 只读资料与网页；不要改文件、不要装工具。
- 每个结论给来源链接；没有来源写 UNVERIFIED。
- 不要泛泛谈“上下文很重要”，要给具体字段和例子。
```

---

## P2 · L2 注册表 / 网关（自建 broker vs 采用现成）

```text
你是 AI 能力目录与网关方向的研究员。只做研究，不改任何文件、不安装、不配置。

【已实测背景】
- 4 个 AI 节点（Claude/Codex/DSH/Grok），本机 skill 187 个，共享库 .agents，安装源 .cc-switch。
- Grok 当前只加载 ~\.codex\skills\.system，看不到共享库。
- 计划做一个本地 MCP 服务（capability-broker），暴露 search_capability / check_overlap / plan_task / registry_status，让四个客户端都通过 MCP 查询，而不是各自装 skill。

【要研究】
1. https://github.com/IBM/mcp-context-forge ：registry + proxy + 治理，能不能直接当 broker？部署成本？
2. https://github.com/modelcontextprotocol/registry ：官方注册表，适合本地单机吗？
3. https://github.com/superdesigndev/treg ：“工具的 OpenRouter”，哪些能力可借？是否必须联网/付费？
4. 对比三条路：自建轻量 MCP broker / 用 ContextForge / 用 treg。

【产出格式】
1) 结论（≤5 条）
2) 对比表：部署复杂度、依赖、离线可用、治理能力、与 4 节点的兼容、维护成本
3) 本机冲突：与现有 MCP（rea、connectors）、CC Switch、.agents 的关系
4) 最小验证：一天内能跑通的最小 broker（工具清单 + 数据源 + 启动方式 + 验证命令）
5) 风险：权限、隐私、MCP 协议版本、Windows 兼容
6) 建议：A 自建 / B ContextForge / C treg，给理由与回退

【约束】
- 只读资料；不要执行安装、不要写配置。
- 给出版本号与协议要求；不确定标 UNVERIFIED。
```

---

## P3 · L3 控制平面（四个 AI 的统一入口值不值得）

```text
你是多 AI 客户端控制平面方向的研究员。只做研究，不改任何文件、不安装、不配置。

【已实测背景】
- 本机同时用 Claude Code、Codex、DSH（DeepSeek Harness）、Grok，另有 CC Switch 做供应商/技能分发。
- 四个节点的 skill 目录、规则入口、模型供应商都不同；目前没有统一观测。
- 候选：claude-code-router（38.4k★），自称一个本地端点管 Claude Code/Codex/Grok/Kimi/OpenCode 等。

【要研究】
1. 读 https://github.com/musistudio/claude-code-router 的 README 与架构文档。
2. 它管的是“模型路由”还是“能力路由”？和 CC Switch 的职责重叠在哪？
3. 四个节点接入后，哪些问题会消失（观测/故障转移/模型切换），哪些不会（skill 重叠/找 skill）？
4. 安全边界：本地代理是否会截获对话内容？日志与密钥怎么处理？

【产出格式】
1) 结论（≤5 条）
2) 职责矩阵：CC Switch vs claude-code-router vs 我们的 capability-broker，各管什么
3) 接入成本：每个节点要改什么、可回滚吗
4) 最小验证：只接 1 个节点（建议 DSH 或 Codex）跑一周，看什么指标
5) 风险：隐私、稳定性、版本兼容、与现有 MCP 冲突
6) 建议：现在接 / 等 broker 稳定后 / 不接

【约束】
- 只读；不要装、不要改任何节点配置。
- 区分“文档声称”和“可验证事实”。
```

---

## P4 · L4 工作流引擎（我们到底需不需要）

```text
你是多 agent 工作流引擎方向的研究员。只做研究，不改任何文件、不安装、不配置。

【已实测背景】
- 本机是个人工作台，不是团队生产环境；4 个 AI 节点，任务是研究/写作/建模/文档/少量代码。
- 已有：Cordis 插件、MCP（rea/connectors）、subagent、workflow 工具、任务板、定时任务。
- 候选：crewAI（61k★）、kestra（30k★）、CompanyOS（20.8k★）。

【要研究】
1. 三者分别解决“编排”的哪一层：角色协作 / 事件与定时 / 公司级 OS？
2. 对个人工作台，引入它们的真实收益是什么？会不会只是多一个要维护的服务？
3. 和现有能力（subagent、workflow、cron、任务板）重复的部分有多大？
4. 如果不用框架，用“文件交接 + 定时任务 + 一个 broker”能不能覆盖 80%？

【产出格式】
1) 结论（≤5 条）
2) 需求-能力对照表：我们的 6 类任务 × 三个引擎，标“必须/可选/不需要”
3) 引入成本：部署、学习、维护、故障面
4) 最小验证：一个真实任务（例如“每周文献简报”）用引擎 vs 不用引擎各跑一次
5) 风险：过度工程、锁定、数据出本机
6) 建议：不用 / 只借概念 / 选一个试点

【约束】
- 只读；不要部署。
- 明确写出“不需要”的理由，不要为了显得全面而推荐。
```

---

## P5 · 路线 A 实施研究（capability-broker 设计）

```text
你是 MCP 服务设计工程师。只做设计研究，不写文件、不安装、不启动服务。

【已实测背景】
- 数据已存在：E:\deepseek-harness\skill-library\registry\skills.json（189 条，含 roots 哈希/漂移/上游/许可证）、candidates.json（67 条 ≥1000★）、new-sources.json、index\CAPABILITY-RINGS.md（20 圈）。
- 目标：做一个本地 MCP 服务 capability-broker，让 Claude/Codex/DSH/Grok 通过 MCP 查询，而不是各自装 skill。
- 已知本机 MCP 配置示例：rea、connectors；Node 24、Python 3.11 可用。

【要设计】
1. 四个工具的最小契约：
   - search_capability(query, ring?, limit?) → 排序结果 + 为什么 + 重叠警告
   - check_overlap(candidate_repo_or_skill) → DUPLICATE / OVERLAP / NEW + 证据
   - plan_task(goal) → 圈 → skill 链 → 3–6 步 → 交接字段
   - registry_status() → 数量/漂移/坏件/候选
2. 排序算法：名字、描述 token、圈归属、★、漂移、是否已装；给出权重与可解释输出。
3. 重叠判定：同名 id、描述 Jaccard、同圈功能、同上游；阈值怎么定、误报怎么降。
4. 部署形态：stdio 还是 HTTP？单文件 Node/Python？只读 JSON 还是加缓存？
5. 四节点接入：每个客户端配置片段（不执行）、验证命令、回滚方式。
6. 权限与隐私：只读、无网络、不写用户目录；日志脱敏。

【产出格式】
1) 架构图（文本）
2) 工具 schema（JSON Schema）
3) 排序与重叠算法伪代码
4) 目录结构与启动命令
5) 四节点配置片段 + 验证步骤
6) 风险与不做的部分

【约束】
- 只设计，不落地；所有路径用绝对路径。
- 不引入向量库/外部服务；优先单文件、零依赖。
```

---

## P6 · 研究结果回收模板（让四份研究可比较）

```text
请把上面的研究压缩成下面 8 行，不要写长文：

结论：<一句话>
证据：<2–3 个链接>
适配本机：<高/中/低，为什么>
成本：<人天 + 依赖>
最小验证：<一天内能做的动作 + 判据>
风险：<最坏情况>
建议：<做 / 试点 / 不做>
UNVERIFIED：<列出没核实的点>
```
