import sys, re, json, urllib.parse
sys.path.insert(0, "scripts")
from webget import get
lang, title, pat = sys.argv[1], sys.argv[2], sys.argv[3]
u = f"https://{lang}.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&format=json&redirects=1&titles=" + urllib.parse.quote(title)
d = json.loads(get(u))
for p in d["query"]["pages"].values():
    t = p.get("extract", "")
    print("##", p.get("title"), len(t))
    for s in re.split(r"(?<=[.\n])\s+", t):
        if re.search(pat, s, re.I): print(" -", s.strip()[:400])
