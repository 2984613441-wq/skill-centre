import json, os, re

B = r"E:\deepseek-harness\skill-library"
AG = r"~\.agents\skills"
skills = json.load(open(os.path.join(B, "registry", "skills.json"), encoding="utf-8"))["skills"]
out = {}
for s in skills:
    sid = s["id"]
    p = os.path.join(AG, sid, "SKILL.md")
    if not os.path.isfile(p):
        continue
    t = open(p, encoding="utf-8", errors="replace").read()
    t = re.sub(r"^---.*?---", "", t, count=1, flags=re.S)
    out[sid] = re.sub(r"\s+", " ", t).strip()[:1200]
json.dump(out, open(os.path.join(B, "registry", "bodies.json"), "w", encoding="utf-8"),
          ensure_ascii=False)
print("bodies", len(out))
