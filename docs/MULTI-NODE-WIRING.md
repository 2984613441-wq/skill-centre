# 多节点接入：让四个 AI 都用到同一个 Skill 库

> 2026-11-29 实读结果。只描述现状与接线方案；未改任何节点目录。

## 一、现状（实测）

| 根目录 | 含 SKILL.md 的一级目录 | 性质 | 谁在用 |
|---|---|---|---|
| `~\.cc-switch\skills` | 162 | **唯一安装源**（CC Switch 应用管理） | Codex、DSH 的 junction 目标 |
| `~\.agents\skills` | 187 | 共享库（人工/发布维护） | Claude（3 个托管包）、DSH 部分 |
| `~\.claude\skills` | 188 | Claude 入口，含指向 `.agents` 的 junction | Claude |
| `~\.codex\skills` | 186 | Codex 入口，210 个 junction → `.cc-switch` | Codex |
| `~\.dsh\skills` | 187 | DSH 入口，170 个 junction → `.cc-switch` / `.agents` | DSH |
| `~\.grok\skills` | **0** | Grok 入口为空 | **Grok 看不到共享库** |

Grok 的 `~\.grok\config.toml` 里：

```toml
[skills]
paths = ["C:\\Users\\29845\\.codex\\skills\\.system"]
```

也就是说 Grok 只加载 Codex 的内置 `.system` 技能，**没有**指向 `.agents` 或 `.cc-switch`。这是“所有 AI 都用”最大的断点。

桌面资料库的托管模型：`30-Skill\10-原件` 编辑 → 发布到 `.agents\skills` → 各节点 junction。目前只托管 3 个包（using-skills / project-conversation / skill-selection）。

## 二、这次的能力地图在哪，为什么其他 AI 用不到

`E:\deepseek-harness\skill-library\` 里是注册表 + 20 圈 + 67 个高星候选，但：

- 它**不在任何 Skill 根目录**，四个节点都不会扫描到；
- 它是“文档/数据”，不是可调用的 skill；
- 只有当前 DSH 会话按绝对路径读。

## 三、接线方案

### 方案 A（推荐）：做成一个共享 skill 包 + 四节点 junction

1. 新建 `~\.agents\skills\capability-map\`：
   - `SKILL.md`：告诉任何 AI「遇到找 skill / 选 skill / 扩能力圈时读本包」；
   - `registry/`：`skills.json`、`sources.json`、`candidates.json`、`rejected-low-star.json`；
   - `index/`：`CAPABILITY-RINGS.md`、`SKILL-INDEX-CN.md`。
2. 四节点接线：
   - `.claude\skills\capability-map` → junction 到 `.agents\skills\capability-map`
   - `.codex\skills\capability-map` → 同上
   - `.dsh\skills\capability-map` → 同上
   - `.grok\skills\capability-map` → 同上；并在 `.grok\config.toml` 的 `[skills] paths` 追加 `~\.agents\skills`（Grok 才会真的扫）
3. 以后更新只改 `.agents` 一处，四节点自动看到。

### 方案 B：只做数据入口，不改节点目录

把 `registry/` 复制到 `~\.ai-rules\skill-library\`，在四份入口（CLAUDE.md / codex AGENTS.md / dsh AGENTS.md / grok rules）各加一段“路径指针”。
成本：改 4 份规则、且各节点仍需实际读；不推荐。

### 方案 C：全部交给 CC Switch

把要装的高星 skill 放进 `.cc-switch\skills`，用 CC Switch 应用分发到各节点。适合第三方 skill 安装，不适合我们的自建地图（地图不是“一个技能”）。

## 四、批准清单（写操作都在沙箱外）

| 动作 | 目标 | 影响 | 回滚 |
|---|---|---|---|
| 新建 skill 包 | `.agents\skills\capability-map` | 四节点可见 | 删除该目录 |
| 建 3 个 junction | `.claude` / `.codex` / `.dsh` | 各节点多一个 skill | 删除 junction |
| 建 1 个 junction + 改配置 | `.grok\skills` + `.grok\config.toml` | Grok 首次看到共享库 | 删 junction；恢复 config 备份 |
| 装高星 skill（可选） | `.cc-switch\skills` + 各节点 junction | 各节点能力增加 | 按发布记录回滚 |

## 五、验证口径

- `FILE_EXISTS`：文件/ junction 存在（可当场验证）。
- `PROMPT_LOADED`：各节点新会话实际列出该 skill（需要分别开 Claude/Codex/DSH/Grok 会话确认）。
- `RUNTIME_ENFORCED`：不在本方案范围。

## 六、风险

- `.claude` 在本节点宪法里是“只读上游”；建 junction 属于发布动作，需要用户明确批准。
- Grok 改 `config.toml` 后需重启 Grok 会话才生效。
- 同名冲突：四节点已有同名目录时，不覆盖，先比对哈希。
- junction 断链风险：删 `.agents` 源即断，发布前先备份。
