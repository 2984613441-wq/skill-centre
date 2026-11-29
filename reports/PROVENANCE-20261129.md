# 上游溯源报告（2026-11-29）

## 一、总量

| 指标 | 值 |
|---|---|
| Skill 总数（5 根并集） | 189 |
| 有 GitHub 上游 | 135 |
| 有许可证信息 | 138 |
| 上游仓库/商铺 | 33 |
| 正文漂移（多副本不一致） | 53 |
| frontmatter 损坏 | 1 |

置信度分布：CITED=17、INFERRED=39、LOCAL=49、MARKETPLACE=5、REPO_LISTED=76、VERIFIED_LOCAL=3

## 二、上游仓库 / 商铺

| 上游 | 许可证 | 技能数 | 提交 | 置信 |
|---|---|---|---|---|
| [openai/skills](https://github.com/openai/skills) | UNVERIFIED | 28 | — | ✅ |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | MIT | 20 | 6f1a94459fc5 | ✅ |
| [matlab/simulink-agentic-toolkit](https://github.com/matlab/simulink-agentic-toolkit) | MathWorks BSD-3-Clause | 17 | — | 🟡 |
| [jihe520/MathModelAgent](https://github.com/jihe520/MathModelAgent) | UNVERIFIED | 14 | — | 🟡 |
| [obra/superpowers](https://github.com/obra/superpowers) | MIT | 10 | 6fd450765978 | ✅ |
| [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) | UNVERIFIED | 9 | — | 🔗 |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT | 6 | — | ✅ |
| [anthropics/skills](https://github.com/anthropics/skills) | mixed: document skills Proprietary; rest Apache-2.0 | 5 | — | ✅ |
| [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | MIT | 5 | c4728b3e751e | ✅ |
| [SkillHub (skillhub.cn)](https://www.skillhub.cn) | GPL-3.0-or-later | 2 | — | 🏪 |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | UNVERIFIED | 2 | — | 🟡 |
| [521xueweihan/GitHub520](https://github.com/521xueweihan/GitHub520) | — | 1 | 898a0a160afe | ✅ |
| [Max-Null/dsh-genui](https://github.com/Max-Null/dsh-genui) | UNVERIFIED | 1 | — | ✅ |
| [MiniMaxAI/minimax-docx](https://github.com/MiniMaxAI/minimax-docx) | MIT | 1 | — | 🟡 |
| [Molunerfinn/PicGo](https://github.com/Molunerfinn/PicGo) | UNVERIFIED | 1 | — | 🟡 |
| [MustaphaSteph/agent-bus](https://github.com/MustaphaSteph/agent-bus) | UNVERIFIED | 1 | — | 🔗 |
| [Tencent CodeBuddy skill store](https://codebuddy.ai) | — | 1 | — | 🏪 |
| [Tencent WorkBuddy/CodeBuddy skill store](https://codebuddy.ai) | — | 1 | — | 🏪 |
| [Tencent/WeChatReading](https://github.com/Tencent/WeChatReading) | UNVERIFIED | 1 | — | ✅ |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 | 1 | — | 🟡 |
| [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | UNVERIFIED | 1 | — | 🔗 |
| [liustack/modlens](https://github.com/liustack/modlens) | UNVERIFIED | 1 | — | 🟡 |
| [microsoft/markitdown](https://github.com/microsoft/markitdown) | MIT | 1 | — | 🔗 |
| [mishanefedov/skill-issue](https://github.com/mishanefedov/skill-issue) | UNVERIFIED | 1 | — | 🔗 |
| [morluto/rea](https://github.com/morluto/rea) | UNVERIFIED | 1 | — | 🔗 |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | UNVERIFIED | 1 | — | 🔗 |
| [nocobase/nocobase](https://github.com/nocobase/nocobase) | UNVERIFIED | 1 | — | 🟡 |
| [npm @openviking/cli](https://www.npmjs.com/package/@openviking/cli) | — | 1 | — | 🏪 |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) | UNVERIFIED | 1 | — | ✅ |
| [simonlin1212/a-stock-data](https://github.com/simonlin1212/a-stock-data) | UNVERIFIED | 1 | — | 🔗 |
| [snarktank/ralph](https://github.com/snarktank/ralph) | MIT | 1 | 6c53cb0b831e | ✅ |
| [titanwings/distilly](https://github.com/titanwings/distilly) | UNVERIFIED | 1 | — | 🔗 |
| [yaoapp/yao](https://github.com/yaoapp/yao) | UNVERIFIED | 1 | — | 🟡 |

## 三、正文漂移（同一 Skill 在不同根目录内容不同）

共 53 个。处理建议：先定“规范副本”（canonical_root 字段），其余根目录改为 junction 或按发布清单同步。

```
ai-kingdom                             canonical=agents   agents:580e4024  claude:c1e4d085  ccswitch:580e4024  dsh:580e4024  codex:580e4024
docx                                   canonical=agents   agents:671ae885  claude:cfbabd72  ccswitch:cfbabd72  dsh:cfbabd72  codex:cfbabd72
officecli-docx                         canonical=agents   agents:c8f04f2c  claude:c8f04f2c  ccswitch:1da56ed5  dsh:1da56ed5  codex:1da56ed5
officecli-pptx                         canonical=agents   agents:ef64528a  claude:ef64528a  ccswitch:0d531927  dsh:0d531927  codex:0d531927
officecli-xlsx                         canonical=agents   agents:2acfca80  claude:2acfca80  ccswitch:5cd79d2c  dsh:5cd79d2c  codex:5cd79d2c
pptx                                   canonical=agents   agents:e5b0df91  claude:598c981d  ccswitch:e5b0df91  dsh:e5b0df91  codex:e5b0df91
pre-work-alignment                     canonical=agents   agents:df242474  claude:d1ab9cce  dsh:df242474  codex:df242474
skill-creator                          canonical=agents   agents:9beced25  claude:981ffa51  ccswitch:9beced25  dsh:9beced25  codex:9beced25
workflow-guidance                      canonical=agents   agents:4e1d68ba  claude:4d1d1628  ccswitch:4d1d1628  dsh:4d1d1628  codex:4d1d1628
aihot                                  canonical=agents   agents:193ca82e  claude:50859a57  ccswitch:50859a57  dsh:50859a57  codex:50859a57
cangjie-skill                          canonical=agents   agents:ce2d11f4  claude:bd2be126  ccswitch:bd2be126  dsh:bd2be126  codex:bd2be126
json-canvas                            canonical=agents   agents:97d1ae07  claude:4db4e69e  ccswitch:97d1ae07  dsh:97d1ae07  codex:97d1ae07
khazix-writer                          canonical=agents   agents:f353364f  claude:081bfbf5  ccswitch:081bfbf5  dsh:081bfbf5  codex:081bfbf5
obsidian-bases                         canonical=agents   agents:c0037f20  claude:7a1659e2  ccswitch:c0037f20  dsh:c0037f20  codex:c0037f20
obsidian-cli                           canonical=agents   agents:b54257cd  claude:28f66289  ccswitch:b54257cd  dsh:b54257cd  codex:b54257cd
obsidian-markdown                      canonical=agents   agents:7ad72e1f  claude:f1c4ff52  ccswitch:7ad72e1f  dsh:7ad72e1f  codex:7ad72e1f
weread-skills                          canonical=agents   agents:3890f668  claude:3890f668  ccswitch:fad2f2c8  dsh:fad2f2c8  codex:fad2f2c8
2analysis-modeling                     canonical=agents   agents:ab08d99e  claude:93a2eb5b  ccswitch:b61a0174  dsh:b61a0174  codex:b61a0174
3coding-visual                         canonical=agents   agents:66b62f7b  claude:0c789199  ccswitch:4cac79b6  dsh:4cac79b6  codex:4cac79b6
4drawio                                canonical=agents   agents:6e9beb4c  claude:c5f17c46  ccswitch:ff0a2033  dsh:ff0a2033  codex:ff0a2033
5writing                               canonical=agents   agents:a99be2f0  claude:ca6d25ad  ccswitch:1526d29c  dsh:1526d29c  codex:1526d29c
6verity                                canonical=agents   agents:fe01b12e  claude:01c23df7  ccswitch:fe01b12e  dsh:fe01b12e  codex:fe01b12e
math-modeling-algorithms               canonical=agents   agents:8658f7db  claude:c65406c9  ccswitch:8658f7db  dsh:8658f7db  codex:8658f7db
math-modeling-code-library             canonical=agents   agents:25d46120  claude:26c6efa7  ccswitch:26c6efa7  dsh:26c6efa7  codex:26c6efa7
nature-downloader                      canonical=agents   agents:1aa01dd3  claude:d57f02ec  ccswitch:d57f02ec  dsh:d57f02ec  codex:d57f02ec
paper-spine                            canonical=agents   agents:357d6008  claude:9a966bdc  ccswitch:9a966bdc  dsh:9a966bdc  codex:9a966bdc
finishing-a-development-branch         canonical=agents   agents:06023929  claude:4b77a4bf  ccswitch:5c8d4b59  dsh:5c8d4b59  codex:5c8d4b59
systematic-debugging                   canonical=agents   agents:101f0f60  claude:f9447517  ccswitch:4999cb85  dsh:4999cb85  codex:4999cb85
test-driven-development                canonical=agents   agents:8720741a  claude:3d67551c  ccswitch:7dee67b4  dsh:7dee67b4  codex:7dee67b4
using-git-worktrees                    canonical=agents   agents:956505dc  claude:76016288  ccswitch:085a45ee  dsh:085a45ee  codex:085a45ee
adaptive-dispatch                      canonical=claude   agents:d828f136  claude:8769f6f5  ccswitch:8769f6f5  dsh:8769f6f5  codex:8769f6f5
agent-bus                              canonical=agents   agents:aaad16a9  claude:22660760  ccswitch:22660760  dsh:22660760  codex:22660760
capability-dispatch                    canonical=claude   agents:f32a1755  claude:18b9a0f8  ccswitch:18b9a0f8  dsh:18b9a0f8  codex:18b9a0f8
deep-reflect                           canonical=agents   agents:509ef41c  claude:183e9e5a  ccswitch:183e9e5a  dsh:183e9e5a  codex:183e9e5a
drawio                                 canonical=agents   agents:6cf2d69f  claude:c6ac0069  ccswitch:c6ac0069  dsh:c6ac0069  codex:c6ac0069
experience-capture                     canonical=claude   agents:31addf2c  claude:9a030efa  ccswitch:9a030efa  dsh:9a030efa  codex:9a030efa
experience-retrieve                    canonical=claude   agents:d0d0120f  claude:22791968  ccswitch:22791968  dsh:22791968  codex:22791968
hv-analysis                            canonical=agents   agents:85b40989  claude:898f21b1  ccswitch:898f21b1  dsh:898f21b1  codex:898f21b1
morph-ppt                              canonical=agents   agents:49827e9c  claude:49827e9c  ccswitch:0d7e196f  dsh:0d7e196f  codex:0d7e196f
morph-ppt-3d                           canonical=agents   agents:1b5e2c79  claude:1b5e2c79  ccswitch:951080c1  dsh:951080c1  codex:951080c1
neat-freak                             canonical=agents   agents:4460e737  claude:dfa7ba12  ccswitch:dfa7ba12  dsh:dfa7ba12  codex:dfa7ba12
officecli-academic-paper               canonical=agents   agents:2f0b380f  claude:2f0b380f  ccswitch:573292e0  dsh:573292e0  codex:573292e0
officecli-data-dashboard               canonical=agents   agents:4fd30ddf  claude:4fd30ddf  ccswitch:38cf745b  dsh:38cf745b  codex:38cf745b
officecli-financial-model              canonical=agents   agents:40a9e770  claude:40a9e770  ccswitch:65280bce  dsh:65280bce  codex:65280bce
officecli-pitch-deck                   canonical=agents   agents:3563ff49  claude:3563ff49  ccswitch:6b59efdc  dsh:6b59efdc  codex:6b59efdc
officecli-word-form                    canonical=agents   agents:1663f0cc  claude:1663f0cc  ccswitch:428eef19  dsh:428eef19  codex:428eef19
proposal-discussion                    canonical=claude   agents:8dd21b87  claude:763e58a6  ccswitch:763e58a6  dsh:763e58a6  codex:763e58a6
skill-comply                           canonical=agents   agents:6c59890e  claude:362a3f09  ccswitch:362a3f09  dsh:362a3f09  codex:362a3f09
skill-issue                            canonical=agents   agents:0f54e216  claude:73143804  ccswitch:73143804  dsh:73143804  codex:73143804
skill-optimizer                        canonical=agents   agents:67572c96  claude:cb6d5ca2  ccswitch:cb6d5ca2  dsh:cb6d5ca2  codex:cb6d5ca2
skill-router                           canonical=agents   agents:9341f618  claude:cc07fde8  ccswitch:f0dd4ed6  dsh:f0dd4ed6  codex:f0dd4ed6
skill-security-audit                   canonical=agents   agents:0d6669a7  claude:4af5ef4d  ccswitch:4af5ef4d  dsh:4af5ef4d  codex:4af5ef4d
writing-skills                         canonical=agents   agents:23a5e151  claude:e21096cf  ccswitch:be19b6b8  dsh:be19b6b8  codex:be19b6b8
```

## 四、frontmatter 损坏（会静默从可选列表消失）

- `ima-skills`：canonical=agents，缺 name

注：这些条目在 `.agents` 副本里缺 frontmatter，但其他根目录有合法副本；需要以合法副本为准回填。

## 五、本机自建 / 无上游

共 49 个，未找到可复核上游。若其中有外部来源，请在 `registry/overrides.json` 的 `groups` 补一条并重跑脚本。

`4-role-dev-pipeline`、`_references`、`adaptive-dispatch`、`ai-collab-v2`、`ai-kingdom`、`ai-workbench-entry`、`aihot`、`ascetic-breaker`、`cangjie-skill`、`capability-dispatch`、`decision-clarity`、`deep-reflect`、`design-and-plan`、`drawio`、`dsh-plugin-install`、`experience-capture`、`experience-retrieve`、`filing-bug-reports`、`find-skills`、`four-node-handoff`、`hv-analysis`、`ima-skills`、`interrogative-learning`、`khazix-writer`、`knap`、`morph-ppt`、`morph-ppt-3d`、`nature-proposal-writer`、`neat-freak`、`paper-spine`、`pdf-image-text-extractor`、`ppt-fast-delivery`、`pre-work-alignment`、`project-conversation`、`proposal-discussion`、`ros-shoot-race-method`、`skill-comply`、`skill-list-docx`、`skill-optimizer`、`skill-router`、`skill-security-audit`、`skill-selection`、`source-command-menu`、`special-language-weak`、`trae-learning-prompts`、`user-speaking-style`、`workflow-guidance`、`xiaoe-entitlement-query`、`zhengxi-views`

## 六、方法与限制

- 数据源：5 个 Skill 根目录实扫；`.claude/skill-sources.json`；`.agents/.skill-lock.json`；`.claude/skill-cache/*`（5 个 git clone，含 remote/commit）；`.agents/marketplaces/ponytail`；`.claude/plugins/plugin-directory-cache-v2.json`（3784 条插件记录）；`cc-switch.db` 的 `skills`/`skill_repos` 表；GitHub API 目录列表；公开网页检索。
- 包级哈希 = SKILL.md 的 SHA-256；文件数/字节数按整包统计。junction 会被跟随，所以 `.dsh`/`.codex` 的哈希通常等于其目标。
- 置信度是“证据等级”，不是“正确率”：`REPO_LISTED` 只证明上游仓库有同名目录，不证明本地副本与上游同版本；`INFERRED` 可能错，需抽查。
- 未读 SKILL.md 正文全文，只取 frontmatter + URL；因此“正文自称”可能漏。许可证只读仓库/LISENSE 首行或 frontmatter，未做法务级核对。
- 未联网校验每一个仓库的可达性、分支、最新 commit；`commit` 仅对本地 clone 有效。
