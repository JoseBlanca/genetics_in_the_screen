"""Apply the curator's ten-work-check corrections (2026-12-18) on top of the latest settled files.

Writes batch3/curator/<id>.tags.json and <id>.judgements.json (copies of the latest version with the
corrections; judgements changes recorded in `revision` as rule 9, tags in `settled`).
Run after the third batch (its outputs, where present, are the base).
Usage: uv run runs/codification/trial100/apply_check10.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "batch3/curator"

TAGS = {  # work: {tag: value}
    "tt0070948": {"predictive_testing": "no", "cloning": "yes"},          # Zardoz
    "tt1160419": {"eugenics": "no", "eugenic_enhancement": "yes", "wild_animals": "no"},  # Dune
    "tt0770828": {"bioweapon": "no", "investigators": "no"},              # Man of Steel
    "tt0708447": {"human_enhancement": "no", "eugenic_enhancement": "yes", "eugenics": "yes"},  # Space Seed
    "tt0813715": {"escape": "no"},                                        # Heroes
    "tt13634792": {"hereditary_disease": "no"},                           # Mouse
}
OUTCOME = {"tt0063729": ("neutral", "the only intervention is the doctors' counselling, which the film presents "
                                    "as sound advice hard to follow, laying the family's fear on the mother's "
                                    "anxieties, not on the counselling (curator, ten-work check)")}


def latest(w, kind):
    for d in sorted((HERE / "batch3").glob("batch3-b*"), reverse=True):
        p = d / f"{w}.{kind}.json"
        if p.exists():
            return p
    if kind == "tags":
        return HERE / "derived_b2/tags_settled" / f"{w}.tags.json"
    return next((HERE / "batch2").glob(f"batch2-b*/{w}.judgements.json"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for w, tags in TAGS.items():
        d = json.loads(latest(w, "tags").read_text())
        for t, v in tags.items():
            before = d["tags"][t]
            if before == v:
                continue
            d["tags"][t] = v
            if v == "no":
                d.get("evidence", {}).pop(t, None)
            elif t not in d.get("evidence", {}):
                d.setdefault("evidence", {})[t] = "curator, ten-work check"
            d.setdefault("settled", []).append({"tag": t, "value": v, "rule": "curator", "hand": before,
                                               "reason": "curator, ten-work check (2026-12-18)"})
        (OUT / f"{w}.tags.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    for w, (value, reason) in OUTCOME.items():
        d = json.loads(latest(w, "judgements").read_text())
        before = d["intervention_outcome"]["value"]
        d["intervention_outcome"] = {"value": value, "reason": reason}
        d.setdefault("revision", []).append({"rule": 9, "item": "intervention_outcome", "ref": w,
                                            "unit": "not_applicable", "change": "field", "field": "value",
                                            "before": before, "after": value, "reason": reason})
        (OUT / f"{w}.judgements.json").write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    print("written", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
