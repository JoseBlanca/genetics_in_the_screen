"""Scratch: batches of the 98 works for the warnings step, of even reading size, and the coders' prompts."""
import json, re, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[3]; H = Path(__file__).parent; N = 20
def size(i):
    t = [R/f"works/dossiers/{i}.md", R/f"works/dossiers/{i}.enrichment.md", R/f"works/codings/{i}/facts.json"]
    n = sum(p.stat().st_size for p in t if p.exists())
    e = t[1].read_text() if t[1].exists() else ""
    return n + sum((R/x).stat().st_size for x in set(re.findall(r"works/dossiers/episodes/tt\d+\.md", e)) if (R/x).exists())
ids = {p.name: size(p.name) for p in (R/"works/codings").iterdir() if p.is_dir()}
bins = [[] for _ in range(N)]
for i in sorted(ids, key=lambda i: -ids[i]): min((b for b in bins if len(b) < 7), key=lambda b: sum(ids[x] for x in b)).append(i)
plan = {f"b{n:02d}": b for n, b in enumerate(bins, 1)}; (H/"plan.json").write_text(json.dumps(plan, indent=1) + "\n")
t = (R/"docs/agent_docs/prompts/warnings.md").read_text()
for b, w in plan.items():
    lst = subprocess.run(["uv", "run", "code/warning_coding.py", "list", *w], cwd=R, capture_output=True, text=True, check=True).stdout.strip()
    for c in ("c1", "c2"):
        out = f"runs/codification/warnings_trial/{c}_{b}"; (R/out).mkdir(exist_ok=True)
        s = t.replace("{AGENT}", f"warn-{b}-{c}").replace("{N}", str(len(w))).replace("{WORKS}", lst).replace("{OUTDIR}", out)
        assert "{" not in s.replace("{OUTDIR}", ""), s; (H/"rendered"/f"{c}_{b}.md").write_text(s)
    print(b, len(w), round(sum(ids[i] for i in w)/4000), "k tokens")
assert sorted(sum(plan.values(), [])) == sorted(ids) and len(ids) == 98
