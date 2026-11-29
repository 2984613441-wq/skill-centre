# 维护手册

> 这个库是「注册表 + 生成脚本」，不是 Skill 副本。改映射只改 `registry/overrides.json`，其余全部重生成。

## 0. 路径

- 库根：`E:\deepseek-harness\skill-library`
- Skill 根（只读扫描）：`~\.agents\skills`、`.claude\skills`、`.cc-switch\skills`、`.dsh\skills`、`.codex\skills`
- 桌面资料库（只读输入）：`~\Desktop\AI协作资料库`
- Python：`~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`

## 1. 重生成（改完任何输入后）

```powershell
$py = '~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py 'E:\deepseek-harness\skill-library\scripts\build_registry.py'
& $py 'E:\deepseek-harness\skill-library\scripts\build_index.py'
& $py 'E:\deepseek-harness\skill-library\scripts\build_rings.py'
```

产物：`registry/skills.json`、`sources.json`、`skills.csv`、`stats.json`、`index/SKILL-INDEX-CN.md`、`index/CAPABILITY-RINGS.md`、`reports/PROVENANCE-*.md`。

## 2. 给一个 Skill 补上游（最常见）

1. 在 `registry/overrides.json` 的 `groups` 里找到或新增一条：

```json
{"repo": "owner/repo", "confidence": "REPO_LISTED", "basis": "证据一句话（哪个页面/哪次安装/哪行正文）",
 "path": "skills/<id>", "ids": ["skill-id"]}
```

2. 若这个仓库第一次出现，在 `repos` 里补：

```json
"owner/repo": {"url": "https://github.com/owner/repo", "license": "MIT",
               "license_basis": "LICENSE 首行", "basis": "怎么找到的"}
```

3. 跑第 1 节三条命令；确认 `registry/stats.json` 的 `by_confidence` 变化符合预期。

**置信度怎么选**

| 值 | 什么时候用 |
|---|---|
| `VERIFIED_LOCAL` | 有安装锁、用户维护映射、或本地 git clone 能直接证明 |
| `REPO_LISTED` | 上游仓库目录里能看到同名 skill（不一定同版本） |
| `CITED` | skill 正文自己写了仓库地址 |
| `INFERRED` | 按作者、系列、商铺、npm 包推断，没有直接目录证据 |
| `LOCAL` | 找不到可复核上游；放进 `local` 数组，不要塞进 `groups` |

> 不要把“猜的”写成 `REPO_LISTED`。宁可 `INFERRED` + 一句 `basis`。

## 3. 从上游更新一个包（例如 nature-skills）

```powershell
git -C ~\.claude\skill-cache\yuan-nature pull --ff-only
git -C ~\.claude\skill-cache\yuan-nature log -1 --oneline
```

然后对照 `registry/skills.json` 里该仓库成员的 `roots.*.sha256`，决定哪些本地副本要更新。发布流程沿用桌面资料库 `30-Skill/20-发布/README.md`：**先备份到 `90-归档/发布-<日期>/`，再复制，再回读哈希**。

## 4. 处理漂移（53 个）

1. 看 `reports/PROVENANCE-20261129.md` 第三节，确认每个 Skill 的 `canonical_root`。
2. 选规范副本：优先 `.agents`（合法 frontmatter 时），否则 `.claude`。
3. 其他根目录改为 junction（Windows 下 `New-Item -ItemType Junction`），或按发布清单复制。
4. 重跑脚本，确认该 Skill `drift` 变为 `identical`。

**不要**直接删 `90-归档` 或 `.cc-switch` 里的旧副本，先把备份路径写进发布记录。

## 5. 修 frontmatter

`registry/skills.json` 里 `broken: true` 的条目（当前只有 `ima-skills`）会静默从模型可选列表消失：

- 检查 `.agents/skills/<id>/SKILL.md` 首行是否为 `---`，`name` / `description` 是否为单行合法 YAML；
- 以 `.claude` 下合法副本为模板回填；
- 重跑脚本，`stats.json.broken` 应为空。

已知 5 个 Skill（`adaptive-dispatch`、`capability-dispatch`、`experience-capture`、`experience-retrieve`、`proposal-discussion`）在 `.agents` 副本缺 frontmatter，但 `.claude` 副本合法，所以不是 broken，而是漂移——若要 DSH 侧可用，需要把 `.agents` 副本补回 frontmatter。

## 6. 发布到桌面资料库（需用户批准）

本库目前只在 `E:\deepseek-harness` 内。要进资料库：

1. 目标：`~\Desktop\AI协作资料库\30-Skill\` 下新增 `40-注册表\`（或按用户指定位置）。
2. 复制：`registry/`、`index/`、`reports/`、`scripts/`、`README.md`、`docs/`。
3. 在资料库 `00-总览/03-变更记录.md` 记一条：版本、来源、证据。
4. 回滚：删除新增目录即可，资料库原有文件不动。

> 沙箱默认只允许写 `E:\deepseek-harness`；写资料库需要一次显式批准。

## 7. 周期检查（建议每周）

```powershell
$py = '~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py 'E:\deepseek-harness\skill-library\scripts\build_registry.py'
Get-Content 'E:\deepseek-harness\skill-library\registry\stats.json'
```

看三个数：`broken` 是否增加、`drift` 是否减少、`LOCAL` 是否被误标。新增 Skill 后先跑一次，再决定是否补映射。
