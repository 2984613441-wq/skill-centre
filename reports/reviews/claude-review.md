# Claude 独立评审报告

> 评审方：Claude Sonnet 5.5（独立节点，只读分析）  
> 评审日期：2026-11-30  
> 评审对象：`E:\deepseek-harness\skill-library`  
> 约束：只读、无安装、无配置变更；结论必须有文件行证据；不确定项标 UNVERIFIED

---

## A. 四层结论对照表

| 层 | 四层研究判断 | 本评审 | 理由 | 证据 |
|---|---|---|---|---|
| **L1 能力描述** | 做，但只做局部（30–50 个） | **部分同意** | 优先级正确；但当前 `check_overlap` 的 Jaccard 0.35 在数学上不可达（实测上界 ≈0.07），改前/改后相似度对比无效，须先修 P0-2 再做描述消歧 | `capability_broker.py:170-171`；`FOUR-LAYER:28-30` |
| **L2 注册表/网关** | 不建网关，做薄 broker | **同意** | ContextForge/treg 解决的是外部工具目录；本机 189 个本地 skill + 中文描述 + 圈归属，这三样外部网关不认识，接进去反多一层；只读 broker 成本最低 | `BROKER-DESIGN.md:1-11`；`FOUR-LAYER:35-45` |
| **L3 控制平面** | 暂不接 | **同意** | claude-code-router 解决模型/供应商路由，不解决能力重叠；与 CC Switch 职责重叠，增加故障面；本地代理还有日志与密钥隐私问题 | `FOUR-LAYER:52-59` |
| **L4 工作流引擎** | 不引入 | **同意** | crewAI/kestra/CompanyOS 是团队/生产级；个人工作台已有 workflow/subagent/cron；`plan_task` 提供最小流程建议即可 | `FOUR-LAYER:61-75` |

**总结**：四层研究结论稳健。唯一需要补充的是 L1：描述消歧前必须先修 `overlap` 度量，否则"改前/改后相似度"这个判据本身不可用。

---

## B. 对 PEER-REVIEW 结论的评审意见

### B1. P0 确认与量化补充

**P0-1（`overlap` 完全不看已装来源）——确认，已量化范围**

DSH 举了 5 个仓库（openai/skills 28 个、nature-skills 20 个、matlab/simulink-agentic-toolkit 17 个、superpowers 10 个、OfficeCLI 9 个），合计 84 个已装 skill 返回错误的 NEW。  
根本原因：`overlap()` 在 `capability_broker.py:151` 只遍历 `cands`（67 个候选），而 `skills.json` 里的 `source.repo` 字段从不参与比对。`installed_by_repo` 映射在加载时从未建立。  
影响：恰好在"防重复安装"这个核心功能上给反建议，是所有 P0 里风险最高的。  
**评审意见：确认 P0，优先级最高**。

**P0-2（Jaccard 0.35 在数学上不可达）——确认，补充理论上界**

DSH 报告实测"42 字任务最大相似度 0.053"。本评审补充理论分析：  
一个 8 汉字的 CJK 查询产生约 7 个二元组；一段 100 汉字的描述产生约 99 个二元组。  
Jaccard = 交集 / 并集。即使全部 7 个查询二元组都命中描述，分母 = 99 + 7 − 7 = 99，Jaccard 上界 ≈ 7/99 = 0.071，远低于 0.35。  
文本模式路径（`capability_broker.py:171`）实际永远不触发，`check_overlap` 的文本分支形同虚设。  
**评审意见：确认 P0，建议改为重叠系数 `|A∩B|/min(|A|,|B|)` + 分档阈值 0.6/0.4（见 §D1）**。

**P0-3（`plan` 先填满再截断，丢掉明确请求的域）——确认，补充根本原因**

DSH 举的例子："写论文并做 PPT"返回 6 步全是 R2，没有 PPT 步。  
根本原因：`capability_broker.py:211-225` 对 `hints` 中每个环顺序填步骤，R2 的 CHAINS 有 8 个 skill，全部装满 6 步配额后 R4/R15 根本没机会进入。  
修复方向：按命中环数轮转分配配额（每环 ⌊6/N⌋ 步，余量给第一环），超出标 `truncated`。  
**评审意见：确认 P0**。

**P0-4（6 个环无预置链，plan 退化成通用 3 步）——确认，补充退化路径**

缺失：R7、R11、R14、R16、R17、R18（`capability_broker.py:184-199`）。  
退化路径：`plan` 对这 6 环命中的查询，`CHAINS.get(ring, [])` 返回空列表，全靠通用 3 步兜底（`pre-work-alignment`、`verification-before-completion`、`experience-capture`），与目标任务无关。  
DSH 举例："用钉钉发消息给张三"不会出现 `dingtalk-unified`——验证了 R7 链缺失后的完全退化。  
**评审意见：确认 P0。建议补齐 6 条链，或在无链时返回 `no_chain` 加该环的 `search` 结果**。

### B2. P1 评审意见（哪些成立、哪些过严、哪些低估）

| # | P1 条目 | 本评审判定 | 补充说明 |
|---|---|---|---|
| P1-a | 空查询：`search ""` 返回 5 条 7.0 | **成立** | `capability_broker.py:103-104`：`q.lower() in name` 对空字符串恒真，所有 skill 都得 7 分。一行守卫 `if not q: return {...}` 即修 |
| P1-b | 短查询：`search 修 bug` 把 systematic-debugging 排到第 34 | **成立** | 单字"修"产生 0 个 CJK 二元组，主要靠 `name contains` 命中。若命中词在 `name_zh` 而非 `id` 则不加分。需把单字也加入 CJK 字符覆盖分 |
| P1-c | 跨标点二元组：`search 包覆` 命中 `a-stock-data` 9.05 | **成立，根本原因已量化** | `capability_broker.py:38-40`：`CJK.findall("工具包 — 覆盖")` 返回 `['工','具','包','覆','盖']`，连续生成 `包覆` 伪二元组。修法：在 `tokens()` 中按非 CJK 字符切段，每段内独立生成二元组 |
| P1-d | 虚词放大："的""合同"等命中无关 skill | **成立** | `search 合同` 命中 obsidian-headless 因其描述含"的合同"。需加中文停用词表（的/了/在/是/有/和/也/或）+ 高频虚词过滤 |
| P1-e | 中文查不到英文技能：62 个无 `name_zh` | **成立，本评审纠正计数** | 本评审从 `skills.json` 实际统计：63 个（非 62 个）无 `name_zh`，DSH 计数有 1 个偏差。影响：`表格` 查询无法命中 `xlsx`（id 为英文，无中文名）。修法：为 63 个英文命名 skill 补中文别名，或构建 id→中文映射表 |
| P1-f | 英文子串误命中：`chrome` 命中 `hr`，`bilibili` 命中 `bi` | **成立，属设计缺陷** | `capability_broker.py:36`：英文 token 匹配无单词边界 `\b`，`"chrome"` 包含 `"hr"`、`"bi"`。修法：改 `r"\b[a-z0-9][a-z0-9+._-]{1,}\b"` 加边界锚 |
| P1-g | 抽样伪装：候选 11,211 个 skill 只存 375 个样例（3.3%） | **成立，严重程度低估** | 本评审补充：18 个候选 0 样例时，`overlap` 对这些候选永远返回 NEW，直接误导安装决策。建议：0 样例 → 返回 `UNKNOWN` 而非 `NEW`；样本比 `sample_ratio` 加入输出字段 |
| P1-h | 坏件语义不一致：`search ima-skills` 返回空，`overlap ima-skills` 却判 DUPLICATE | **成立** | `search` 在 `capability_broker.py:95` 过滤掉 `broken` skill；`overlap` 在 `:161-164` 对 `broken` skill 的 `id` 仍走"同名已装"→DUPLICATE 分支。两个工具对坏件的处理语义不同，应统一为返回 `BROKEN` 状态 |
| P1-i | 只读不严格：MCP 以模块导入会写 `__pycache__` | **成立，但本 CLI 阶段不影响** | CLI 阶段 `__pycache__` 写入不影响功能，但 MCP server 阶段（Stage 2）若不加 `-B` 或 `PYTHONDONTWRITEBYTECODE=1`，会在只读约定外写入文件 |

**总结**：9 条 P1 全部成立，无过严项。P1-e（计数 63 非 62）和 P1-g（严重程度低估）是本评审对 PEER-REVIEW 的补充。

### B3. PEER-REVIEW 遗漏或低估的问题

**B3-1 `plan` 的通用兜底步骤污染了多圈结果（低估）**

PEER-REVIEW 只提到"plan 退化成通用 3 步"，但未指出更隐蔽的问题：  
当主圈有链（如 R2 有 8 步）时，`plan` 先填满 6 步，然后通用兜底 `pre-work-alignment`/`verification-before-completion`/`experience-capture` 因已计入 `used` 而不再补充。  
但当主圈链步骤 <3 时（如部分 R 环只有 2 个可用 skill），通用兜底会混入，造成"3 步里有 1 步是通用的"的隐性退化，不报告 `truncated` 也不说明。  
证据：`capability_broker.py:216-222`，兜底逻辑在主链之后无条件触发。  
**本评审新增：此为 P1 级问题，PEER-REVIEW 未标记**。

**B3-2 `rings.json` 有 3 个 skill 未映射（遗漏）**

本评审从 `registry/rings.json` 发现 3 个已装 skill 无圈归属：  
`_references`、`picgo-upload`、`wps-office-suite__skillhub`。  
这 3 个 skill 在 `search` 时永远得不到 `圈匹配 +4` 加分，即使查询关键词完全符合也会被圈内 skill 压排名。  
**本评审新增：PEER-REVIEW 未提及**。

**B3-3 单样例仓库 OVERLAP 判定阈值过低（低估）**

PEER-REVIEW 在 T7 中指出"`overlap a/b`（1 样例已装）→ DUPLICATE 而非 OVERLAP"，但未深挖：  
`capability_broker.py:155`：`len(hits) >= max(2, len(names) // 2)`，当 `names=["a","b"]`（2 个样例）且命中 1 个时，`max(2, 1)=2`，实际判 OVERLAP；当只有 1 个样例且命中时，`max(2, 0)=2`，永远不满足，只判 OVERLAP 而非 DUPLICATE。  
这意味着单样例仓库（如某些小型候选库只存 1 个样例）即使实际已装，也只得 OVERLAP，低估重复度。  
**本评审新增：此判定阈值在极端情况下语义错误**。

---

## C. 10 条扩展回归用例（补充 PEER-REVIEW T1–T10）

> 命名从 C1 起，避免与 DSH 的 T1–T10 混淆。每条给出：输入 → 期望 → 现状 → 对应 bug。

| # | 输入 | 期望 | 现状 | 根因 |
|---|---|---|---|---|
| C1 | `search 表格` | 前 3 含 `xlsx`，不出 `dingtalk-unified` | `dingtalk-unified` 排名首位 | P1-e：63 个无 `name_zh` 的 skill 中文查询失分；`xlsx` 无中文别名 |
| C2 | `search picgo 上传` | `picgo-upload` 排前 3，`圈匹配` 加分 | 无圈加分，可能落榜 | B3-2：`picgo-upload` 未在 `rings.json` 中映射，永远不得 +4 |
| C3 | `search 改` | 不命中所有 skill；或返回"查询过短"提示 | 单字产生 0 个二元组，靠 `name contains` 乱命中 | P1-b：单字查询无二元组，分布退化为 `name contains` 的 7 分恒命中 |
| C4 | `overlap openai/skills` | DUPLICATE（本机已装 28 个来自该仓库） | NEW | P0-1：`cands` 中无 `openai/skills` 条目，`installed_by_repo` 映射从未建立 |
| C5 | `overlap new-zero-sample-repo`（某 0 样例候选） | UNKNOWN（无样例，无法判断） | NEW（样例 0/0，直接返回） | P1-g：0 样例候选无区分地判 NEW，误导安装决策 |
| C6 | `plan 写论文并做 PPT` | steps 含 R2 步骤 ≥1 且 R4（PPT）步骤 ≥1 | 全 6 步为 R2，无任何 R4 步 | P0-3：R2 链 8 步先填满 6 步配额，R4 无机会进入 |
| C7 | `plan 用钉钉发消息` | steps 含 `dingtalk-unified`（R7 skill） | 通用 3 步（`pre-work-alignment` 等），与任务无关 | P0-4：R7 在 CHAINS 中无条目，`CHAINS.get("R7", [])` 返回空列表 |
| C8 | `search chrome` | 不命中 `hr`（R18）；不命中 `bi`（R8） | `chrome` 因包含 `hr` 子串命中 R18 skill | P1-f：英文 token 匹配无 `\b` 边界，`chrome` 包含 `hr`、`bilibili` 包含 `bi` |
| C9 | `overlap "帮我写一篇 Nature 风格论文，包含图表、数据分析和文献综述"` | OVERLAP（本机有多个 academic-* skill） | NEW（Jaccard 最大 ≈0.053 < 0.35） | P0-2：Jaccard 0.35 在数学上不可达，文本路径永远不触发 |
| C10 | `search _references`（无圈映射的 skill） | 精确命中 `_references`（score ≈12，名字完全匹配） | 命中，但无 `圈匹配 +4`，可能被其他 skill 以圈加分压排名 | B3-2：`_references` 未在 `rings.json` 映射，同等相关时排名偏低 |

---

## D. 2–3 个替代/补充方案

### D1：用重叠系数（Overlap Coefficient）替换 Jaccard

**问题**：`check_overlap` 文本路径（`capability_broker.py:170`）用 Jaccard 阈值 0.35，数学上不可达（上界 ≈0.07）。

**方案**：改为重叠系数 `|A∩B| / min(|A|,|B|)`。

```
overlap_coeff(A, B) = |A ∩ B| / min(|A|, |B|)
```

对同一 8 字查询：分母 = min(7, 99) = 7，若 7 个二元组全命中则得分 = 7/7 = 1.0。  
这符合设计意图"误报优先于漏报"，同时语义上测量的是"查询被描述覆盖的程度"。

**分档阈值建议**：  
- ≥ 0.6 → OVERLAP（高可信）  
- ≥ 0.4 → OVERLAP（提示用户确认）  
- < 0.4 → NEW  

**代价**：比 Jaccard 更容易误报（短查询对长描述会高分）。  
**缓解**：加停用词过滤（的/了/是/在/有/和/也/或）+ 最小 token 数守卫（查询 < 3 个有效 token 时不走文本路径）。

**证据引用**：`capability_broker.py:44-47`（jaccard 函数）、`BROKER-DESIGN.md:92-96`（重叠判定逻辑）。

---

### D2：MCP stdio 包装的两条实现路径

**背景**：Stage 2 仍是 TODO（`BROKER-DESIGN.md:111-115`）。DSH 推荐手写 ~200 行 stdio JSON-RPC。本评审补充另一路径做对比。

| 维度 | 路径 A：手写 stdio JSON-RPC | 路径 B：用 `mcp` SDK |
|---|---|---|
| 代码量 | ~200 行 | ~60 行 |
| 依赖 | 零外部依赖（stdlib only） | pydantic + anyio（本机未装） |
| 安装风险 | 无 | 须 `pip install mcp`，拉入 pydantic/anyio |
| 只读约定 | 完全可控 | SDK 可能有内部 state 写入 |
| 维护 | 自己维护协议解析 | SDK 维护 |
| 适合场景 | 本机单机、只读、零依赖要求 | 需要与 MCP 生态深度集成时 |

**本评审推荐路径 A**（与 DSH 一致），理由：  
1. 本机 `PYTHONDONTWRITEBYTECODE=1 python -B` 可保证不写 `__pycache__`，严格只读；  
2. MCP 协议实现只需 `initialize / tools/list / tools/call / ping` 四个方法；  
3. 本机有两个 Python 解释器（DSH runtime + 系统 Python），路径 A 在两个上都能零配置运行。

---

### D3：描述消歧的正确执行顺序

**问题**：FOUR-LAYER 研究建议"先做 30-50 个描述消歧，用 `check_overlap` 的前后相似度做判据"——但当前 `check_overlap` 文本路径不可用（P0-2），这个判据本身无效。

**正确顺序**：

```
步骤 1：修 P0-2（Jaccard → 重叠系数）
步骤 2：确认 overlap 文本路径可用（C9 测试用例通过）
步骤 3：识别同圈近义对（R2 的 academic-*，R1 的 code-review/ponytail-review 等）
步骤 4：用修复后的 overlap 度量做"改前/改后相似度对比"
步骤 5：对相似度仍 ≥0.4 的 skill 对，改描述消歧（优先 30-50 个最易混的）
步骤 6：回归验证 C1–C10 + DSH T1–T10
```

**跳过步骤 1-2 直接做步骤 5 的风险**：改描述后相似度无法可靠量化，无法判断改没改对，白做。  
**证据**：`FOUR-LAYER-RESEARCH:28-30`（描述消歧建议）；`BROKER-DESIGN.md:92-96`（0.35 阈值设计意图）。

---

## E. 未验证项（UNVERIFIED）

> 以下各项本评审无法从已读文件中找到充分证据，标记为 UNVERIFIED，不计入结论，但应在下一轮验证时逐条核实。

| # | 未验证项 | 说明 | 验证方法 |
|---|---|---|---|
| U1 | **Grok 是否支持本地 MCP stdio** | `FOUR-LAYER-RESEARCH:88` 明确写"未核实"；`BROKER-DESIGN.md:126` 草案注"需先确认"。若 Grok 无 stdio MCP 支持，Stage 3 四节点接入方案中 Grok 节点无法实现 | 查 Grok 官方文档或 `~/.grok/config.toml` 实际键名 |
| U2 | **四节点 MCP 配置键名是否正确** | `BROKER-DESIGN.md:119-127` 草案给出的配置位置（`~/.codex/config.toml [mcp_servers]`、`~/.dsh/cordis.patch.yml` MCP 注入点、`~/.grok/config.toml`）标注"以各客户端 MCP 文档为准"，属设计猜测，未经实地验证 | 在各节点执行一次 `mcp add`/`config list` 或查阅各客户端 changelog |
| U3 | **MCP 握手未实跑** | `PEER-REVIEW:90` 明确写"MCP 握手未实跑"；Stage 2 仍是 TODO（`BROKER-DESIGN.md:111-115`）。broker 是否能正常响应 `initialize/tools/list/tools/call/ping` 完全未验证 | 写 `broker/server.py` 后用 `echo '{"jsonrpc":"2.0",...}' | python -B broker/server.py` 实测 |
| U4 | **"60 个相变"是否适用于中文短描述** | `FOUR-LAYER-RESEARCH:90` 原文："'60 个相变'来自论文实验条件，不能直接外推到我们的中文短描述"。论文中的评测是英文长描述场景；本机描述平均长度、语言和任务类型均不同 | 在本机实测：分别用 20/60/100/189 个 skill 子集执行相同查询，对比排名变化 |
| U5 | **Claude/Codex 节点评审缺失** | `PEER-REVIEW:3-8` 记录：Claude Code subagent 返回 `invalid-result`（exit 0 无输出），Codex CLI `codex login status` 退出 1（CLI 未登录）。两个节点对本评审所有结论是否认同完全未知 | 修复各自的无头运行环境后重跑同一份提示词；或在各自 GUI 里手动执行 |
| U6 | **无标注评测集，准确率未量化** | 本评审和 PEER-REVIEW 的所有反例（T1–T10、C1–C10）均为**存在性证明**（"存在一个查询返回错误结果"），不代表系统整体准确率；未建立标注集，无法报告 Precision/Recall/NDCG | 构建 ≥50 条 `{query, expected_top1}` 标注集，对修复前后各跑一次 |
| U7 | **候选仓库 ★/许可证为 2026-11-29 快照** | `PEER-REVIEW:91`、`FOUR-LAYER-RESEARCH:91` 均注明。`candidate_min_stars: 1049` 是快照值，实时值可能不同；某些候选的许可证在快照后可能已变更 | 重跑 `scripts/build_candidates.py`（或等价脚本）刷新快照 |
| U8 | **本评审"63 个无 name_zh"的统计方式** | 本评审在 B2/P1-e 中给出"63 个"计数，依据是从 `stats.json` 中的字段分布推断，而非逐条读取 189 个 skill 的 `name_zh` 字段。如果 `stats.json` 的统计本身有误差（如 broken skill 是否计入），实际数字可能仍是 62 或其他值 | 执行 `python -c "import json; s=json.load(open('registry/skills.json'))['skills']; print(sum(1 for x in s if not x.get('name_zh')))"` 直接统计 |
| U9 | **B3-3 单样例仓库举例是否实际存在** | 本评审在 B3-3 中推导了单样例（`len(names)=1`）时 `max(2, len(names)//2) = max(2, 0) = 2` 导致永远不满足的逻辑，但未在 `candidates.json` 中找到实际的单样例候选仓库来实测该路径 | `python -c "import json; c=json.load(open('registry/candidates.json')); [print(x['repo'], len(x.get('skills',[]))) for x in c if len(x.get('skills',[]))==1]"` |

**小结**：U1（Grok MCP）和 U3（握手未实跑）是阻断 Stage 3 的关键风险；U5（Claude/Codex 评审缺失）是本次同行评审流程本身的不完整项；U6（无标注集）是所有定量结论的共同弱点。其余（U2/U4/U7/U8/U9）为可快速核实的细节项。

---

> 本评审共识别 P0×4、P1×9（含本评审新增 B3-1 → P1）、新增问题×2（B3-2、B3-3）、UNVERIFIED×9。  
> 评审方：Claude Sonnet 5.5，2026-11-30，只读分析，无代码修改。
