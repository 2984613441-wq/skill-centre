#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""For a user-supplied repo list: count SKILL.md, then check which are installed on disk."""
import json, os, subprocess, sys

REPOS = [
    "tt-a1i/archify", "tw93/Mole", "JuliusBrussee/caveman", "ayghri/i-have-adhd",
    "NVIDIA/SkillSpector", "mattpocock/skills", "addyosmani/agent-skills", "affaan-m/ECC",
    "alirezarezvani/claude-skills", "mukul975/Anthropic-Cybersecurity-Skills",
    "zhaoxuya520/reverse-skill", "SnailSploit/Claude-Red", "blader/humanizer",
    "GarethManning/education-agent-skills", "Leonxlnx/taste-skill", "heydamir/unslop",
    "google-labs-code/stitch-skills", "kaankiziltug/logo-design-skill",
    "vercel-labs/agent-skills", "Imbad0202/academic-research-skills",
    "K-Dense-AI/scientific-agent-skills", "Graphify-Labs/graphify", "thedotmack/claude-mem",
    "Egonex-AI/Understand-Anything",
]
ROOTS = {
    "agents": r"~\.agents\skills",
    "claude": r"~\.claude\skills",
    "ccswitch": r"~\.cc-switch\skills",
    "dsh": r"~\.dsh\skills",
    "codex": r"~\.codex\skills",
}
have = {}
for k, v in ROOTS.items():
    have[k] = {d.lower(): d for d in os.listdir(v) if os.path.isdir(os.path.join(v, d))}

def gh(args):
    p = subprocess.run(["gh", "api", "--method", "GET"] + args, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return p.stdout if p.returncode == 0 else None

out = {}
for r in REPOS:
    meta = gh(["repos/" + r, "--jq", "{d:.default_branch}"])
    if not meta:
        out[r] = {"error": "repo"}
        continue
    br = json.loads(meta).get("d") or "main"
    tree = gh(["repos/%s/git/trees/%s" % (r, br), "-f", "recursive=1",
               "--jq", '[.tree[]|select(.path|endswith("SKILL.md"))|.path]'])
    paths = json.loads(tree) if tree else []
    names = []
    for p in paths:
        parts = p.split("/")
        if len(parts) >= 2:
            nm = parts[-2]
        else:
            nm = r.split("/")[1]
        if nm and nm not in names:
            names.append(nm)
    present = []
    for n in names:
        for k, m in have.items():
            if n.lower() in m:
                present.append((n, k, m[n.lower()]))
                break
    out[r] = {"skills": len(names), "names": names[:12], "installed": len(present), "hits": present[:6]}
    print("%-46s skills=%4d installed=%3d %s" % (r, len(names), len(present),
          " ".join("%s@%s" % (a, b) for a, b, _ in present[:5])), file=sys.stderr)

json.dump(out, open(r"E:\deepseek-harness\_probe\user-repos-check.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("done", len(out), file=sys.stderr)
