# Skill 库（上游可溯源 + 能力圈扩展版）

两个用途：

1. **查**：本机 189 个 Skill 分别来自哪个仓库、什么许可证、各副本是否一致。
2. **扩**：只收 **≥1000★** 的高星候选（67 个仓库，最低 1049★），指出每个圈缺什么、先装什么、圈与圈怎么互相喂。低星仓库已剔除并留档。

数据来源：桌面资料库 `~\Desktop\AI协作资料库`（索引/漂移/发布清单）+ 本机 5 个 Skill 根目录实扫 + GitHub API 核对。资料库本身只读。

## 一分钟上手

| 你想 | 打开 |
|---|---|
| 看「有哪些能力圈、圈间怎么影响、下一步装什么」 | [`index/CAPABILITY-RINGS.md`](index/CAPABILITY-RINGS.md) |
| 按中文名/任务找已装 Skill | [`index/SKILL-INDEX-CN.md`](index/SKILL-INDEX-CN.md) |
| 看某个 Skill 的上游/许可证/漂移 | [`registry/skills.json`](registry/skills.json) 或 [`skills.csv`](registry/skills.csv) |
| 看候选仓库清单（未安装） | [`registry/candidates.json`](registry/candidates.json) |
| 看漂移、坏件、无上游 | [`reports/PROVENANCE-20261129.md`](reports/PROVENANCE-20261129.md) |
| 改映射/加新仓库 | [`registry/overrides.json`](registry/overrides.json)、[`registry/new-sources.json`](registry/new-sources.json) + [`docs/MAINTENANCE.md`](docs/MAINTENANCE.md) |

## 当前数字（2026-11-29）

| 指标 | 值 |
|---|---|
| 已装 Skill（5 根并集） | 189 |
| 找到 GitHub 上游 | 135 |
| 上游仓库 / 商铺 | 33 |
| **能力圈** | **20**（8 个原有 + 12 个新增/细分） |
| **候选上游（≥1000★、未安装）** | **67 个仓库**（S≥50k 22 个 / A≥10k 24 个 / B≥1k 21 个） |
| 正文漂移（多副本不一致） | 53 |
| frontmatter 损坏 | 1（`ima-skills`） |

## 能力圈一览

| 层 | 圈 |
|---|---|
| 内核 | R0 协作治理 · R1 软件工程交付 |
| 专业生产 | R2 学术研究 · R3 数模竞赛 · R4 办公文档 · R5 仿真 · R8 数据分析 BI · R9 投资金融 · R13 设计前端 · R14 硬件嵌入式 · R16 法律合规 |
| 增长 | R10 内容增长 · R11 电商运营 · R12 教育学习 · R18 职业 HR · R19 产品项目 |
| 生活/平台 | R6 知识管理 · R7 平台自动化 · R15 创意多媒体 · R17 医疗健康 |

两条主规律：

- **R0 是闸门**：任何圈开工前 `pre-work-alignment`/`design-and-plan`，收尾 `experience-capture`+`neat-freak`。
- **R16/R17 是刹车**：法律/医疗只做初筛与整理，不出专业结论。

跨圈主链见 [`index/CAPABILITY-RINGS.md`](index/CAPABILITY-RINGS.md) 的「圈与圈怎么相互影响」与「四条跨圈主链」。

## 目录

```
skill-library/
  README.md
  index/
    CAPABILITY-RINGS.md     20 圈：现有/缺口/候选/影响/扩展路线
    SKILL-INDEX-CN.md       189 个已装 Skill 的中文索引
  registry/
    skills.json             已装 Skill 全量（哈希/漂移/上游/许可证/证据）
    sources.json            已装 Skill 的上游聚合
    skills.csv              扁表
    candidates.json         67 个高星候选（未安装）
    new-sources.json        高星候选的唯一手改入口
    rejected-low-star.json  因星低被剔除的仓库（审计用）
    overrides.json          已装 Skill 的人工映射
    stats.json
  reports/PROVENANCE-20261129.md
  scripts/
    build_registry.py       扫盘 + 匹配已装 Skill
    build_index.py          中文索引 + 溯源报告
    build_capability_map.py 20 圈 + 影响矩阵 + 扩展路线
  docs/MAINTENANCE.md
```

## 证据与限制

- 已装 Skill 的上游分五档：`VERIFIED_LOCAL`（安装锁/克隆）、`REPO_LISTED`（上游有同名目录）、`CITED`（正文自称）、`INFERRED`（作者/系列/商铺推断）、`LOCAL`（无上游记录）。
- 候选仓库的 ★ / 许可证来自 GitHub API（2026-11-29）；`—` 表示没有 license 文件（默认保留所有权利，只能本地自用）。
- 候选门槛 **≥1000★**；67 个候选合计可数到 11,211 个 SKILL.md（含嵌套/重复，不是唯一技能数）。因星低被剔除的 23 个仓库在 `registry/rejected-low-star.json`。
- 硬件嵌入式（R14）本轮没有找到 ≥1000★ 且含 SKILL.md 的仓库，保持空缺，不用低星凑数。
- 没读每个 `SKILL.md` 全文；许可证未做法务核对；53 个漂移未定版。
- 候选只是候选：**未安装、未审计、未试用**。

## 再生成

```powershell
$py = '~\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $py 'E:\deepseek-harness\skill-library\scripts\build_registry.py'
& $py 'E:\deepseek-harness\skill-library\scripts\build_index.py'
& $py 'E:\deepseek-harness\skill-library\scripts\build_capability_map.py'
```


