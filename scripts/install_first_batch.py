#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Install first batch of candidate skills into .agents/skills (rename on collision)."""
import json, os, re, shutil, subprocess, sys

SKILLS = r"~\.agents\skills"
CLONES = r"E:\deepseek-harness\_probe\clones"
OUT = r"E:\deepseek-harness\skill-library\registry\install-batch-20261130.json"

BATCH = {
    "Leonxlnx/taste-skill": None,
    "Graphify-Labs/graphify": None,
    "blader/humanizer": None,
    "heydamir/unslop": None,
    "kaomei/stickman-video-director": None,
    "tt-a1i/archify": None,
    "Ryze-AI-Adgent/open-seo-mcp-skills": None,
    "mattpocock/skills": ["code-review", "implement", "diagnosing-bugs", "codebase-design"],
    "addyosmani/agent-skills": ["code-review-and-quality", "debugging-and-error-recovery", "documentation-and-adrs"],
}
FORCE_PREFIX = {"mattpocock/skills": "mp-"}


def fm_ok(path):
    try:
        text = open(path, encoding="utf-8", errors="replace").read(4000)
    except Exception:
        return False, "unreadable"
    if not text.startswith("---"):
        return False, "no frontmatter"
    end = text.find("\n---", 3)
    if end < 0:
        return False, "unterminated frontmatter"
    fm = text[3:end]
    if not re.search(r"^name\s*:", fm, re.M):
        return False, "no name"
    if not re.search(r"^description\s*:", fm, re.M):
        return False, "no description"
    return True, "ok"


def main():
    os.makedirs(CLONES, exist_ok=True)
    existing = {d.lower() for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d))}
    results = []
    for repo, wanted in BATCH.items():
        owner, name = repo.split("/")
        dest_repo = os.path.join(CLONES, (owner + "-" + name).lower())
        if not os.path.isdir(os.path.join(dest_repo, ".git")):
            p = subprocess.run(["git", "clone", "--depth", "1",
                                "https://github.com/%s.git" % repo, dest_repo],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            if p.returncode != 0:
                results.append({"repo": repo, "skill": None, "status": "clone_failed",
                                "detail": (p.stderr or "")[-300:]})
                continue
        found = []
        for root, dirs, files in os.walk(dest_repo):
            if ".git" in dirs:
                dirs.remove(".git")
            if "SKILL.md" in files:
                found.append(os.path.relpath(root, dest_repo).replace("\\", "/"))
        for rel in found:
            sid = rel.split("/")[-1] if rel != "." else name
            if wanted is not None and sid not in wanted:
                continue
            src = os.path.join(dest_repo, rel) if rel != "." else dest_repo
            ok, why = fm_ok(os.path.join(src, "SKILL.md"))
            if not ok:
                results.append({"repo": repo, "skill": sid, "status": "skipped", "detail": why})
                continue
            prefix = FORCE_PREFIX.get(repo, "")
            target_id = prefix + sid
            action = "installed"
            if target_id.lower() in existing:
                target_id = prefix + sid + "-" + owner.lower()
                action = "renamed"
            if target_id.lower() in existing:
                results.append({"repo": repo, "skill": sid, "target": target_id,
                                "status": "collision", "detail": "target exists"})
                continue
            dst = os.path.join(SKILLS, target_id)
            shutil.copytree(src, dst)
            existing.add(target_id.lower())
            results.append({"repo": repo, "skill": sid, "target": target_id,
                            "status": action, "files": sum(len(f) for _, _, f in os.walk(dst))})
    json.dump(results, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ok = [r for r in results if r["status"] in ("installed", "renamed")]
    print("installed/renamed:", len(ok), "total records:", len(results))
    for r in results:
        print("%-10s %-28s %-40s %s" % (r["status"], r.get("repo", ""),
                                        r.get("target") or r.get("skill"), r.get("detail", "")))


if __name__ == "__main__":
    main()
