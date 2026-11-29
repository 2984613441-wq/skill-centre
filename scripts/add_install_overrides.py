#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Record the 2026-11-30 install batch into overrides.json (source repo -> installed ids)."""
import json, os

REG = r"E:\deepseek-harness\skill-library\registry"
ov_path = os.path.join(REG, "overrides.json")
ov = json.load(open(ov_path, encoding="utf-8"))
cands = json.load(open(os.path.join(REG, "candidates.json"), encoding="utf-8"))
if isinstance(cands, dict):
    cands = cands.get("sources", [])
by_repo = {c["repo"]: c for c in cands}

BATCH = {
    "Leonxlnx/taste-skill": ["taste-skill"],
    "Graphify-Labs/graphify": ["graphify"],
    "blader/humanizer": ["humanizer"],
    "heydamir/unslop": ["unslop"],
    "kaomei/stickman-video-director": ["directing-stickman-videos"],
    "tt-a1i/archify": ["archify", "archify-review", "archify-tuning", "simplify-codebase", "test-value", "archify-pr"],
    "Ryze-AI-Adgent/open-seo-mcp-skills": ["ai-visibility", "backlink-check", "competitor-gap", "content-brief",
                                            "keyword-research", "rank-tracking", "seo-audit", "seo-vs-ads"],
    "mattpocock/skills": ["mp-code-review", "mp-codebase-design", "mp-diagnosing-bugs", "mp-implement"],
    "addyosmani/agent-skills": ["code-review-and-quality", "debugging-and-error-recovery", "documentation-and-adrs"],
}

for repo, ids in BATCH.items():
    c = by_repo.get(repo, {})
    ov["repos"][repo] = {
        "url": "https://github.com/" + repo,
        "license": c.get("license"),
        "license_basis": "GitHub API snapshot 2026-11-30",
        "basis": "2026-11-30 install batch; renamed ids recorded in group",
    }
    ov["groups"] = [g for g in ov["groups"] if g.get("repo") != repo]
    ov["groups"].append({
        "repo": repo, "confidence": "VERIFIED_LOCAL",
        "basis": "2026-11-30 cloned and copied into .agents/skills; ids may be renamed",
        "path": "skills/<upstream>", "ids": ids,
    })

ov["version"] = "2026-11-30"
json.dump(ov, open(ov_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("overrides updated:", len(BATCH), "repos;", sum(len(v) for v in BATCH.values()), "ids")
