# 同行评审汇总（2026-11-30）

## 一、派工与可用性

| 评审方 | 方式 | 结果 |
|---|---|---|
| Claude Code 2.1.332 | `subagent_claude_code` | **失败**：`invalid-result`，exit 0，无输出 |
| Codex CLI 0.172.0 | `codex exec` | **失败**：`codex login status` 退出 1，无输出（CLI 未登录；CC Switch 的登录不共享给 CLI） |
| Grok CLI | `grok` | 只有 TUI，无 `-p/--print` 非交互模式，未使用 |
| DeepSeek（DSH subagent） | `subagent` | **完成**：21 条问题分级 + 10 条回归用例 + MCP 方案 |

结论：本机当前**只有 DSH 的 subagent 能在无头环境跑通**。Claude/Codex 的评审需要先修登录或在各自 GUI 里手动跑提示词。

## 二、DSH 审计的核心结论

### 四条会直接导致错误建议的 P0

1. **`overlap` 完全不看已装来源**（`capability_broker.py:151`）
   - 只查 67 个候选；`skills.json` 里的 `source.repo` 不参与。
   - 实测：`overlap openai/skills`、`nature-skills`、`matlab/simulink-agentic-toolkit`、`superpowers`、`OfficeCLI` 全返回 **NEW**，而本机实际已装 28/20/17/10/9 个。
   - 这是最危险的：正好在“防重复安装”上给反建议。

2. **文本重叠阈值 0.35 在 Jaccard 下不可达**（`:165-180`）
   - 分母是并集，含整段描述；42 字任务对全库最大相似度仅 **0.053**。
   - 结果是文本模式只识别“近逐字复制”，与设计稿“误报优先”相反。

3. **`plan` 先填满再截断，丢掉明确请求的域**（`:211-225`）
   - `plan 写论文并做 PPT` 返回 6 步全是 R2，**没有一个 PPT 步**。
   - `plan 生成一份数据分析报告` 把 `xlsx` 挤到第 6。

4. **6 个环没有预置链，plan 退化成通用 3 步**（`:184-199`）
   - R7（钉钉/平台）、R11、R14、R16、R17、R18 无链。
   - `plan 用钉钉发消息给张三` 不会出现 `dingtalk-unified`。

### 其他高频失败（P1 摘要）

- **空查询**：`search ""` 给每条 +7，谎称“名字包含”。
- **短查询**：`search 修 bug` 把 `systematic-debugging` 排到第 **34**，前 10 全是环基础分。
- **跨标点二元组**：`search 包覆` 命中 `a-stock-data` 9.05（“工具包 — 覆盖”拼出伪词）。
- **虚词放大**：`search 合同` 命中 `obsidian-headless`；`search 的` 命中 `paper-figure-mining` 10.0。
- **中文查不到英文技能**：62 个无 `name_zh`；`表格` 头名 `dingtalk-unified`，`xlsx` 不在前 5。
- **英文子串误命中**：`chrome` 命中 `hr`（R18）、`bilibili` 命中 `bi`（R8）、`across` 命中 `ros`（R14）。
- **抽样伪装结论**：候选 11,211 个 skill 只存 375 个样例（3.3%），18 个候选 0 样例；0 样例判 NEW、单样例命中判 OVERLAP。
- **坏件语义不一致**：`search ima-skills` 返回空，`overlap ima-skills` 却判 DUPLICATE。
- **只读不严格**：MCP 以模块导入会写 `__pycache__`，需 `-B`。

### 10 条回归用例（摘要）

| # | 输入 | 期望 | 现状 |
|---|---|---|---|
| T1 | `search 修 bug` | 前 3 含 systematic-debugging | 第 34 |
| T2 | `search excel 表格` | 前 3 含 xlsx | 头名 dingtalk-unified |
| T3 | `search 包覆` | 不命中 a-stock-data | 9.05 第 1 |
| T4 | `search ""` | 空/报错 | 5 条 7.0 |
| T5 | `overlap openai/skills` | DUPLICATE | NEW |
| T6 | `overlap "帮我写一篇 Nature 风格论文…"` | OVERLAP | NEW |
| T7 | `overlap a/b`（1 样例已装） | DUPLICATE | OVERLAP |
| T8 | `overlap ima-skills` | BROKEN/UNKNOWN | DUPLICATE |
| T9 | `plan 写论文并做 PPT` | 含 PPT 步 | 全 R2 |
| T10 | `plan 用钉钉发消息` | 含 dingtalk-unified | 通用 3 步 |

## 三、审计对四层结论的影响

| 层 | 原判断 | 审计意见 | 修正 |
|---|---|---|---|
| L1 描述消歧 | 改 30–50 个 | 相似度信号本身不可靠，不能拿它当改前/改后判据 | 先修 overlap 度量，再做描述 |
| L2 自建 broker | 自建 | 同意；反对网关/向量/服务化 | 保留，但 MCP 前必须修 P0 |
| L3 控制平面 | 不接 | 未反对 | 维持 |
| L4 工作流引擎 | 不引 | 同意；反对把 plan 做成执行器 | 维持，plan 只做建议 |

## 四、修法优先级（未执行）

1. **P0-1**：加载时建 `installed_by_repo`（小写、去 `.git`/尾斜杠），`overlap` 先查来源，再查候选。
2. **P0-2**：文本相似度改成重叠系数 `|A∩B|/min(|A|,|B|)`，加停用词；阈值分档 0.6 / 0.4。
3. **P0-3/P0-4**：plan 按命中环轮转配额，输出 `truncated`；补齐 6 条链，或返回 `no_chain` + 该环候选。
4. **P0-5**：overlap 输出加 `sample_ratio` / `provenance_hits`；0 样例 → `UNKNOWN`；单样例命中 → `DUPLICATE`。
5. **P1**：空查询守卫、`\b` 英文边界、CJK 断点二元组、字符分上限、中文别名表、schema 校验、limit clamp。

## 五、MCP 包装建议（审计给的最小方案）

- **不引入官方 `mcp` SDK**（本机两个解释器都没装，且拉 pydantic/anyio 依赖）；手写 stdio JSON-RPC 约 200 行。
- 新增 `broker/server.py` + `broker/__init__.py`；`-B` + `PYTHONDONTWRITEBYTECODE=1` 保证不写 `__pycache__`。
- 只实现 `initialize / tools/list / tools/call / ping`；stdout 只走协议，日志走 stderr；2 s 超时、64 KB 响应上限。
- 四节点接入仍未验证，尤其 DSH 的 `cordis.patch.yml` 与 Grok 的 stdio MCP 支持。

## 六、未验证

- Claude/Codex 的评审缺失；它们是否同意上述判断未知。
- 无标注评测集：所有反例是存在性证明，不是准确率。
- MCP 握手未实跑；四节点配置键名未核实。
- 候选 ★/许可证为 2026-11-29 快照。
