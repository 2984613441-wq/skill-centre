import json, os, re

B = r"E:\deepseek-harness\skill-library"
skills = json.load(open(os.path.join(B, "registry", "skills.json"), encoding="utf-8"))["skills"]
tp = os.path.join(B, "registry", "triggers.json")
manual = json.load(open(tp, encoding="utf-8")) if os.path.isfile(tp) else {}

out = {}
for s in skills:
    sid = s["id"]
    words = [w for w in re.split(r"[-_]", sid) if len(w) > 2]
    base = [" ".join(words), s.get("name_zh") or ""]
    base += manual.get(sid, [])
    seen, clean = set(), []
    for t in base:
        t = (t or "").strip()
        if t and t.lower() not in seen:
            seen.add(t.lower())
            clean.append(t)
    out[sid] = clean

json.dump(out, open(tp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("triggers for", len(out), "skills")
