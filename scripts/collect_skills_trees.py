#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""For selected high-star repos, list every SKILL.md path via git tree (GET)."""
import json, subprocess, sys

REPOS = [
    "mattpocock/skills", "vercel-labs/agent-skills", "affaan-m/ECC", "addyosmani/agent-skills",
    "wshobson/agents", "alirezarezvani/claude-skills", "nextlevelbuilder/ui-ux-pro-max-skill",
    "Leonxlnx/taste-skill", "pbakaus/impeccable", "nexu-io/open-design", "tt-a1i/archify",
    "Nutlope/hallmark", "heydamir/unslop", "google-labs-code/stitch-skills", "kaankiziltug/logo-design-skill",
    "alchaincyf/huashu-design", "ConardLi/garden-skills", "coreyhaines31/marketingskills",
    "AgriciDaniel/claude-seo", "Ryze-AI-Adgent/open-seo-mcp-skills", "AgriciDaniel/claude-ads",
    "irinabuht12-oss/marketing-skills", "ScrapeCreators/social-media-research-skills",
    "Jakeschincariol/instagram-agent-skill", "zenstory-ai/oh-story-claudecode", "blader/humanizer",
    "Imbad0202/academic-research-skills", "K-Dense-AI/scientific-agent-skills",
    "Master-cai/Research-Paper-Writing-Skills", "Orchestra-Research/AI-Research-SKILLs",
    "wanshuiyin/Auto-claude-code-research-in-sleep", "mukul975/Anthropic-Cybersecurity-Skills",
    "zhaoxuya520/reverse-skill", "SnailSploit/Claude-Red", "NVIDIA/SkillSpector",
    "Donchitos/Claude-Code-Game-Studios", "heygen-com/hyperframes", "OpenMontageInc/OpenMontage",
    "Vincentwei1021/video-shotcraft", "kajisho5/ffmpeg-skill", "kaomei/stickman-video-director",
    "rehan-remade/universal-modder", "JuliusBrussee/caveman", "ayghri/i-have-adhd",
    "thedotmack/claude-mem", "mksglu/context-mode", "Egonex-AI/Understand-Anything",
    "Graphify-Labs/graphify", "AgriciDaniel/claude-obsidian", "obsidianmd/obsidian-skills",
    "JimLiu/baoyu-skills", "LinklyAI/best-skills", "ComposioHQ/awesome-claude-skills",
]

def gh(args):
    p = subprocess.run(["gh", "api", "--method", "GET"] + args, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode != 0:
        return None
    return p.stdout

out = {}
for r in REPOS:
    meta = gh(["repos/" + r, "--jq", "{default_branch,stargazers_count,license:.license.spdx_id}"])
    if not meta:
        out[r] = {"error": "meta"}
        continue
    m = json.loads(meta)
    branch = m.get("default_branch") or "main"
    tree = gh(["repos/%s/git/trees/%s" % (r, branch), "-f", "recursive=1",
               "--jq", '[.tree[] | select(.path | endswith("SKILL.md")) | .path]'])
    paths = []
    if tree:
        try:
            paths = json.loads(tree)
        except Exception:
            paths = []
    out[r] = {"stars": m.get("stargazers_count"), "license": m.get("license"), "branch": branch,
              "skill_count": len(paths), "paths": paths[:40]}
    print("%-52s %5s skills" % (r, len(paths)), file=sys.stderr)

json.dump(out, open(r"E:\deepseek-harness\_probe\highstar-skills.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("done", len(out), file=sys.stderr)
