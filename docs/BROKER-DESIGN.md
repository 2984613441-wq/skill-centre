# capability-broker 设计稿（路线 A）

> 只读、无网络、零外部服务。第一阶段是 CLI 原型（已跑通），第二阶段才是 MCP 包装与四节点接入。
>
> **v2（2026-11-30）**：按两份独立审计修了 P0——`overlap` 先查已装来源、文本改用重叠系数 + 概念圈映射、
> `plan` 按圈配额且报告截断、抽样置信显式化（0 样例 = UNKNOWN）、空查询/环/长度/limit 全部加守卫。
> 12 条回归用例见 `broker/tests/test_broker.py`。

## 一、定位与非目标

**做**：让任意 AI 用一句话查到「本地哪个 skill 合适 / 装这个会不会重复 / 这件事该怎么排步骤 / 库现在什么状态」。

**不做**：不安装、不更新、不删除 skill；不路由模型；不代理请求；不读用户对话内容。

## 二、四个工具

### `search_capability(query, ring?, limit?)`

返回排序后的本地 skill，带“为什么”。

```json
{
  "query": "写论文",
  "ring_hint": ["R2"],
  "results": [
    {"id": "academic-write", "name_zh": "论文写作", "score": 12.66,
     "rings": ["R2"], "why": "中文字符重合 100%、中文重合 50%、圈匹配 R2",
     "source": "Yuan1z0825/nature-skills", "drift": "identical"}
  ]
}
```

### `check_overlap(target)`

`target` 可以是已装 skill id、候选仓库 `owner/repo`、或一段文字。

```json
{"target": "obsidianmd/obsidian-skills", "verdict": "DUPLICATE",
 "installed_names": ["defuddle", "json-canvas", "knap", "obsidian-bases", "obsidian-cli", "obsidian-headless", "obsidian-markdown"],
 "reason": "样例 7/7 个 skill 中 7 个已在本地"}
```

判定：

| 情况 | 结论 |
|---|---|
| 同名 id 已装 / 候选样例过半已装 | `DUPLICATE` |
| 有 1 个以上已装，或描述相似度 ≥0.35 | `OVERLAP` |
| 都没有 | `NEW` |

### `plan_task(goal)`

```json
{"goal": "做一次文献综述并写成论文", "rings": ["R2"],
 "steps": [{"n": 1, "ring": "R2", "skill": "academic-search"}, "..."],
 "handoff": ["目标", "产出", "验收", "证据", "回滚"]}
```

### `registry_status()`

```json
{"installed": 189, "broken": ["ima-skills"], "drift": 53, "candidates": 67, "candidate_min_stars": 1049}
```

## 三、数据源

| 文件 | 内容 |
|---|---|
| `registry/skills.json` | 189 已装：根目录哈希、漂移、上游、许可证 |
| `registry/candidates.json` | 67 高星候选：★、许可证、样例 skill |
| `registry/rings.json` | 已装 id → 圈（由 `index/CAPABILITY-RINGS.md` 生成） |
| `index/CAPABILITY-RINGS.md` | 20 圈、圈间影响、扩展路线 |

全部只读；更新靠重跑 `scripts/build_*.py`。

## 四、排序算法（当前实现）

```
score = 12·(名字完全匹配)
      + 7·(名字包含)
      + 6·(中文名互相包含)
      + 4·(中文字符重合率 ≥0.5)
      + 9·(中文二元组重合率)
      + 3·(英文 token Jaccard)
      + 4·(圈命中)
      − 0.5·(漂移) − ∞·(frontmatter 损坏)
```

说明：

- 中文按“字符 + 二元组”两级匹配，避免长英文描述稀释。
- 圈命中来自 `RING_HINTS`（20 圈的关键词表），可用 `--ring` 强制指定。
- 输出必须带 `why`，否则用户无法判断排序是否可信。

## 五、重叠判定（当前实现）

1. 仓库：取候选的样例 skill 名，与已装 id 求交；`≥ max(2, 半数)` → DUPLICATE。
2. 文本：与全部已装描述算 token Jaccard；`≥0.35` 取前 5 个 → OVERLAP。
3. 阈值是经验值，**误报优先于漏报**：宁可提示“可能重叠”，也不让重复悄悄装进去。

## 六、部署形态

### 阶段 1（已完成）

单文件 CLI：

```powershell
$py = '~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py 'E:\deepseek-harness\skill-library\broker\capability_broker.py' search '写论文'
& $py '...\capability_broker.py' overlap 'mattpocock/skills'
& $py '...\capability_broker.py' plan '做一次文献综述'
& $py '...\capability_broker.py' status
```

### 阶段 2（已完成，2026-11-30）

- `broker/server.py`：手写 stdio JSON-RPC，零依赖，实现 `initialize / notifications/initialized / tools/list / tools/call / ping`；
- stdout 只走协议，日志走 stderr；异常映射为 `isError:true`，不把 traceback 写进 stdout；
- 启动命令：

```powershell
$py = '~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
$env:PYTHONUTF8='1'; $env:PYTHONDONTWRITEBYTECODE='1'
& $py -B 'E:\deepseek-harness\skill-library\broker\server.py'
```

- 握手测试：`broker/tests/test_stdio.py`，与 12 条 broker 用例一起跑，共 13 条通过。

### 阶段 3（待验证）

四节点各加一个 MCP server 条目（**以下是草案，以各客户端 MCP 文档为准**）：

| 节点 | 配置位置 | 草案 |
|---|---|---|
| Claude Code | `claude mcp add` 或项目 `.mcp.json` | `{"command":"<python>","args":["-m","broker.server"]}` |
| Codex | `~/.codex/config.toml` 的 `[mcp_servers]` | 同上 |
| DSH | `~/.dsh/cordis.patch.yml` 的 MCP 注入点 | 同上 |
| Grok | `~/.grok/config.toml` | 需先确认它是否支持本地 MCP stdio |

## 七、权限与边界

- 只读 `registry/`；不读对话、不读密钥、不写用户目录。
- 无网络。
- 输出只含 skill 元数据，不含用户内容。
- 接入前先只在一个节点试；失败就删该节点的 MCP 条目，不影响 skill。

## 八、原型验证结果（2026-11-30）

| 命令 | 结果 |
|---|---|
| `status` | 189 已装 / 1 坏件 / 53 漂移 / 67 候选（最低 1049★） |
| `search 写论文` | 第 1 是 `academic-write`（论文写作），第 2/3 是润色/PPT |
| `search 文献综述` | 第 1 是 `academic-search`，第 2 是 `nature-literature-pipeline` |
| `overlap mattpocock/skills` | NEW（样例 4/39，本机 0 个） |
| `overlap obsidianmd/obsidian-skills` | DUPLICATE（7/7 已装） |
| `plan 做一次文献综述并写成论文` | 6 步 R2 链，附 5 个交接字段 |

## 九、已知不足

- 候选仓库只存了最多 10 个样例 skill，`overlap` 对超大仓库是抽样判断（输出已标“样例 N/M”）。
- `plan_task` 的链是预置模板，未按任务细化；复杂任务需要二次确认。
- 排序未做离线评测集；中文匹配靠规则，长尾词可能弱。
- 未实现 MCP 层；四节点接入未验证。


## 十、DSH 接入记录（2026-11-30）

- 配置：`~\.dsh\cordis.patch.yml` 追加 `capability-broker-mcp`（stdio，`-B` 启动 `broker\server.py`）。
- 备份：`~\.dsh\archive\cordis.patch.yml.bak-20261130-0344`。
- 加载证据：本会话工具列表出现 `mcp__capability-broker__search_capability / check_overlap / plan_task / registry_status`，`registry_status` 返回 189/67/53 与本地一致。
- **发现的缺陷**：Windows 下 stdio 默认 cp936，中文输入被错误解码、中文输出乱码。已在 `server.py` 启动处 `reconfigure(encoding="utf-8")`；独立 UTF-8 客户端测试通过（`写论文` → `academic-write`）。
- **待生效**：旧进程仍运行旧代码，需重启会话/GUI 才会加载修复；重启后用 `search_capability("写论文")` 验收。
- 回滚：删除该 `- insert:` 块，或恢复上述备份。
