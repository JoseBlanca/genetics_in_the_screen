import json, re, pathlib
here = pathlib.Path(__file__).parent
src = {r["story"]: r for r in json.loads((here.parent / "stories.json").read_text())}
order = re.findall(r"^- \*\*(tt\d+-\d+)\*\*", (here.parent / "part1.md").read_text(), re.M)
out = []
for line in (here / "rows.txt").read_text().splitlines():
    s, q, rule, g, sure, eps, reason = line.split("|")
    if eps == "-":
        r = src[s]
        ids = re.findall(r"tt\d+", r["episodes"] + " " + r["dossiers"])
        if s == "tt12923632-02": ids = re.findall(r"tt\d+", src["tt12923632-01"]["dossiers"])
        if s == "tt7612458-01": ids = "tt8028026 tt8028028 tt8028030 tt8028032 tt8028036 tt8028038 tt8028042 tt8028046 tt8226244 tt8226250".split()
        eps = list(dict.fromkeys(ids)) or ["not_stated"]
    else: eps = eps.split()
    if eps == ["not_stated"] or "tt" not in eps[0]: print("no ids", s)
    out.append(dict(story=s, qualifies=q, rule=rule, story_group=g, episodes=eps, reason=reason, sure=sure))
got = [o["story"] for o in out if "-x" not in o["story"]]
assert got == order, set(order) ^ set(got)
(here / "verdicts.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
from collections import Counter
print(len(order), len(out), Counter(o["qualifies"] for o in out), Counter(o["sure"] for o in out))
