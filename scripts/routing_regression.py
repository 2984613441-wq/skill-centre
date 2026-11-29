#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fixed routing regression: expected top-1 for representative prompts."""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BROKER = os.path.join(os.path.dirname(HERE), "broker", "capability_broker.py")
spec = importlib.util.spec_from_file_location("cb", BROKER)
cb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cb)

CASES = [
    ("帮我从头做数学建模国赛", "1start-mathmodel"),
    ("写一份论文的讨论部分", "academic-write"),
    ("生成一套幻灯片图片", "baoyu-slide-deck"),
    ("write a typst modeling paper", "5writing"),
    ("verify my modeling paper before submission", "6verity"),
    ("这题该用遗传算法还是模拟退火", "math-modeling-algorithms"),
    ("给我一份遗传算法 MATLAB 实现", "math-modeling-code-library"),
    ("compare two skills and tell me which to use", "skill-selection"),
    ("帮我把这段存进 Notion", "notion-knowledge-capture"),
    ("往 Obsidian 记一条笔记", "obsidian"),
    ("部署到 Vercel", "vercel-deploy"),
    ("查一下这个报错", "debugging-and-error-recovery"),
    ("帮我 review 一下这个 PR", "code-review"),
    ("给这篇文章配图", "baoyu-article-illustrator"),
    ("把论文做成 PPT", "academic-ppt"),
    ("做个信息图", "baoyu-infographic"),
    ("把这份 PDF 转成 Word", "pdf"),
    ("压缩这张图片", "baoyu-compress-image"),
    ("做个封面图", "baoyu-cover-image"),
    ("设计一个 logo", "design"),
    ("用 Obsidian CLI 搜一下笔记", "obsidian-cli"),
    ("在 Linear 建一个 issue", "linear"),
    ("看下 Sentry 最近的报错", "sentry"),
    ("修一下这个 PR 的 CI", "gh-fix-ci"),
    ("给这个仓库做威胁建模", "security-threat-model"),
    ("用 HyperFrames 做一个视频", "hyperframes"),
    ("在 IMA 里搜一条笔记", "ima-skills"),
    ("查一下微信读书的划线", "weread-skills"),
    ("今天 AI 圈有什么", "aihot"),
    ("OpenAI 最新文档怎么说", "openai-docs"),
]

skills, _, rings = cb.load()
fails = 0
for q, exp in CASES:
    r = cb.search(q, None, 1, skills, rings)
    got = r["results"][0]["id"] if r.get("results") else None
    ok = got == exp
    fails += 0 if ok else 1
    print(("PASS" if ok else "FAIL") + "  %-45s -> %-30s (exp %s)" % (q, got, exp))

print("\n%d/%d passed" % (len(CASES) - fails, len(CASES)))
sys.exit(1 if fails else 0)
