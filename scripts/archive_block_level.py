#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Archive block-level skills (keep only entry points), update rings, rebuild."""
import json, os, re, shutil, subprocess, sys

BASE = r"E:\deepseek-harness\skill-library"
ARC = os.path.join(BASE, "archive", "block-level")
MD = os.path.join(BASE, "index", "CAPABILITY-RINGS.md")
AG = r"~\.agents\skills"
manifest = json.load(open(os.path.join(BASE, "registry", "install-batch2-20261130.json"), encoding="utf-8"))

KEEP = {
    "heygen-com/hyperframes": {"hyperframes", "hyperframes-cli", "hyperframes-registry", "media-use",
                                "figma", "slideshow", "remotion-to-hyperframes", "reverse-any-video"},
    "Paramchoudhary/ResumeSkills": {"resume-tailor", "resume-ats-optimizer", "cover-letter-generator",
                                     "interview-prep-generator"},
    "JuliusBrussee/caveman": {"caveman", "caveman-review", "caveman-commit", "caveman-help"},
    "Jakeschincariol/day-trader-skill": set(),  # archive none of trader: modules are functional
}

archived = []
os.makedirs(ARC, exist_ok=True)
for r in manifest:
    repo, target = r.get("repo"), r.get("target")
    if r.get("status") not in ("installed", "renamed") or not target:
        continue
    keep = KEEP.get(repo)
    if keep is None or target in keep:
        continue
    src = os.path.join(AG, target)
    if not os.path.isdir(src):
        continue
    dst = os.path.join(ARC, target)
    if os.path.exists(dst):
        shutil.rmtree(dst, ignore_errors=True)
    shutil.move(src, dst)
    for root in (r"~\.claude\skills", r"~\.codex\skills"):
        j = os.path.join(root, target)
        if os.path.isdir(j):
            try:
                os.rmdir(j)  # junction only
            except Exception:
                pass
    archived.append(target)

if archived:
    lines = open(MD, encoding="utf-8").read().splitlines()
    for i, line in enumerate(lines):
        if not line.startswith("**现有**："):
            continue
        for sid in archived:
            line = line.replace("、`%s`" % sid, "").replace("`%s`、" % sid, "")
        lines[i] = line
    open(MD, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    subprocess.run([sys.executable, "-B", os.path.join(BASE, "scripts", "build_rings_json.py")], check=True)

json.dump(archived, open(os.path.join(BASE, "registry", "archived-block-level.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("archived:", len(archived))
