# 消歧清单（2026-11-30）

> 同圈内描述重叠系数 ≥0.38 的前 20 对。只给改法，未改任何 SKILL.md。

| # | 圈 | A | B | 重叠 | 建议 |
|---|---|---|---|---|---|
| 1 | R4 | `officecli-pptx` | `pptx` | 1.00 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 2 | R4 | `officecli-docx` | `officecli-pptx` | 0.77 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 3 | R4 | `officecli-pptx` | `officecli-xlsx` | 0.73 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 4 | R4 | `officecli-docx` | `pptx` | 0.71 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 5 | R4 | `officecli-xlsx` | `pptx` | 0.67 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 6 | R4 | `officecli-docx` | `officecli-xlsx` | 0.67 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 7 | R6 | `json-canvas` | `obsidian-bases` | 0.47 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 8 | R0 | `skill-creator` | `writing-skills` | 0.45 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 9 | R5 | `specifying-mbd-algorithms` | `specifying-plant-models` | 0.43 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 10 | R1 | `cloudflare-deploy` | `netlify-deploy` | 0.43 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 11 | R6 | `obsidian-bases` | `obsidian-markdown` | 0.42 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 12 | R1 | `cloudflare-deploy` | `render-deploy` | 0.41 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 13 | R7 | `nocobase` | `yao-engine` | 0.40 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 14 | R1 | `gh-fix-ci` | `yeet` | 0.39 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 15 | R1 | `gh-address-comments` | `yeet` | 0.39 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |
| 16 | R6 | `json-canvas` | `obsidian-markdown` | 0.38 | 二选一保留；或给 A 加“用于…”，B 加“不用于…” |

## 改法

1. 先定主用：同圈同功能只留一个主入口，另一个标“替代/仅当…”。
2. 描述里加互斥句：`Use when …` / `Do NOT use for …`，把对方的触发词写进反例。
3. 改完用 broker `check_overlap` 复测，目标是把重叠系数压到 0.25 以下。
4. 一次只改 5 对，改完观察一周再继续。