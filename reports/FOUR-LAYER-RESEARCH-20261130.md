# 四层方案研究（一个 AI 做完）

> 2026-11-30 · 由 DSH 单节点完成，未分派、未安装、未改任何节点配置。
> 方法：读 4 个项目的 README/架构、2 篇直接相关的论文、2 篇工具选择研究；对照本机 189 已装 + 67 候选 + 20 圈。

## 结论先行

| 层 | 结论 | 理由 |
|---|---|---|
| L1 能力描述 | **做，但只做局部** | 187 个已远超“~60 个选择崩溃”的相变点；先给最易混的 30–50 个写消歧描述，比全量重写划算 |
| L2 注册表/网关 | **不自建网关，做薄 broker** | ContextForge/treg 解决的是“外部工具目录”，我们是“本地 skill 目录”；自建一个只读 MCP broker 成本最低 |
| L3 控制平面 | **暂不接** | claude-code-router 管的是模型/供应商路由，与 CC Switch 职责重叠；不解决“能力重叠” |
| L4 工作流引擎 | **不引入** | crewAI/kestra/CompanyOS 是团队/生产级；个人工作台的流程用现有 workflow/subagent/cron 足够 |

**最终选择：路线 A（本地 capability-broker），已做出只读原型。**

## L1 能力描述层

**证据**

- [Description Engineering Mitigates Tool-Selection Collapse](https://zenodo.org/records/21274028)：工具库超过约 60 个会出现路由准确率相变，专家写的消歧描述能缓解。
- [One Skill Too Many](https://browse-export.arxiv.org/abs/2610.11647)：822,109 对相似 skill；冲突时已装 skill 会丢核心功能，而任务完成率看不出来。
- [Skill Routing at Scale](https://export.arxiv.org/api/query?search_query=&id_list=2603.22455)：8 万候选、重度重叠，平铺不可行。

**对本机**

- 189 个已装，早已越过 60；但真正互相混的是同圈近义项（如 R2 的 `academic-*`、R1 的 `ponytail-*`/`code-review*`）。
- 不建议全量重写 189 个描述；选“同圈 top 3 近义”先改 30–50 个，用 `check_overlap` 的前后相似度做判据。

**决定**：做局部消歧，纳入 broker 的 `check_overlap` 输出（改前/改后相似度）。

## L2 注册表 / 网关

**读过的东西**

- [IBM ContextForge](https://github.com/IBM/mcp-context-forge)（4.9k★，Apache-2.0）：Python 包/Docker，registry + proxy，联邦 MCP/A2A/REST，40+ 插件，OpenTelemetry。能力很全，但定位是“把外部工具/agent 统一成一个端点”，部署是服务级。
- [MCP Registry](https://github.com/modelcontextprotocol/registry)（7.5k★）：社区驱动的 MCP 服务器注册服务，偏公共目录，不是本地单机目录。
- [treg](https://github.com/superdesigndev/treg)（9.9k★）：“工具的 OpenRouter”，自带供应商账号、按次计费、需联网；解决“没有 API 的工具”，不解决“本地 189 个 skill 怎么选”。

**对本机**

- 我们的目录是**本地文件 + 中文描述 + 圈归属**，这三样 ContextForge/treg 都不认识；接进去要先把 registry 转成 MCP 工具/服务，反而多一层。
- 需要的只有四件事：按任务查、查重叠、出流程、报状态。ContextForge 的 90% 能力用不上。

**决定**：不部署网关；做单文件只读 broker（见设计稿）。如果以后要接外部工具，再把 broker 挂到 ContextForge 后面。

## L3 控制平面

**读过的**

- [claude-code-router](https://github.com/musistudio/claude-code-router)（38.4k★）：一个本地端点，统一 Claude Code/Codex/Grok/Kimi/OpenCode 等的模型、供应商、路由、故障转移、观测。

**判断**

- 它解决“模型/账号/端点”的统一，不解决“187 个能力怎么选”。
- 本机已有 CC Switch 做供应商与技能分发，两者职责高度重叠；再叠一层会增加故障面（本地代理、日志、密钥路径）。
- 隐私上，本地代理会经手请求内容，需要单独评估日志与密钥处理。

**决定**：暂不接。等 broker 稳定、且出现“模型切换/故障转移”真实痛点再评估。

## L4 工作流引擎

**读过的**

- [crewAI](https://github.com/crewAIInc/crewAI)（61k★）：角色协作式多 agent。
- [kestra](https://github.com/kestra-io/kestra)（30k★）：事件/定时工作流控制平面。
- [CompanyOS](https://github.com/kortix-ai/CompanyOS)（20.8k★）：公司级 agent OS。

**判断**

- 三者都是团队/生产定位；个人工作台的“流程”目前由 workflow、subagent、cron、任务板覆盖。
- 引入它们要多维护一个服务、一套 DSL，收益主要是“可视化和重试”，我们还没有那么长的流程。
- 真正缺的不是引擎，是“任务 → 用哪几个 skill → 步骤 → 交接”的建议，这正是 broker 的 `plan_task`。

**决定**：不引入；只借“状态机 + 重试 + 交接字段”的概念。

## 与路线 A 的关系

| 层 | 采纳方式 |
|---|---|
| L1 | 作为 broker 的输出质量手段（消歧前后相似度） |
| L2 | 不采用现成网关；自建只读 broker，保留未来挂到 ContextForge 的接口 |
| L3 | 跳过 |
| L4 | 跳过；`plan_task` 提供最小流程建议 |

## 未验证 / 风险

- Grok 是否支持本地 MCP stdio 未核实（需查它的 MCP 配置能力）。
- broker 的排序权重只在 3 个例子上试过，未做大规模评测。
- “60 个相变”来自论文实验条件，不能直接外推到我们的中文短描述。
- 候选仓库的 ★ 与许可证是 2026-11-29 快照。
