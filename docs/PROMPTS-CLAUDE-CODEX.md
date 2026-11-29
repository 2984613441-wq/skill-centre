# 给 Claude / Codex 的评审提示词（可直接粘贴）

> 用法：Claude 那段贴进 Claude Code；Codex 那段贴进 Codex。两边都要求把结果写到文件，DSH 之后直接读。
> 约束已写死：只读、不装、不改节点配置；结论必须带证据。

---

## 一、给 Claude 的提示词

```text
你是独立评审（Claude）。只读分析：不改文件、不安装、不改任何节点配置、不跑会写盘的命令。

【项目】E:\deepseek-harness\skill-library

【先读这些文件（绝对路径）】
1. reports\FOUR-LAYER-RESEARCH-20261130.md     四层方案研究（L1 描述消歧 / L2 注册表网关 / L3 控制平面 / L4 工作流引擎）
2. docs\BROKER-DESIGN.md                        capability-broker 设计稿（路线 A：本地只读 MCP 服务）
3. broker\capability_broker.py                  原型代码（265 行）
4. index\CAPABILITY-RINGS.md                    20 个能力圈
5. registry\stats.json、registry\skills.json（抽样）、registry\candidates.json、registry\rings.json
6. reports\reviews\PEER-REVIEW-20261130.md      另一份审计（DeepSeek）的汇总，含 21 条问题、T1–T10

【背景事实】
- 本机 4 个 AI 节点：Claude Code、Codex、DeepSeek Harness、Grok；共用 .agents 共享库。
- 已装 189 个 skill、67 个 ≥1000★ 候选、20 个能力圈；53 个正文漂移、1 个坏件。
- 目标：让四个 AI 都能"按任务找能力、装前查重叠、出执行步骤"，而不是各自装一堆 skill。
- 路线 A：不做网关、不装 skill，做一个只读 broker（search_capability / check_overlap / plan_task / registry_status）。

【你要回答】
1. 四层结论逐条判断：同意 / 反对 / 部分同意，理由是什么？特别是：
   - L1 只改 30–50 个描述够不够？有没有比"改 description"更有效的办法（重命名、分层路由、先粗后细、few-shot、工具分组）？
   - L2 "不采用 ContextForge / treg，自建薄 broker"是否成立？自建 broker 的隐性成本（数据新鲜度、权限、维护）被低估了吗？
   - L3 不接 claude-code-router、L4 不引 crewAI/kestra/CompanyOS，判断是否过于保守或过于激进？
2. 对 PEER-REVIEW 里的 21 条问题：哪些成立、哪些过严、哪些漏了？不要重复它，要反驳或补充。
3. broker 的算法：排序权重、中文匹配、重叠判定（阈值 0.35 / 样例过半）具体怎么改？给 10 个应该测的查询与预期 top1。
4. 四节点接入 MCP 的坑：Claude 自己的 MCP 配置方式、Grok 是否支持本地 stdio MCP、DSH 的 MCP 注入点。
5. 2026 年有没有被漏掉的现成方案（能力路由/技能治理/工具选择），给链接与 ★，并说明为什么适合/不适合本机。

【输出格式（中文）】
A. 结论表：层/问题 | 现有判断 | 你同意/反对 | 理由（≤2 行）
B. 反驳与补充清单：按重要度排序，每条带 文件:行 或可复现命令
C. 10 个测试用例：查询 → 预期 top1 → 能暴露什么问题
D. 替代方案：2–3 个，含成本、风险、回滚
E. 未验证项

【硬约束】
- 只读；不要安装、不要改 registry、不要改任何节点的 MCP/skill 配置。
- 不要写代码补丁，只做分析与设计建议。
- 每个结论给证据（文件:行 / 命令输出 / 链接）；不确定标 UNVERIFIED。

【落盘】把完整评审写到：
E:\deepseek-harness\skill-library\reports\reviews\claude-review.md
最后在对话里回一句"已写入 + 三行摘要"即可。
```

---

## 二、给 Codex 的提示词

```text
你是独立工程评审（Codex）。只读分析：不改文件、不安装、不改节点配置。

【项目】E:\deepseek-harness\skill-library
工作目录建议：E:\deepseek-harness

【先读】
1. broker\capability_broker.py                 原型（265 行，纯标准库）
2. docs\BROKER-DESIGN.md                       设计稿与四工具契约
3. reports\reviews\PEER-REVIEW-20261130.md     已有审计（21 条问题、T1–T10）
4. registry\skills.json、candidates.json、rings.json、stats.json
5. reports\FOUR-LAYER-RESEARCH-20261130.md

【背景】
- 189 已装 / 67 高星候选 / 20 圈；broker 只读，目标是被四个 AI 通过 MCP 调用。
- 已有审计指出 5 个 P0：overlap 不看已装来源、文本阈值 0.35 不可达、plan 截断丢域、6 个环无链、候选抽样误判。
- 你的任务不是重复它，而是**验证它、补它、给出最小修法**。

【你要做】
1. 复现验证：用本机 Python 跑下面 10 条，记录实际输出，判断审计的结论是否成立（尤其 T5/T6/T9/T10）：
   $py 'E:\deepseek-harness\skill-library\broker\capability_broker.py' search '修 bug'
   ... search 'excel 表格'
   ... search '包覆'
   ... search ''
   ... overlap 'openai/skills'
   ... overlap '帮我写一篇 Nature 风格的论文，需要先检索文献，再画图，最后润色并回复审稿意见'
   ... overlap 'obsidianmd/obsidian-skills'
   ... overlap 'ima-skills'
   ... plan '写论文并做 PPT'
   ... plan '用钉钉发消息给张三'
   （$py = ~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe）
2. 逐条核对审计的 21 条：确认 / 推翻 / 补充，给出 文件:行。
3. 给出最小修法（不写实现，只给 diff 级方案）：
   - installed_by_repo 索引怎么建、键怎么归一
   - 文本相似度换什么公式、阈值怎么分档
   - plan 的配额与 truncated 字段
   - 候选抽样如何表达置信（sample_ratio / provenance_hits）
4. MCP 包装：手写 stdio JSON-RPC 的字段清单（initialize/tools/list/tools/call/ping）、工具 schema、超时与错误映射；为什么不用官方 mcp SDK。
5. 四节点接入：Claude/Codex/DSH/Grok 各自的配置位置与键名；哪些你能确认，哪些是 UNVERIFIED。

【输出格式（中文）】
A. 10 条实测结果表：命令 | 实际输出摘要 | 审计说法是否成立
B. 结论：确认/推翻清单（带文件:行）
C. 最小修法：5 条 P0 + 3 条 P1，按优先级
D. MCP 方案：协议字段 + 四个工具 schema + 启动命令
E. 回归测试：给出可直接运行的测试脚本思路（不要求现在写）
F. 未验证项

【硬约束】
- 只读；不要改 registry、不要改 broker、不要装依赖。
- 不要生成大段新代码；只给方案与关键片段。
- 每条结论带证据；不确定标 UNVERIFIED。

【落盘】把完整评审写到：
E:\deepseek-harness\skill-library\reports\reviews\codex-review.md
最后回一句"已写入 + 三行摘要"。
```

---

## 三、跑完之后

DSH 会读 `reports/reviews/claude-review.md` 与 `codex-review.md`，和现有 `PEER-REVIEW-20261130.md` 合成一份三方对照，再决定：

1. 先修哪几条 P0；
2. broker 的 overlap/plan 是否重写；
3. 要不要在 MCP 化之前先做 T1–T10 回归脚本。
