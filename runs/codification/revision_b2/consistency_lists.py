"""Scratch: the lists the two consistency revisers read (rules 5 and 8), from the revised facts."""
import json
from pathlib import Path
H = Path(__file__).parent
def EVID(o, n=3):
    e = o.get("evidence") or []
    return e if isinstance(e, str) else " / ".join(e[:n])
def whom(a, *roles): return [p["id"] for p in a["patients"] if p["role"] in roles]
five, eight = [], []
def act_line(a, names):
    n = lambda ids: ", ".join(names.get(x, x) for x in ids) or "-"
    pats = "; ".join(f"{names.get(p['id'], p['id'])} ({p['role']}, consent {p.get('consent')})" for p in a["patients"])
    return f"action {a['order']} `{a['act']}` by {n(a['agents'])}, on {pats}; unit {a.get('unit')}; caused_by {a.get('caused_by')}; placed_after {a.get('placed_after','-')}; defies {a.get('defies')}. Evidence: {EVID(a)} Quotes for defies: {[e['quote'] for e in a.get('evidence_extra', []) if e['slot'] == 'defies']}"
for b in sorted(H.glob("rev_b[0-9]*")):
    for f in sorted(b.glob("*.facts.json")):
        d = json.load(open(f)); i = d["imdb_id"]; head = f"\n## {i} {d['title']} (`{f.relative_to(H.parents[2])}`)\n"
        names = {p["id"]: p["name"] for p in d["participants"]}; parts = {p["id"]: p for p in d["participants"]}; acts = {a["order"]: a for a in d["actions"]}
        l5, l8 = [], []
        done5 = set()
        for r in d["revision"]:
            s = f"- **{r['where']}** {r['field']}: {r['before']} → {r['after']}. Reason: {r['reason']}"
            if r["rule"] == 5:
                w = r["where"].split()[-1]
                if r["where"].startswith("participant"): done5.add(w); s += f" [{names[w]}; origin {parts[w].get("origin")}; evidence: {EVID(parts[w])}]"
                l5.append(s)
        for p in d["participants"]:
            if p["id"] in done5 or "origin" not in p or {"microbe","thing"} & set(p.get("kind", [])): continue
            made = [a["order"] for a in d["actions"] if a["act"] == "create" and p["id"] in whom(a, "product")]
            mod = [a["order"] for a in d["actions"] if a["act"] == "modify" and p["id"] in whom(a, "affected")]
            seen = [a["order"] for a in d["actions"] if p["id"] in a["agents"] + whom(a, "affected", "product", "addressee")]
            ch = [c for c in p["changes"] if c["trait"] == "origin"]
            o = p.get("origin")
            why = ("engineered, but no create makes it" if o == "engineered" and not made else
                   "engineered, also modified" if o == "engineered" and mod else
                   "made by a create after it first acts" if made and seen and min(seen) < min(made) else
                   "natural, but the affected of a modify" if o in ("natural", "not_stated") and mod and not ch else "")
            if why: l5.append(f"- CANDIDATE, not changed ({why}): **participant {p['id']}** {p['name']}, origin {o}; kind {p.get('kind')}; created in {made or 'no action'}; modified in {mod or 'no action'}; first in action {min(seen, default='-')}. Evidence: {EVID(p)}")
        marks = {}
        for r in d["revision"]:
            if r["rule"] == 8 and r["field"] != "evidence_extra": marks.setdefault(r["where"], []).append(f"{r['field']}: {r['before']} → {r['after']} ({r['reason']})")
        for w, rs in marks.items():
            o = int(w.split()[-1]) if w.startswith("action") else None
            l8.append(f"- **{w}** NEW. " + " | ".join(rs) + (f"\n  - {act_line(acts[o], names)}" if o in acts else ""))
        for o, a in acts.items():
            if "warning" in str(a.get("defies")) and f"action {o}" not in marks: l8.append(f"- **action {o}** marked before the revision (judge it by the same standard, undo only if clearly wrong).\n  - {act_line(a, names)}")
        if l5: five.append(head + "\n".join(l5))
        if l8: eight.append(head + "\n".join(l8))
def feedback(word):
    return "\n\n# Cases the revisers wrote about (their feedback, all rules; use what concerns yours: 'not marked', 'left' cases are candidates too)\n" + "\n".join(f"\n### {b.name}\n" + (b/"feedback.md").read_text() for b in sorted(H.glob("rev_b[0-9]*")))
(H/"list_rule5.md").write_text("# Rule 5: every decision and candidate\n" + "\n".join(five) + "\n")
(H/"list_rule8.md").write_text("# Rule 8: every decision\n" + "\n".join(eight) + "\n")
(H/"feedback_all.md").write_text(feedback(""))
for l in (five, eight): print(len(l), "works", sum(x.count("\n- ") + x.startswith("\n## ") * 0 for x in l), "items", sum(len(x) for x in l)//4, "tokens")
print(sum(x.count("CANDIDATE") for x in five), "engineered candidates", sum(x.count("NEW.") for x in eight), "new marks")
