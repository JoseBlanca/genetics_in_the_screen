"""Apply the curator's answers from the scope audit review page (answers/decisions/*.json)."""
import glob, json, os, sys
sys.path.insert(0, "scripts")
from update_entry import update_entry

NE = ["evaluation.overall_portrayal", "evaluation.intervention_outcome", "evaluation.practitioners"]
items = {i["key"]: i for i in json.load(open("agents/scope_audit/items.json"))}
needs_rating = []
for f in sorted(glob.glob("agents/scope_audit/answers/decisions/*.json")):
    key = os.path.basename(f)[:-5]
    choice = json.load(open(f)).get("choice") or ""
    if not choice or choice.startswith("Don't know"):
        continue
    it = items[key]
    e = json.load(open(f"data/titles/{it['id']}.json"))
    sc = dict(e["scope"]); groups = list(sc["groups"])
    if choice == "Out":
        groups = [g for g in groups if g != "genetics"]; sc["prominence"] = "not_applicable"
    elif choice in ("Genetics plot theme", "Genetics mention"):
        sc["prominence"] = "plot_theme" if choice == "Genetics plot theme" else "mention"
    elif choice == "Genetics plot theme only":
        groups = ["genetics"]; sc["prominence"] = "plot_theme"; sc["nature_nurture"] = "not_applicable"
    elif "(keep)" not in choice:
        raise SystemExit(f"unhandled choice {choice!r} for {key}")
    if "nature_nurture" not in groups:
        sc["nature_nurture"] = "not_applicable"
    sc.update(groups=groups, origin="curator", reviewed="yes",
              rationale=sc.get("rationale", "") + f" Curator audit: {choice.lower()}.")
    rated_before = isinstance(e["evaluation"]["overall_portrayal"], dict)
    rated_now = ("genetics" in groups and sc["prominence"] == "plot_theme") or "eugenics" in groups
    patch = {"scope": sc}
    if not rated_now:
        patch.update({k: "not_evaluated" for k in NE})
    elif not rated_before:
        patch.update({k: "pending" for k in NE}); needs_rating.append(it["id"])
    update_entry(it["id"], patch)
    print(f"{it['id']:11} {it['title'][:30]:30} {choice:45} {groups} {sc['prominence']}")
print("needs rating:", needs_rating)
