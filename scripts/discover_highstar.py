#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Discover high-star skill repos via GitHub search (gh CLI), then check for skills/ trees."""
import json, subprocess, sys, time
from collections import OrderedDict

QUERIES = [
    "claude skills",
    "claude code skills",
    "agent skills",
    "topic:claude-skills",
    "topic:agent-skills",
    "topic:claude-code-skill",
    "claude skill finance",
    "claude skill data analysis",
    "claude skill design",
    "claude skill marketing",
    "claude skill video",
    "claude skill legal",
    "claude skill medical",
    "claude skill education",
    "claude skill embedded",
    "claude skill blender",
    "claude skill ecommerce",
    "claude skill productivity",
    "claude skill writing",
    "claude skill translation",
    "claude skill security",
    "claude skill devops",
    "claude skill mobile",
    "claude skill game",
    "claude skill obsidian",
    "claude skill research",
]

def gh(args):
    p = subprocess.run(["gh", "api"] + args, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        return None
    return p.stdout

repos = OrderedDict()
for q in QUERIES:
    out = gh(["--method", "GET", "search/repositories",
              "-f", "q=" + q, "-f", "sort=stars", "-f", "order=desc", "-f", "per_page=10"])
    if not out:
        print("FAIL", q, file=sys.stderr)
        time.sleep(2)
        continue
    data = json.loads(out)
    for it in data.get("items", []):
        full = it["full_name"]
        rec = repos.get(full)
        if not rec:
            rec = repos[full] = {
                "repo": full, "stars": it["stargazers_count"], "desc": it.get("description") or "",
                "license": (it.get("license") or {}).get("spdx_id"),
                "pushed": (it.get("pushed_at") or "")[:10], "topics": it.get("topics") or [],
                "queries": [],
            }
        rec["queries"].append(q)
        rec["stars"] = max(rec["stars"], it["stargazers_count"])
    time.sleep(1)

# keep high-star only
high = {k: v for k, v in repos.items() if v["stars"] >= 500}
print("total unique:", len(repos), ">=500:", len(high), file=sys.stderr)

# check whether repo carries skills
def check_skills(full):
    out = gh(["repos/" + full, "--jq", "{default_branch}"])
    if not out:
        return None
    branch = json.loads(out).get("default_branch", "main")
    out = gh(["repos/%s/contents" % full, "-f", "ref=" + branch, "--jq", "[.[] | {name,type}]"])
    if not out:
        return None
    try:
        entries = json.loads(out)
    except Exception:
        return None
    names = [e["name"] for e in entries]
    skills = []
    if "skills" in names:
        out2 = gh(["repos/%s/contents/skills" % full, "-f", "ref=" + branch, "--jq", "[.[] | select(.type==\"dir\") | .name]"])
        if out2:
            try:
                skills = json.loads(out2)
            except Exception:
                skills = []
    elif "SKILL.md" in names:
        skills = ["(root SKILL.md)"]
    return {"branch": branch, "root_entries": names[:30], "skills_dir": "skills" in names, "skills": skills[:30]}

for i, (full, rec) in enumerate(sorted(high.items(), key=lambda kv: -kv[1]["stars"])):
    if rec["stars"] < 1000 and i > 40:
        break
    info = check_skills(full)
    rec["tree"] = info

json.dump(list(high.values()), open(r"E:\deepseek-harness\_probe\highstar.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("written", len(high), file=sys.stderr)
