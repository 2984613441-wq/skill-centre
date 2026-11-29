#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Drift batch 2 (rule A): sync .cc-switch copies from canonical .agents, 10 at a time."""
import json, os, shutil, subprocess, sys

BASE = r"E:\deepseek-harness\skill-library"
AG = r"~\.agents\skills"
CC = r"~\.cc-switch\skills"
BAK = os.path.join(BASE, "archive", "drift-backup", "ccswitch")
skills = json.load(open(os.path.join(BASE, "registry", "skills.json"), encoding="utf-8"))["skills"]

todo = []
for s in skills:
    if s.get("drift") != "different":
        continue
    roots = s.get("roots") or {}
    if "agents" not in roots or "ccswitch" not in roots:
        continue
    sid = s["id"]
    a, c = os.path.join(AG, sid), os.path.join(CC, sid)
    if not (os.path.isdir(a) and os.path.isdir(c)):
        continue
    if os.path.islink(c) or (hasattr(os.path, "isjunction") and os.path.isjunction(c)):
        continue
    todo.append(sid)

todo = todo
os.makedirs(BAK, exist_ok=True)
done = []
for sid in todo:
    src, dst = os.path.join(AG, sid), os.path.join(CC, sid)
    bak = os.path.join(BAK, sid)
    if os.path.exists(bak):
        shutil.rmtree(bak, ignore_errors=True)
    shutil.copytree(dst, bak)
    shutil.rmtree(dst)
    shutil.copytree(src, dst)
    done.append(sid)

json.dump(done, open(os.path.join(BASE, "registry", "drift-batch2.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
subprocess.run([sys.executable, "-B", os.path.join(BASE, "scripts", "build_registry.py")], check=True)
print("synced cc-switch:", len(done), done)
