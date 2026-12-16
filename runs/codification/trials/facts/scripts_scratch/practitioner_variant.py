"""What-if: practitioners only from acts that do genetic work (no speech, no court ruling;
a discover only by a molecular test). Prints Dice per pair and the remaining differences."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import compare_facts as cf

SPEECH = {"argue", "reveal", "conceal", "rule"}
orig = cf.dc.practitioner_acts


def narrow(facts, unit):
    out = {}
    for pid, d in orig(facts, unit).items():
        keep = {k: [a for a in v if a.get("act") not in SPEECH and not (
            a.get("act") == "discover" and "molecular_test" not in cf.as_list(a.get("technique")))]
            for k, v in d.items()}
        if keep["agent"] or keep["instigator"]:
            out[pid] = keep
    return out


for mode in ("as is", "narrow"):
    cf.dc.practitioner_acts = orig if mode == "as is" else narrow
    res = cf.run(cf.HERE / "round1", ["F1", "F2"])
    print(mode, {p: g["practitioners"]["value"] for p, g in res["agreement"].items()},
          "classes", {p: g["practitioner_classes"]["value"] for p, g in res["agreement"].items()})
    if mode == "narrow":
        for w, v in res["per_work"]["F1/F2"].items():
            d = v["diff"]["practitioners"]
            if d["only_a"] or d["only_b"]:
                print(" ", res["titles"][w], "| only F1", d["only_a"], "| only F2", d["only_b"])

# What-if 2: speech never genetic for the tags either (argue: technique not_applicable, trait
# none, as the sheet says), practitioners narrow, and selection on animals never eugenics.
orig_profile = cf.profile


def neutral(data):
    import copy
    d = copy.deepcopy(data)
    for a in d.get("actions", []):
        if a.get("act") == "argue":
            a["technique"], a["trait"] = ["not_applicable"], ["none"]
    p = orig_profile(d)
    F = cf.dc.Facts(d)
    basis = cf.dt.derive_work(d, {"entries": []}, {}, list(cf.FACT_TAGS))["basis"]["eugenics"]
    if p["tags"].get("eugenics") == "yes" and all("selection for a population" in b for b in basis.split("; ")):
        # only from selection: keep it only if a person is a patient of a selection act
        people = any("selection" in cf.as_list(a.get("technique")) and any(
            "human" in cf.as_list(F.parts.get(q.get("id"), {}).get("kind")) for q in a.get("patients", []))
            for a in F.actions.values())
        if not people:
            p["tags"]["eugenics"] = "no"
    return p


cf.dc.practitioner_acts = narrow
cf.profile = neutral
res = cf.run(cf.HERE / "round1", ["F1", "F2"])
print("both fixes", {p: (g["practitioners"]["value"], g["derived_tags"]["value"], g["genetic_acts"]["value"],
                         g["techniques"]["value"]) for p, g in res["agreement"].items()})
for w, v in res["per_work"]["F1/F2"].items():
    if v["diff"]["derived_tags"]:
        print(" ", res["titles"][w][:30], v["diff"]["derived_tags"])
