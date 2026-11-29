# Capability Broker 独立工程评审

2026-11-30 · Codex

复核了原型、设计稿、同行审计、四份 registry 数据和四层研究报告。四节点配置核对沿用共享契约 `4 的证据口径。评审只运行查询与内存构造用例，唯一落盘产物是本报告。以下项目内的 `文件:行` 均相对于 `E:\deepseek-harness\skill-library`。

## A. 10 条实测结果

工作目录 `E:\deepseek-harness\skill-library`。指定解释器是 `~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`（3.12.14）。命令栏省略共同前缀 `& $py -B -X utf8 'E:\deepseek-harness\skill-library\broker\capability_broker.py'`。十条均退出 0。空字符串经 Python `subprocess.run(argv)` 传入并核实返回的 `query` 长度为 0，以避开 PowerShell 原生命令的空参数转发差异。

| 命令 | 实际输出摘要 | 审计说法是否成立 |
|---|---|---|
| `search '修 bug'` | `ring_hint=["R1"]`。前五 `dev-expert__skillhub` 4.04，`dispatching-parallel-agents`、`gh-address-comments`、`gh-fix-ci`、`jupyter-notebook` 均 4.00。扩到 200 条后 `systematic-debugging` 第 34，3.77。 | T1 成立（原型 108–132）。 |
| `search 'excel 表格'` | `R4`。前五 `dingtalk-unified` 9.06、`officecli-word-form` 5.50、`markitdown-skill` 4.16、`officecli` 与 `pdf-image-text-extractor` 各 4.00。扩榜 `xlsx` 第 7。 | T2 成立（原型 108–134，`registry/skills.json:9602–9607`）。 |
| `search '包覆'` | 无圈提示。`a-stock-data` 9.05（中文重合 100%），`nature-shared` 2.00（中文字符重合 50%）。 | T3 成立（原型 33–41、117–124，`registry/skills.json:48`）。 |
| `search ''` | `query=""`、`ring_hint=[]`。`_references`、`a-stock-data`、`ai-workbench-entry`、`dispatching-parallel-agents`、`dsh-genui` 均为 7.0，理由均为“名字包含”。 | T4 成立（原型 88、102–105、128–134）。 |
| `overlap 'openai/skills'` | `kind=text, verdict=NEW`，未找到相似项。已装表有 28 条记录指向该仓库，该仓库未入候选表。 | T5 成立（原型 145–180，`registry/skills.json:508–513`，全表聚合）。 |
| `overlap '帮我写一篇 Nature 风格的论文，需要先检索文献，再画图，最后润色并回复审稿意见'` | `kind=text, verdict=NEW`。扩测最高 `academic-polish` 3/57 = 0.05263，其次 `academic-response` 3/60 = 0.05000。 | T6 漏报成立。“阈值不可达”的绝对说法见 B02（原型 165–180）。 |
| `overlap 'obsidianmd/obsidian-skills'` | `kind=repo, verdict=DUPLICATE, skill_count=7`。同名命中 `defuddle`、`json-canvas`、`knap`、`obsidian-bases`、`obsidian-cli`、`obsidian-headless`、`obsidian-markdown`。 | 与设计稿示例一致。原审计 T7 是单样例 `a/b`，见 B09/B10（`docs/BROKER-DESIGN.md:29–45`，`registry/candidates.json:465–483`）。 |
| `overlap 'ima-skills'` | `kind=skill, verdict=DUPLICATE, match=ima-skills, rings=null`，理由“同名 skill 已安装”。 | T8 成立。注册表标记坏件，补跑 `search 'ima-skills'` 为空（原型 95–96、159–169，`registry/skills.json:582–590`）。 |
| `plan '写论文并做 PPT'` | `rings=[R2,R4]`。6 步均为 R2，依次 `academic-search`、`academic-read`、`academic-write`、`academic-figure`、`academic-polish`、`academic-review`。 | T9 成立。识别到 R4，截断后没有 PPT 步（原型 184–188、211–225）。 |
| `plan '用钉钉发消息给张三'` | `rings=[R7]`。实际三个步骤均标 R0，依次 `pre-work-alignment`、`verification-before-completion`、`experience-capture`。 | T10 成立。`dingtalk-unified` 已装且属 R7，本次只运行计划查询（原型 184–225，`registry/rings.json:496–498`）。 |

## B. 原审计逐条核对

收到的 `PEER-REVIEW-20261130.md:10` 称底稿有 21 条，项目里的评审文件只给了摘要、测试和修改建议。以下按可追溯段落拆成 21 个核对点，B 编号由本报告编排，原底稿编号映射为 UNVERIFIED。原型均指 `broker/capability_broker.py`。

| 条目 | 判定 | 证据 |
|---|---|---|
| B01 已装仓库来源未参与查重 | **确认，纠正一个例子** | 原审计 18–21。原型 145–164。全表来源计数 28/20/17/10/9 成立，五个完整仓库键均返回 NEW。原文简写 `OfficeCLI` 则命中已装 `officecli` 并返回 DUPLICATE；见 `registry/skills.json:1351`。 |
| B02 文本阈值 0.35 不可达 | **确认 T6 漏报，推翻绝对说法** | 原审计 23–25。原型 33–47、165–180。T6 42 字符、31 个查询 token，全库最高 0.05263。以 `academic-polish` 注册描述本身为查询，实测该项 0.90。 |
| B03 多圈计划截断 | **确认** | 原审计 27–29。T9 的 R4 全丢。补测“生成一份数据分析报告”确为 5 步 R4 后第 6 步 `xlsx`（原型 184–190、211–225）。 |
| B04 六圈缺链 | **确认，补充条件** | 原审计 31–33。`RING_HINTS - CHAINS` 恰为 R7/R11/R14/R16/R17/R18。单独命中缺链圈时落入通用步骤，混合命中时可能直接隐去该圈。R16/R17 在索引中现有为 0（原型 51–72、184–225，`index/CAPABILITY-RINGS.md:27–28`）。 |
| B05 空查询误报 | **确认** | 原审计 37。`"" in name` 真，未坏且非空 id 获得 +7，漂移项可再扣 0.5（原型 88、94–105、128–134）。 |
| B06 短查询排行受圈分支配 | **确认，细化** | 原审计 38。T1 前十都只有“圈匹配”解释，但第 1 分数 4.04 有额外弱词面分。`systematic-debugging` 有词面加分，仍被 0.5 漂移罚分压到 3.77（原型 108–132）。 |
| B07 CJK 跨边界造词 | **确认** | 原审计 39。`CJK.findall` 先移除非汉字，注册描述的“工具包 — 覆盖”拼出“包覆”。描述、中文名和一句话在拼接后还会跨字段造词（原型 33–41、100、117–124，`registry/skills.json:48`）。 |
| B08 单字和虚词放大 | **确认** | 原审计 40。`合同` 返回 `obsidian-headless` 2.0，仅命中一个中文名字符。`的` 给 `paper-figure-mining` 10.0，来自中文名包含 6 分和字符 4 分（原型 106–116，`registry/skills.json:4287`、`registry/skills.json:6493`）。 |
| B09 候选采样覆盖率及零样本 | **确认** | 原审计 43。67 个候选合计 11,211 条计数、375 个样例（3.345%），18 个零样例。补跑 `blader/humanizer`（0/1）和 `mattpocock/skills`（4/39，0 命中）均 NEW。生成器取去重后的前 10 个目录名，覆盖率不能解释为统计置信度（`scripts/build_highstar_sources.py:112–128,137–141`，`registry/candidates.json:5,349`，原型 151–158）。 |
| B10 单样本 T7 | **确认现状，修正期望** | 原审计 43、57、76。`a/b` 不在实库。在内存注入 `{repo:"a/b",skills:["xlsx"],skill_count:1}`，返回 OVERLAP（1/1）。全量单技能且同来源才能支持 DUPLICATE，单个同名或不全样本证据不足（原型 148–158）。 |
| B11 中文查不到英文技能 | **确认样例，收窄因果** | 原审计 41。空 `name_zh` 共 62 条。`表格` 首名钉钉、`xlsx` 第 6。缺中文名是覆盖缺口，排序还受描述词面、圈分、同分 registry 顺序影响（`registry/stats.json:71`、`registry/skills.json:3498–3503`，原型 97–132）。 |
| B12 英文子串误触发 | **确认** | 原审计 42。补跑 `chrome`→R18、`bilibili`→R8、`across`→R14，分别由 `hr/bi/ros` 子串触发（原型 60、66、70、75–81）。 |
| B13 坏件语义不一致 | **确认，补充两个入口** | 原审计 44、58。`ima-skills` 被 search/文本查重跳过，精确 id 及候选样例命中仍计入已装。plan 的 `have` 也收录坏件，当前链碰巧未引用它（原型 94–96、148–169、202–218，`registry/stats.json:13–15`）。 |
| B14 只读包装可能产生字节码 | **确认风险，限定当前状态** | 原审计 45、82。CLI 直接运行脚本，本次导入探针均使用 `-B`。拟议包装会导入项目模块，应由启动器使用 `-B`，无需同时设置同义环境变量。`broker/` 目前只有原型（原型 262–263，`docs/BROKER-DESIGN.md:111–115`）。 |
| B15 已装来源键归一 | **确认必要，补充消歧** | 原审计 73。当前只有候选键大小写比较。两个 Obsidian 仓库键及本地同名并存，不能从 basename 或名字命中推断仓库重命名（原型 148–164，`registry/skills.json:3845,4104,4335`）。 |
| B16 换重叠系数并设 0.6/0.4 | **方向有据，阈值和公式效果 UNVERIFIED** | 原审计 74。T6 上获最高 Jaccard 的两项朴素重叠系数仅 3/29 和 3/31；单 token 的重叠系数又可膨胀为 1。需要短字段、跨语言概念和支持度门槛（原型 33–47、165–178）。 |
| B17 计划轮转、补链和可见截断 | **确认方向，补充意图与容量边界** | 原审计 75。固定链从 `markitdown-skill` 开始，轮转仅保证 R4 一席时依然可能没有 PPT。还需按明确产出挑代表步骤，并报告超预算圈（原型 188、211–225）。 |
| B18 输入校验与 limit | **确认缺口** | 原审计 77。`--limit -1` 进入 Python 负切片，`ring=R2` 仍能返回 R9 的精确命中。当前 ring 是提示覆盖，设计稿称“强制指定”，语义需同步。空 overlap 返回 NEW，空 plan 返回 R0/R1（原型 88–92、125–134、149–180、206–208、243–249，`docs/BROKER-DESIGN.md:88`）。 |
| B19 SDK 缺失和手写包装 | **确认解释器事实，工期估算 UNVERIFIED** | 原审计 81–83。指定 Python 3.12.14 和 PATH 首位 FishSim Python 3.7.7 的 `find_spec("mcp")` 均为 `None`。官方 SDK 依赖含 anyio/pydantic。约 200 行与 2 s 是否可达须验收（`docs/BROKER-DESIGN.md:111–115`，官方 SDK `pyproject.toml`，见 D）。 |
| B20 四节点接入未知 | **补充本机配置证据** | 原审计 84、90 的 broker 握手仍 UNVERIFIED。DSH 和 Grok 各有可查的 stdio 条目，配置位置与键可确认（见 D；`docs/BROKER-DESIGN.md:119–126`）。 |
| B21 描述相似度评估和四层取舍 | **确认风险，补充评估方式** | 原审计 64–69、89。T3/T6 说明相似度前后变化不足以量化路由改善。先用带预期技能和负例的固定查询集看 Top-3 命中、空结果和跨圈误报。保留四工具薄 broker、计划只提供建议（`reports/FOUR-LAYER-RESEARCH-20261130.md:10–15,25–30,71–75,88–91`）。 |

额外证据有两项。其一，Obsidian 七条同名中，五条来源标为 `kepano/obsidian-skills`，`knap` 为本机，只有 `obsidian-headless` 指向目标仓库且是 INFERRED。同仓索引另有未进入样例的 `obsidian`，也是 INFERRED。应分别计数，保留仓库迁移为 UNVERIFIED。其二，CLI `status` 实得 189/1 坏件/53 漂移/67 候选/最低 1049★，规则有 20 圈但注册映射只有 18 圈有映射键值，缺 R16/R17。`rings.json` 共 186 个 id，另有 3 个已装 id 未映射。前三项以运行输出及全表聚合为证据，字段含义分别见 `registry/skills.json:1338,3845,4028,4104,4213,4274,4335,4396`、`registry/stats.json:2–15`、原型 51–72、231–240。

## C. 最小修法

| 优先级与改点 | 差异级方案及验收 |
|---|---|
| P0-1 · 已装来源索引（原型 20–26、145–164） | 启动或 CLI 单次加载后建 `installed_by_id`、`installed_by_repo[key] -> [id, broken, confidence]`、`candidates_by_repo`，各入口共享校验后的快照。仓库键两边共用：trim → 解析受支持 GitHub 的 HTTPS/SSH URL、`git@github.com:owner/repo` 或裸 `owner/repo` → 去尾斜杠及末尾 `.git` → 校验恰好 owner/repo → casefold。只接受仓库根路径。其他 host 若需要支持，保留 host 为键的一部分。拒绝 URL 中未预期的路径段、查询串和 fragment；未知合法仓库归 repo/UNKNOWN。裸 id 先精确匹配，basename 仅显式别名或唯一命中后作为提示，冲突要求给完整仓库。保留每条登记的证据等级。`VERIFIED_LOCAL`、`REPO_LISTED` 可触发仓库重复风险，其中后者只证明目录对应；`INFERRED/CITED` 等随结果返回为弱证据。T5 返回 `repo/DUPLICATE`、28 条登记命中，`scope=known_installed_subset` 表示已知子集的重复风险，仓库全量覆盖单独留空。`ima-skills` 返回 `BROKEN` 并带 `present=true`。 |
| P0-2 · 文本重叠（原型 33–47、165–178） | 对查询按标点及明确“并/再”等动作边界分段，双方做 NFKC、连续 CJK 二元组、ASCII 完整 token、少量中英概念对照。以 id、中文名和现有一句话或精简领域词作为技能画像，长描述提供弱佐证。逐段对每项算加权重叠系数 `Σw(Q∩S)/min(Σw(Q),Σw(S))`，按最高有效分排序。权重初值：特定动作或产出概念 2，其他实义 token 1，停用词 0。中英别名折叠后去重，屏蔽只共用主题词如 Nature 的情况。至少两个独立证据（其中一个为动作或产出），或一个精确、可区分的动作+产出短语。初始 ≥0.60 为高、[0.40,0.60) 为可能，均返回 OVERLAP 并标 evidence/score/band；不达门槛或无有效实义词返回 UNKNOWN。若要保留文本 NEW，只在有码表覆盖充分的明确负例上启用。T6 用小词表覆盖“检索文献/文献检索 ↔ literature search”“画图 ↔ figure”“润色 ↔ polish”“回复审稿意见 ↔ reviewer response”，按技能画像挂到对应 academic 技能，输出命中分段。与纯重叠系数相比，支持度门槛处理单词虚高；向量路线需要模型与新依赖。阈值是待标定初值。 |
| P0-3 · plan 配额与截断（原型 184–188、202–228） | 保留总预算 6。按显式产出/工具、实际词面强度、首次命中位置、圈编号排列分配优先级。先对每个有可用链的显式域预留 1 步，动作/产出匹配优先，如 `写论文→academic-write`、`PPT→pptx`。剩余预算在各圈队列轮转；逐项跳过跨圈重复 id，继续取下一项。输出按必要前置→产出顺序排序，轮转只决定取舍。通用项最多补到 3，且在域步骤分配之后。返回 `truncated: bool`、`omitted_step_count`、`omitted_rings[]`，分别标出可用步骤被预算省略、完全没分到席位的有链圈；缺链单列 `uncovered[]`。同圈先到先得会复现 T9，轮转原链首项会选错 PPT。回归要求 T9 有论文和 PPT 出产项，论文产出先于 PPT，超过六个显式域可见省略原因。 |
| P0-4 · 缺链与退化（原型 184–225） | 只为证据明确的场景补小链。R7 钉钉消息意图选 `dingtalk-unified`，候选步骤附 `requires_confirmation=true` 和发送前核对收件人/内容的说明。R11、R14、R18 首版可用 `missing_reason=no_chain` 与同圈已装可用匹配。R16/R17 明示 `missing_reason=no_installed_skill`，可列同圈候选仓库元数据，能力限资料整理和初筛。上面都不将候选仓库塞进可用步骤。`have` 排除坏件，区分无链、链全不可用和没匹配到目标。T10 第一域步骤为 R7 钉钉，查询过程只有建议（`index/CAPABILITY-RINGS.md:187–193,281–287,360,403–433,512`）。 |
| P0-5 · 抽样证据与 verdict（原型 151–158） | 输出 `sampled_count`、`skill_count`、`sample_ratio`（已知正数分母时为去重样例计数/总计数，否则 `null`）、`name_hits[]`、`provenance_hits[]`（含 id、来源证据等级、是否在样本及坏件状态）。标 `sample_method=first_listed` 和 `coverage=complete/partial/none/unknown`；计数相等只表示快照表面覆盖齐全，仍需核对来源。已知同仓重复风险按 P0-1。其余零样本或部分样本 0 命中→UNKNOWN，部分样本同名→OVERLAP，具完整且可信的仓库快照、0 命中且无同仓证据→NEW（限定快照）。单样本 1/1 要同仓证据支持才可 DUPLICATE。Obsidian 当前 7 个同名与 1 个样本内弱来源命中分开列，默认 OVERLAP。若确认仓库迁移，后续通过有证据的显式 alias 合并。 |
| P1-1 · 检索词面（原型 33–41、75–81、97–124） | 复用 P0-2 的分词边界。英文提示用完整 token 或明确短语，另外从 id 的连接符切出子词。对 `的` 等单字停用，无独立词面证据时取消单字符重合加分。小别名表先覆盖 `修 bug/debug→systematic-debugging`、`excel/表格→xlsx`、`ppt/幻灯片→pptx`。排序先分精确 id/明确产出词面/弱词面，圈和漂移在档内排序。`why` 列实际信号。同分按 id 稳定。 |
| P1-2 · 参数与 registry 快照（原型 20–26、85–92、145–149、202–208、231–239、243–249） | CLI 与 MCP 共用类型与界限校验。文本 strip 后非空，搜索 limit 默认 5，范围 1–20，错误显式返回，避免负切片。把显式 ring 定义为严格过滤，并同步用户说明。加载时校验四份表的必要类型、id 唯一性、圈值与来源；区分 `None` 和合法空集合。启动只读加载一次，以重启重载，不把错误快照解释成空库。`registry_status` 沿用原有 5 个字段，从同一快照算，`stats.json` 用作校验而非在线第二套事实。 |
| P1-3 · MCP 最薄可测包装（设计稿 111–126） | 新增一个独立 `broker/server.py` 入口，复用四函数与快照，无需添加 `__init__.py` 即可通过脚本路径启动。集中实现协议校验、体积限制和错误映射。先以假客户端走通，再由四节点实际调用验证。补同步 `docs/BROKER-DESIGN.md` 的协议和结果契约。 |

## D. MCP 方案

### 传输、生命周期与方法

基线提案为 2025-11-25，另测试 2025-06-18。只有实现并通过各自的帧测试后才声明两版支持。stdin/stdout 用 UTF-8、逐行 JSON-RPC 2.0，单条消息占一行并即时 flush。诊断只写 stderr，默认记录方法/错误代码/耗时，省略工具参数、用户文本、环境和本地配置值。请求含 `jsonrpc:"2.0"`、字符串或整数 `id`、`method`、可选对象 `params`。响应保留 id，`result` 或 `error` 二选一。通知无 id、无响应；解析/无有效 id 的请求错误取 `id:null`。读到 EOF 退出。

| 方法 | 请求里的字段 | 成功响应或处理 |
|---|---|---|
| `initialize` | `params.protocolVersion`、`capabilities`、`clientInfo:{name,version}` | `result:{protocolVersion,capabilities:{tools:{}},serverInfo:{name:"capability-broker",version:"0.1.0"}}`。支持请求的版本就回显，否则回服务器支持版本让客户端决定继续或断开。后续需收到 initialized 通知才接工具请求。 |
| `notifications/initialized` | `method`；通知没有 `id` | 标记就绪。若实现 `notifications/cancelled`，读取 `params.requestId`（可选 `reason`），尽早终止该调用并清理资源，忽略已结束的 id。 |
| `tools/list` | 可选 `params.cursor` | `result.tools[]`，每项含 `name,description,inputSchema`。四工具一页，无 `nextCursor`。收到未知游标按无效参数处理。工具集合固定，省略 `listChanged`。 |
| `tools/call` | `params.name`、可选对象 `params.arguments`，按工具校验 | `result.content:[{type:"text",text:"<序列化 JSON>"}]`、`structuredContent:<同一结果对象>`、`isError:false`。保留 text 供兼容客户端用。JSON-RPC id 与工具结果分别处理。 |
| `ping` | 无业务参数 | `result:{}`。初始化前允许按协议处理 ping。 |

协议依据为 MCP 的 [2025-11-25 传输](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)、[生命周期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle)、[工具](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) 与 [ping](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/ping)，兼容版参数校验见 [2025-06-18 工具规范](https://modelcontextprotocol.io/specification/2025-06-18/server/tools)。

### 四工具输入 schema

工具描述随 tools/list 公开。以下 JSON Schema 属性由同一组参数规格生成，实际处理再拒绝仅由空白构成的字符串。允许 `registry_status` 省略 arguments 或传 `{}`。其余三个参数对象不能为空。

| 工具 / 描述 | `inputSchema` | 最小成功输出 |
|---|---|---|
| `search_capability` / 查可用的已装技能与命中理由 | `{"type":"object","properties":{"query":{"type":"string","minLength":1,"maxLength":512},"ring":{"type":"string","pattern":"^R([0-9]\|1[0-9])$"},"limit":{"type":"integer","minimum":1,"maximum":20,"default":5}},"required":["query"],"additionalProperties":false}` | `query,ring_hint,results[]`，结果沿用 `id,name_zh,score,rings,why,source,drift`。 |
| `check_overlap` / 按技能 id、仓库或任务文字给重叠证据 | `{"type":"object","properties":{"target":{"type":"string","minLength":1,"maxLength":2048}},"required":["target"],"additionalProperties":false}` | `target,kind,verdict,reason`，保留已有字段并按分支增加 `present`、`scope`、`matches` 或 C 中的抽样和来源证据。 |
| `plan_task` / 从已装能力给出只读步骤和覆盖情况 | `{"type":"object","properties":{"goal":{"type":"string","minLength":1,"maxLength":2048}},"required":["goal"],"additionalProperties":false}` | `goal,rings,steps,handoff,note,truncated,omitted_step_count,omitted_rings,uncovered`。`steps` 含 `n,ring,skill`，必要时带确认标记。 |
| `registry_status` / 查看本机 registry 快照计数 | `{"type":"object","properties":{},"additionalProperties":false}` | `installed,broken,drift,candidates,candidate_min_stars`。 |

### 超时与错误映射

- UTF-8 解码或 JSON 语法错误→`-32700`，请求封装非法→`-32600`，未知 RPC 方法→`-32601`，无效 RPC 参数或未知工具→`-32602`，包装器未预期的内部错误→`-32603`。初始化未完成的工具请求可返回服务端自定义错误 `-32002`，文档列明含义。2025-11-25 模式下，形状合法的工具调用中，具体业务参数验证失败可用 `isError:true` 与 `INVALID_ARGUMENT` 提供可修正提示；2025-06-18 按其文档把无效工具参数映射至 `-32602`。未知合法仓库、低覆盖和坏件属于业务查询结果（`UNKNOWN/BROKEN`）。
- 启动加载失败，stderr 简记失败阶段并退出非零，由客户端启动超时兜底；运行期工具可预期故障用 `isError:true`、简短 text 和稳定错误标识，如 `TIMEOUT`、`RESULT_TOO_LARGE`。结果最多 64 KiB（整条 UTF-8 协议帧），先用有界枚举、字段和文本长度控制，超出时返回完整的错误帧。请求也按 64 KiB 有界读取；超限排空当前行再恢复，EOF 关闭。错误体不回显超长输入。
- 初始目标每次调用 2 s，自收到有效工具请求起使用单调时钟，循环里协作检查，快照预加载将文件 I/O 移出调用。Windows 线程等候超时本身无法终止运行中的任务，协作检查覆盖不到的硬阻塞交由客户端超时与子进程回收。可配置客户端先试启动 10 s、工具 5 s，重启后通过慢任务与下一条 ping 核验，实际耗时 UNVERIFIED。

启动提案使用绝对脚本路径，客户端无须依赖 cwd 或 PowerShell。

~~~powershell
$py = '~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py -B -X utf8 'E:\deepseek-harness\skill-library\broker\server.py'
~~~

`command` 是解释器绝对路径，`args` 是 `["-B","-X","utf8","E:/deepseek-harness/skill-library/broker/server.py"]`。手写只覆盖上述固定契约，满足现有解释器、纯标准库和零安装边界；SDK 可降低版本演进成本，但这两个解释器都找不到 `mcp`，其依赖包含 anyio 和 pydantic。手写路线必须把初始化、无响应通知、错误分类、帧限制和兼容性纳入测试。若后续启用更多 MCP 功能或新版生命周期，再比较 SDK 与继续手写的维护成本。[官方 Python SDK 依赖](https://github.com/modelcontextprotocol/python-sdk/blob/main/pyproject.toml)。

### 四节点配置核对

| 节点 | 配置路径与最小键 | 核验范围 |
|---|---|---|
| Claude Code | 用户范围 `~\.claude.json` 的 `mcpServers.capability-broker`，键 `type:"stdio",command,args`。项目范围为项目根 `.mcp.json`，同顶层 `mcpServers`。按范围选择 `claude mcp add --transport stdio --scope user/project capability-broker -- <python> ...` 是未来操作。 | 本机用户级形状在 `.claude.json:4366–4370` 有键名级证据。项目写法由 `docs/BROKER-DESIGN.md:123` 与本机 `E:\deepseek-harness\deepseek-harness-context\02-skills\codex-only\migrate-to-codex\references\differences.md:40` 互证。官方 Claude MCP 页面本轮返回 403，精确 CLI 选项和项目审批行为 UNVERIFIED。 |
| Codex | `~\.codex\config.toml` 的 `[mcp_servers.capability-broker]`，`command,args`，可用 `startup_timeout_sec,tool_timeout_sec`。 | 本机同型节和键见 `config.toml:79–89`，超时键见 [OpenAI Codex MCP 文档](https://developers.openai.com/codex/mcp)。 |
| DSH | `~\.dsh\cordis.patch.yml`，Cordis `insert` 下一个插件行 `id`、`name: "@deepseek-ai/dsh-mcp-client"`，其 `config` 下 `serverName,transport: stdio,command,args`。profile 专属 scope 可沿 `.dsh\profiles\<profile>\cordis.patch.yml` 查证。 | 本机全局文件第 1–8、12–19 行已有两个同形 stdio 条目。`E:\deepseek-harness\rules\AI-COLLAB-V2-INTEGRATION-20261122.md:51` 记录已有服务曾见工具目录。目标 profile 是否加载新条目及其超时配置键 UNVERIFIED。 |
| Grok CLI | `~\.grok\config.toml` 的 `[mcp_servers.capability-broker]`，`command,args`，可选 `startup_timeout_sec,tool_timeout_sec`。本机内附指南也列出项目范围 `.grok/config.toml`。 | 本机 `config.toml:26–29` 有同型条目。随附 `~\.grok\docs\user-guide\07-mcp-servers.md:19–35,133–135,170–178` 明示本地 stdio 和 scope。这个 broker 的连接与授权 UNVERIFIED。 |

## E. 回归脚本思路

用标准库 `unittest` 加 `subprocess`，未来放 `broker/tests/test_broker.py` 和 `broker/tests/test_stdio.py`。环境不安装依赖。实现后可从任何 cwd 运行 `& $py -B -X utf8 -m unittest discover -s 'E:\deepseek-harness\skill-library\broker\tests' -v`。断言稳定契约，榜单用前 3、排除项和必要字段，避免固定每个浮点分值。

1. CLI 用 `[sys.executable,"-B","-X","utf8",absolute_script,cmd,arg]`，退出码、stderr 和 JSON 分开检查。固化 A 的真实快照作基线。修改后断言 T1/T2 目标进前 3、T3 排除股票技能、T4 三工具拒空、T5 有仓库来源、T6 有分段匹配、T8 显示坏件、T9 有两个明确产出、T10 选钉钉且无需调用任何发送入口。Obsidian 保留七条同名证据并分来源。另测三条英文子串和单字负例。
2. 用内存对象隔离 T7。分别构造 1/1 同仓、1/1 只同名、1/100 命中、0/100 无样本、完整无交集和未知总量。对仓库键测大小写、HTTPS/SSH、尾斜杠、`.git`、同名异主和相似恶意域名。对 plan 测六席边界、超过六圈、跨圈重复、坏件、缺链及有域但零可用步骤。含三环的正例同时检查顺序有效和遗漏统计。
3. stdio 子进程从与项目无关的 cwd 启动。按字节发 `initialize→notifications/initialized→tools/list→tools/call→ping`，核对 id、UTF-8、每帧 JSON、通知零响应、四个 schema、`structuredContent` 与 text 同义。用读线程与有界队列让 Windows 管道测试可以超时，finally 回收进程。另测两版协商、未知工具、非法帧恢复、错误参数、超长输入/输出、协作超时、退出与恢复。前后比较 registry 内容哈希和项目目录项，确认没有 bytecode 产物。四节点验收用各自正常入口完成同一例的 `tools/list` 和 `registry_status`，记录实际结果。
4. 固定一个小型带标签的中英查询集，含长描述、泛词、多动作和跨圈负例。比较 0.40/0.60 两档的正确命中和误报，并保留每次评分的分段证据。配置键校验和四节点运行时验收为独立项。

## F. 未验证项

- **UNVERIFIED** · 原审计完整 21 条底稿及原编号映射。B 是交付文件中可见审计内容的逐点复核。
- **UNVERIFIED** · P0/P1 尚未实现。新公式、阈值、排序和计划配额是可测试的初值，未取得标注集或准确率。
- **UNVERIFIED / NOT_CALLED** · 新 broker MCP server 尚不存在，四节点均未试握手或调用。Claude 项目范围的精确 CLI 参数、DSH 目标 profile 与插件超时键、各客户端实际协商版本仍待实测。现有节点配置保持原样。
- **UNVERIFIED** · 候选 star、许可证、上游重命名及完整 skill 清单。实测只用 `registry/candidates.json:2` 所标的 2026-11-29 快照和本地来源字段。`sample_ratio` 仅测覆盖率。

