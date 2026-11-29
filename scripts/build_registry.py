#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Build a provenance-aware registry of every installed Skill on this machine.

Reads (read-only):
  - 5 skill roots: .agents/.claude/.cc-switch/.dsh/.codex
  - .claude/skill-sources.json          (repo -> skills, maintained by user)
  - .agents/.skill-lock.json            (skills CLI install lock)
  - .claude/skill-cache/*               (git clones of upstream repos)
  - .agents/marketplaces/*              (marketplace clones)
  - .claude/plugins/plugin-directory-cache-v2.json (plugin listings w/ repo url)
  - .claude/skill-index-cn.md           (Chinese names / categories)
  - LIB/02-Skill索引与清单/skill-index-cn-draft-20261127.md (extra Chinese names)
  - registry/overrides.json             (manual, evidence-backed upstream map)

Writes:
  registry/skills.json, registry/sources.json, registry/skills.csv, registry/stats.json
  index/SKILL-INDEX-CN.md, reports/PROVENANCE-20261129.md
"""
import csv, hashlib, json, os, re
from collections import defaultdict, OrderedDict

HOME = r"~"
LIB = r"~\Desktop\AI协作资料库"
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ROOTS = OrderedDict([
    ("agents",   os.path.join(HOME, r".agents\skills")),
    ("claude",   os.path.join(HOME, r".claude\skills")),
    ("ccswitch", os.path.join(HOME, r".cc-switch\skills")),
    ("dsh",      os.path.join(HOME, r".dsh\skills")),
    ("codex",    os.path.join(HOME, r".codex\skills")),
])
ROOT_PRIORITY = ["agents", "claude", "ccswitch", "dsh", "codex"]

ALIASES = {
    "nature-polishing": "academic-polish",
    "nature-writing": "academic-write",
    "nature-reader": "academic-read",
    "nature-response": "academic-response",
    "nature-figure": "academic-figure",
    "nature-data": "academic-data",
    "nature-paper2ppt": "academic-ppt",
    "nature-citation": "academic-cite",
    "nature-academic-search": "academic-search",
    "nature-reviewer": "academic-review",
    "executing-plans": "plan-execute",
    "plan-execution": "plan-execute",
}
ALIASES.update({v: k for k, v in list(ALIASES.items()) if v not in ALIASES})

NON_REPO_OWNERS = {"user", "username", "org", "example", "your-org", "owner", "repo"}


def sha8(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_text(path, limit=None):
    try:
        with open(path, "r", encoding="utf-8", errors="replace") as f:
            return f.read(limit) if limit else f.read()
    except OSError:
        return ""


def skill_md(path):
    return os.path.join(path, "SKILL.md")


def parse_frontmatter(txt):
    m = re.match(r"^\ufeff?---\s*\r?\n(.*?)\r?\n---", txt, re.S)
    if not m:
        return {}
    lines = m.group(1).splitlines()
    fm = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        mm = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not mm:
            i += 1
            continue
        k, v = mm.group(1), mm.group(2).strip()
        i += 1
        if v in ("|", ">", "|-", ">-", "|+", ">+") or v == "":
            buf = []
            while i < len(lines) and (lines[i].startswith(" ") or lines[i].startswith("\t") or lines[i].strip() == ""):
                buf.append(lines[i].strip())
                i += 1
            joined = " ".join(x for x in buf if x).strip()
            if v in ("|", ">", "|-", ">-", "|+", ">+"):
                v = joined
            elif not fm.get(k):
                v = joined
        if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1]
        fm[k] = v
    return fm


def urls_in(text):
    return [m.group(0).rstrip(".,;") for m in re.finditer(r"https?://[^\s\)\"'<>\]]+", text)]


def gh_repo(url):
    m = re.match(r"https?://(?:www\.)?github\.com/([^/\s#?]+)/([^/\s#?]+)", url or "")
    if not m:
        return None
    owner, repo = m.group(1), m.group(2)
    if repo.endswith(".git"):
        repo = repo[:-4]
    if owner.lower() in NON_REPO_OWNERS:
        return None
    if not re.match(r"^[A-Za-z0-9_.-]+$", owner + repo):
        return None
    return owner + "/" + repo


# ---------------------------------------------------------------- index parsing
def parse_cn_index(path):
    info = {}
    if not os.path.exists(path):
        return info
    cat, sub = "", ""
    for raw in read_text(path).splitlines():
        line = raw.strip()
        if line.startswith("## "):
            cat, sub = line[3:].strip(), ""
            continue
        if line.startswith("### "):
            sub = line[4:].strip()
            continue
        if not line.startswith("|") or set(line) <= set("|-: "):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3:
            continue
        for i, c in enumerate(cells):
            m = re.match(r"^`([A-Za-z0-9_.\-\u4e00-\u9fff]+)`$", c)
            if m and i > 0:
                info.setdefault(m.group(1), {"cn": cells[i - 1], "category": cat, "sub": sub,
                                             "note": " / ".join(x for x in cells[i + 1:] if x)})
                break
    return info


def parse_draft_index(path):
    return parse_cn_index(path)


# ---------------------------------------------------------------- provenance
def git_dir_info(gitdir):
    cfg = read_text(os.path.join(gitdir, "config"))
    m = re.search(r"url\s*=\s*(\S+)", cfg)
    url = m.group(1) if m else ""
    head, sha = "", ""
    h = read_text(os.path.join(gitdir, "HEAD")).strip()
    if h.startswith("ref: "):
        ref = h[5:].strip()
        p = os.path.join(gitdir, *ref.split("/"))
        if os.path.exists(p):
            sha = read_text(p).strip()
        else:
            for pl in read_text(os.path.join(gitdir, "packed-refs")).splitlines():
                if pl.endswith(ref):
                    sha = pl.split()[0]
                    break
        head = ref
    else:
        sha = h
    return {"url": url, "head": head, "commit": sha}


def license_of_dir(path):
    for name in ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING"):
        p = os.path.join(path, name)
        if os.path.exists(p):
            txt = read_text(p, 4000)
            first = next((l.strip() for l in txt.splitlines() if l.strip()), "")
            kind = "UNKNOWN"
            if re.search(r"MIT License|Permission is hereby granted, free of charge", txt, re.I):
                kind = "MIT"
            elif re.search(r"Apache License", txt, re.I):
                kind = "Apache-2.0"
            elif re.search(r"GNU GENERAL PUBLIC LICENSE", txt, re.I):
                kind = "GPL"
            elif re.search(r"BSD", txt, re.I):
                kind = "BSD"
            return {"kind": kind, "first_line": first, "file": name}
    return None


def collect_clones():
    out = {}
    for base in (os.path.join(HOME, r".claude\skill-cache"), os.path.join(HOME, r".agents\marketplaces")):
        if not os.path.isdir(base):
            continue
        for name in os.listdir(base):
            p = os.path.join(base, name)
            if not os.path.isdir(p):
                continue
            gi = git_dir_info(os.path.join(p, ".git")) if os.path.isdir(os.path.join(p, ".git")) else {}
            skills = []
            for root, dirs, _ in os.walk(p):
                if ".git" in dirs:
                    dirs.remove(".git")
                if os.path.basename(root) == "skills":
                    for d in dirs:
                        if os.path.exists(skill_md(os.path.join(root, d))):
                            skills.append(d)
            out[name] = {"name": name, "path": p, "repo": gh_repo(gi.get("url", "")),
                         "commit": gi.get("commit", ""), "head": gi.get("head", ""),
                         "license": license_of_dir(p), "skills": sorted(set(skills))}
    return out


def collect_plugin_listings():
    p = os.path.join(HOME, r".claude\plugins\plugin-directory-cache-v2.json")
    if not os.path.exists(p):
        return []
    data = json.loads(read_text(p))
    out = []
    for it in data.get("listings", []):
        repo = ((it.get("source") or {}).get("repository") or {}).get("url", "")
        out.append({"name": it.get("name", ""), "summary": it.get("summary", ""),
                    "version": (it.get("release") or {}).get("version"),
                    "repo": gh_repo(repo) if repo else None})
    return out


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


# ---------------------------------------------------------------- scan
def scan():
    records = OrderedDict()
    for root, base in ROOTS.items():
        if not os.path.isdir(base):
            continue
        for name in sorted(os.listdir(base)):
            d = os.path.join(base, name)
            s = skill_md(d)
            if not os.path.isfile(s):
                continue
            txt = read_text(s)
            fm = parse_frontmatter(txt)
            h = sha8(s)
            files = bytes_ = 0
            for r2, _, fs in os.walk(d):
                for f in fs:
                    fp = os.path.join(r2, f)
                    try:
                        bytes_ += os.path.getsize(fp)
                        files += 1
                    except OSError:
                        pass
            rec = records.setdefault(name, {"id": name, "roots": {}, "frontmatter": {}, "valid": {},
                                            "urls": [], "readme_urls": [], "paths": {}})
            rec["roots"][root] = {"sha256": h, "files": files, "bytes": bytes_}
            valid_root = bool(fm.get("name") and fm.get("description"))
            rec.setdefault("valid", {})[root] = valid_root
            if valid_root and (root == "agents" or not rec["frontmatter"].get("description")):
                rec["frontmatter"] = {k: fm.get(k, "") for k in
                                      ("name", "description", "license", "version", "author")}
            if root == "agents" or not rec["urls"]:
                rec["urls"] = sorted(set(urls_in(txt)))
                rec["readme_urls"] = sorted(set(urls_in(read_text(os.path.join(d, "README.md")))))
            rec["paths"][root] = d
    return records


def pick_canonical(rec):
    valid = [r for r in ROOT_PRIORITY if r in rec["roots"] and rec.get("valid", {}).get(r)]
    order = valid or [r for r in ROOT_PRIORITY if r in rec["roots"]]
    return order[0] if order else None


def main():
    cn = parse_draft_index(os.path.join(LIB, r"02-Skill索引与清单\skill-index-cn-draft-20261127.md"))
    cn.update(parse_cn_index(os.path.join(HOME, r".claude\skill-index-cn.md")))

    ov = json.loads(read_text(os.path.join(OUT, "registry", "overrides.json")))
    ov_groups = []
    for g in ov.get("groups", []):
        for sid in g["ids"]:
            ov_groups.append((sid, g))
    ov_first = {}
    for sid, g in ov_groups:
        ov_first.setdefault(sid, g)
    ov_local = set(ov.get("local", []))
    ov_market = ov.get("marketplace", {})
    repo_meta_ov = ov.get("repos", {})

    records = scan()
    clones = collect_clones()
    listings = collect_plugin_listings()

    # repo -> skills from local clones (alias both ways)
    repo_skills = defaultdict(set)
    for c in clones.values():
        if not c.get("repo"):
            continue
        for s in c["skills"]:
            repo_skills[c["repo"]].add(s)
            if s in ALIASES:
                repo_skills[c["repo"]].add(ALIASES[s])

    # user map + lock
    src_map = {}
    sp = os.path.join(HOME, r".claude\skill-sources.json")
    if os.path.exists(sp):
        for key, v in json.loads(read_text(sp)).get("sources", {}).items():
            r = gh_repo(v.get("url", ""))
            for s in v.get("skills", []):
                for name in {s, ALIASES.get(s, s)}:
                    src_map[name] = {"repo": r, "confidence": "VERIFIED_LOCAL",
                                     "basis": "user map .claude/skill-sources.json:" + key}
    lp = os.path.join(HOME, r".agents\.skill-lock.json")
    if os.path.exists(lp):
        for s, v in json.loads(read_text(lp)).get("skills", {}).items():
            r = gh_repo(v.get("sourceUrl", ""))
            if r:
                src_map.setdefault(s, {"repo": r, "confidence": "VERIFIED_LOCAL",
                                       "basis": "install lock .agents/.skill-lock.json"})

    exact_plugins = {}
    for l in listings:
        if l.get("repo"):
            exact_plugins.setdefault(norm(l["name"]), l)

    out = []
    for sid, rec in records.items():
        fr = rec["frontmatter"]
        hashes = {r: v["sha256"] for r, v in rec["roots"].items()}
        broken = not any(rec.get("valid", {}).values())
        canon = pick_canonical(rec)

        # ---- provenance precedence
        repo, confidence, basis, marketplace = None, "UNKNOWN", "", None
        if sid in ov_first:
            g = ov_first[sid]
            repo, confidence, basis = g["repo"], g["confidence"], g["basis"]
        elif sid in ov_local:
            confidence, basis = "LOCAL", "机器上自建/本地改写；未找到可复核上游（registry/overrides.json local）"
        elif sid in ov_market:
            m = ov_market[sid]
            confidence, basis, marketplace = "MARKETPLACE", m["basis"], m
        elif sid in src_map:
            d = src_map[sid]
            repo, confidence, basis = d["repo"], d["confidence"], d["basis"]
        else:
            owners = sorted(r for r, ss in repo_skills.items() if sid in ss)
            if len(owners) == 1:
                repo, confidence, basis = owners[0], "VERIFIED_LOCAL", "local git clone skills/<id>"
            elif len(owners) > 1:
                repo, confidence, basis = owners[0], "AMBIGUOUS", "多个本地 clone: " + ", ".join(owners)
            else:
                # self-cited repo whose name shares a token with the skill id
                cands = []
                for u in rec["urls"]:
                    r = gh_repo(u)
                    if not r:
                        continue
                    rt = set(re.split(r"[^a-z0-9]+", r.split("/")[1].lower()))
                    st = set(re.split(r"[^a-z0-9]+", sid.lower()))
                    if rt & st:
                        cands.append(r)
                if cands:
                    repo = max(set(cands), key=cands.count)
                    confidence, basis = "CITED", "SKILL.md 引用含同名仓库"
                else:
                    for l in listings:
                        if l.get("repo") and norm(l["name"]) == norm(sid) and len(norm(sid)) >= 5:
                            repo, confidence = l["repo"], "MARKETPLACE_EXACT"
                            basis = "plugin-directory 精确同名: " + l["name"]
                            break
                    if not repo:
                        basis = "无安装记录、无本地 clone、无正文引用、无插件同名条目"

        repo_url = None
        lic, lic_basis, commit, clone_path = None, None, "", ""
        if repo and repo in repo_meta_ov:
            m = repo_meta_ov[repo]
            repo_url = m.get("url")
            lic, lic_basis = m.get("license"), m.get("license_basis")
        if not repo_url and repo:
            repo_url = "https://github.com/" + repo
        if repo:
            c = next((c for c in clones.values() if c.get("repo") == repo), None)
            if c:
                commit = (c.get("commit") or "")[:12]
                clone_path = c["path"]
                if not lic and c.get("license"):
                    lic = c["license"]["kind"]
                    lic_basis = "clone LICENSE"
        if not lic and fr.get("license"):
            lic, lic_basis = fr["license"], "SKILL.md frontmatter license"

        info = cn.get(sid, {})
        out.append({
            "id": sid,
            "name_zh": info.get("cn") or "",
            "category": info.get("category") or "",
            "subcategory": info.get("sub") or "",
            "one_liner": info.get("note") or "",
            "description": (fr.get("description") or "")[:240],
            "version_field": fr.get("version") or "",
            "license_field": fr.get("license") or "",
            "broken": broken,
            "canonical_root": canon,
            "present_roots": list(rec["roots"].keys()),
            "root_count": len(rec["roots"]),
            "distinct_hashes": len(set(hashes.values())),
            "drift": "identical" if len(set(hashes.values())) == 1 else "different",
            "roots": rec["roots"],
            "source": {
                "repo": repo,
                "repo_url": repo_url,
                "commit": commit,
                "license": lic,
                "license_basis": lic_basis,
                "local_clone": clone_path,
                "confidence": confidence,
                "basis": basis,
                "marketplace": marketplace,
            },
            "cited_repos": sorted({gh_repo(u) for u in rec["urls"] if gh_repo(u)}),
        })

    out.sort(key=lambda r: (r["category"] or "zz", r["id"]))
    for d in ("registry", "index", "reports"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)

    with open(os.path.join(OUT, "registry", "skills.json"), "w", encoding="utf-8") as f:
        json.dump({"generated": "2026-11-29", "count": len(out), "skills": out}, f, ensure_ascii=False, indent=2)

    sources = {}
    for r in out:
        s = r["source"]
        key = s["repo"] or (s["marketplace"]["name"] if s["marketplace"] else None)
        if not key:
            continue
        e = sources.setdefault(key, {"repo": s["repo"], "url": s["repo_url"] or (s["marketplace"] or {}).get("url"),
                                     "license": s["license"], "license_basis": s["license_basis"],
                                     "commit": s["commit"], "local_clone": s["local_clone"],
                                     "kind": "marketplace" if s["marketplace"] else "github",
                                     "confidence": set(), "basis": s["basis"], "skills": []})
        e["confidence"].add(s["confidence"])
        if not e["license"] and s["license"]:
            e["license"] = s["license"]
        e["skills"].append(r["id"])
    for e in sources.values():
        e["confidence"] = sorted(e["confidence"])
        e["skills"].sort()
    with open(os.path.join(OUT, "registry", "sources.json"), "w", encoding="utf-8") as f:
        json.dump({"generated": "2026-11-29", "count": len(sources),
                   "sources": dict(sorted(sources.items()))}, f, ensure_ascii=False, indent=2)

    with open(os.path.join(OUT, "registry", "skills.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "name_zh", "category", "repo", "confidence", "license",
                    "drift", "roots", "broken", "canonical_root", "basis"])
        for r in out:
            w.writerow([r["id"], r["name_zh"], r["category"], r["source"]["repo"] or "",
                        r["source"]["confidence"], r["source"]["license"] or "",
                        r["drift"], r["root_count"], r["broken"], r["canonical_root"],
                        r["source"]["basis"]])

    tiers = defaultdict(int)
    for r in out:
        tiers[r["source"]["confidence"]] += 1
    stats = {
        "total": len(out),
        "with_repo": sum(1 for r in out if r["source"]["repo"]),
        "with_license": sum(1 for r in out if r["source"]["license"]),
        "by_confidence": dict(sorted(tiers.items())),
        "broken": [r["id"] for r in out if r["broken"]],
        "drift": [r["id"] for r in out if r["drift"] == "different"],
        "no_cn": [r["id"] for r in out if not r["name_zh"]],
        "repos": len(sources),
    }
    with open(os.path.join(OUT, "registry", "stats.json"), "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in stats.items()},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
