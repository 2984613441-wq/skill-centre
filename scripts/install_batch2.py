#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""A2 batch: one repo per ring; install, rename on collision, junction to claude/codex."""
import json, os, re, shutil, subprocess

SKILLS = r"~\.agents\skills"
CLONES = r"E:\deepseek-harness\_probe\clones2"
OUT = r"E:\deepseek-harness\skill-library\registry\install-batch2-20261130.json"
REPOS = [
    "JuliusBrussee/caveman", "Imbad0202/academic-research-skills", "Egonex-AI/Understand-Anything",
    "mksglu/context-mode", "cookiy-ai/user-research-skill", "Jakeschincariol/day-trader-skill",
    "JimLiu/baoyu-skills", "feichanggege/ecommerce-visual-copywriting-skill",
    "nextlevelbuilder/ui-ux-pro-max-skill", "heygen-com/hyperframes", "Paramchoudhary/ResumeSkills",
]


def fm_ok(p):
    try:
        t = open(p, encoding="utf-8", errors="replace").read(4000)
    except Exception:
        return False
    if not t.startswith("---"):
        return False
    end = t.find("\n---", 3)
    if end < 0:
        return False
    fm = t[3:end]
    return bool(re.search(r"^name\s*:", fm, re.M) and re.search(r"^description\s*:", fm, re.M))


def main():
    os.makedirs(CLONES, exist_ok=True)
    existing = {d.lower() for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d))}
    results = []
    for repo in REPOS:
        owner, name = repo.split("/")
        dst = os.path.join(CLONES, (owner + "-" + name).lower())
        if not os.path.isdir(os.path.join(dst, ".git")):
            p = subprocess.run(["git", "clone", "--depth", "1", "https://github.com/%s.git" % repo, dst],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            if p.returncode != 0:
                results.append({"repo": repo, "status": "clone_failed", "detail": (p.stderr or "")[-200:]})
                continue
        for root, dirs, files in os.walk(dst):
            if ".git" in dirs:
                dirs.remove(".git")
            if "SKILL.md" not in files:
                continue
            rel = os.path.relpath(root, dst).replace("\\", "/")
            sid = rel.split("/")[-1] if rel != "." else name
            src = root
            if not fm_ok(os.path.join(src, "SKILL.md")):
                results.append({"repo": repo, "skill": sid, "status": "skipped", "detail": "frontmatter"})
                continue
            target, action = sid, "installed"
            if sid.lower() in existing:
                target, action = sid + "-" + owner.lower(), "renamed"
            if target.lower() in existing:
                results.append({"repo": repo, "skill": sid, "status": "collision", "detail": target})
                continue
            shutil.copytree(src, os.path.join(SKILLS, target))
            existing.add(target.lower())
            results.append({"repo": repo, "skill": sid, "target": target, "status": action})
    # junctions
    j = 0
    for r in results:
        if r["status"] not in ("installed", "renamed"):
            continue
        src = os.path.join(SKILLS, r["target"])
        for root in (r"~\.claude\skills", r"~\.codex\skills"):
            d = os.path.join(root, r["target"])
            if not os.path.exists(d):
                subprocess.run(["cmd", "/c", "mklink", "/J", d, src], capture_output=True)
                j += 1
    json.dump(results, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    ok = [r for r in results if r["status"] in ("installed", "renamed")]
    print("installed/renamed:", len(ok), "junctions:", j,
          "skipped:", sum(1 for r in results if r["status"] not in ("installed", "renamed")))


if __name__ == "__main__":
    main()
