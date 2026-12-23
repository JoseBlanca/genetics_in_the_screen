"""The translation of the facts helped by the plot fields: the central participant is given, not guessed, and a plot is
kept only when enough of its steps are turning points. Compared with the blind event codings.
Run: uv run runs/plots/sequences/with_fields.py FIELDS_FOLDER EVENT_FOLDER..."""
import json, sys
from common import HERE, read
from from_facts import ROOT, fits, translate
from profiles import PROFILES, fine, judge
NEED = (0, 1, 2, 3)
def plots(i, fields, need):
    e = fields["entries"][0]; F = json.loads((ROOT / i / "facts.json").read_text(encoding="utf-8")); x, end, _, orders = translate(F, e["central"]); t = set(e["turning_points"]); out = set()
    for n, p in PROFILES.items():
        v, found, _ = judge(x, p)
        if v == "fits" and len({orders[k] for k in found.values()} & t) >= need: out.add(n)
    return out
if __name__ == "__main__":
    ref = read(*sys.argv[2:]); G = {i: json.loads((HERE / sys.argv[1] / f"{i}.json").read_text(encoding="utf-8")) for i in ref}
    base = {i: fits(translate(json.loads((ROOT / i / "facts.json").read_text(encoding="utf-8")))[0]) for i in ref}; P = {i: fits(fine(ref[i])) for i in ref}
    def show(name, Q): print(f"{name}: reference {sum(map(len, P.values()))}, script {sum(map(len, Q.values()))}, both {sum(len(P[i] & Q[i]) for i in ref)}, same plots in {sum(P[i] == Q[i] for i in ref)} of {len(ref)}")
    show("no fields", base)
    for need in NEED:
        Q = {i: plots(i, G[i], need) for i in ref}; show(f"central given, at least {need} turning points", Q)
        if need in (1, 2):
            for i in ref:
                if P[i] != Q[i]: print("    ", ref[i]["title"], "| lost", sorted(P[i] - Q[i]), "| extra", sorted(Q[i] - P[i]))
