"""Apply the curator's answers from the review page (answers/decisions/*.json) to the entries."""
import glob, json, os, sys
sys.path.insert(0, "scripts")
from update_entry import update_entry

NE = {"evaluation.overall_portrayal": "not_evaluated", "evaluation.intervention_outcome": "not_evaluated",
      "evaluation.practitioners": "not_evaluated"}
items = {i["key"]: i for i in json.load(open("agents/review_doubts/items.json"))}
needs_rating = []
for f in sorted(glob.glob("agents/review_doubts/answers/decisions/*.json")):
    key = os.path.basename(f)[:-5]
    choice = json.load(open(f)).get("choice")
    it = items[key]
    if it["sec"] == "rating" or not choice or choice.startswith("Don't know"):
        continue
    e = json.load(open(f"data/titles/{it['id']}.json"))
    sc = dict(e["scope"]); groups = list(sc["groups"])
    if choice in ("Out",):
        groups = [g for g in groups if g != "genetics"]; sc["prominence"] = "not_applicable"
    elif choice in ("Genetics plot theme", "Genetics mention"):
        if "genetics" not in groups: groups.insert(0, "genetics")
        sc["prominence"] = "plot_theme" if choice == "Genetics plot theme" else "mention"
    elif choice == "Remove eugenics":
        groups = [g for g in groups if g != "eugenics"]
    elif choice == "Keep eugenics":
        pass
    elif choice == "Genetics only":
        groups = [g for g in groups if g != "eugenics"]
    elif choice == "Add nature vs nurture":
        groups.append("nature_nurture"); sc["nature_nurture"] = "both"
    else:
        raise SystemExit(f"unhandled choice {choice} for {key}")
    if sc.get("origin") == "curator" and "Curator review" in sc.get("rationale", ""):
        continue  # already applied
    sc.update(groups=groups, origin="curator", reviewed="yes",
              rationale=sc.get("rationale", "") + f" Curator review: {choice.lower()}.")
    rated_before = isinstance(e["evaluation"]["overall_portrayal"], dict)
    rated_now = ("genetics" in groups and sc["prominence"] == "plot_theme") or "eugenics" in groups
    patch = {"scope": sc}
    if not rated_now:
        patch.update(NE)
    elif not rated_before:
        needs_rating.append((it["id"], it["title"]))
        patch.update({k: "pending" for k in NE})
    update_entry(it["id"], patch)
    print(f"{it['id']} {it['title'][:30]:30} {choice:25} groups={groups} {sc['prominence']} rated={rated_now}")
print("needs rating:", needs_rating)
