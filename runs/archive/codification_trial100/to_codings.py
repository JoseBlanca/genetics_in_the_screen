"""Copy the trial's settled codings into works/codings/<imdb_id>/ (the store the pipeline writes to),
so that they can be analysed with code/codings_tables.py. Run once, after derive_all.py --batch3.

The trial's scope is the entry's (the scope check did not exist yet): relevance `not_checked`.
Works out of scope (Kevin, Hamara Khandaan) are left out; nature-versus-nurture-only works are
`tags_only` (decision 32) but keep their full coding files.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DF = HERE / "derived_final"
VERSION = "trial100: sheet B with decisions 22-32 applied by revision (the genetic-test rule of 2026-12-18 not applied)"
NOTES = {  # the curator's readings in the ten-work check and the review of the positive works
    "tt0070948": ["ten-work check: mixed confirmed; predictive_testing no; cloning yes"],
    "tt1160419": ["ten-work check: negative, not mixed (corrected); eugenics no, eugenic_enhancement yes, wild_animals no"],
    "tt0770828": ["ten-work check: negative confirmed; bioweapon and investigators no"],
    "tt0708447": ["ten-work check: negative confirmed; human_enhancement no; eugenic_enhancement and eugenics yes"],
    "tt0813715": ["ten-work check: negative confirmed; escape no"],
    "tt13634792": ["ten-work check: negative confirmed; hereditary_disease no"],
    "tt0063729": ["ten-work check: neutral confirmed; intervention outcome neutral (corrected)"],
    "tt0092070": ["ten-work check: negative accepted (curator does not know the film); low confidence; dossier needs sources"],
    "tt0003890": ["positive review: positive (favour towards eugenics), low confidence; dossier needs sources"],
    "tt0396514": ["positive review: positive confirmed"],
    "tt1147511": ["positive review: positive confirmed"],
    "tt0517642": ["positive review: positive confirmed (mild)"],
    "tt0374455": ["positive review: storyline 'ATA gene' positive confirmed"],
    "tt5420376": ["positive review: storyline 'Julian' positive confirmed (very minor); filed under genetics too (curator)"],
    "tt0866432": ["positive review: storyline 'The Beast of Bolnar' neutral at most (corrected)"],
    "tt0214137": ["positive review: nature versus nurture only, not rated (decision 32)"],
}
LOW = {"tt0092070", "tt0003890"}


def main():
    works = json.loads((DF / "works.json").read_text())["works"]
    out = ROOT / "works/codings"
    n = 0
    for i, w in sorted(works.items()):
        e = json.loads((ROOT / "works/entries" / f"{i}.json").read_text())
        s = e["scope"]
        groups = set(s["groups"])
        if not groups:
            continue
        track = "tags_only" if groups <= {"nature_nurture", "forensics"} else "full"
        files = {"facts": ROOT / w["facts"], "conflicts": (DF / "c" / f"{i}.conflicts.json").resolve(),
                 "judgements": (DF / "j" / f"{i}.judgements.json").resolve(),
                 "derived": DF / "j" / f"{i}.derived.json", "tags": DF / "tags_settled" / f"{i}.tags.json"}
        d = out / i
        d.mkdir(parents=True, exist_ok=True)
        for k, p in files.items():
            (d / f"{k}.json").write_text(p.read_text())
        scope = {"imdb_id": i, "groups": sorted(groups), "relevance": "not_checked",
                 "nature_nurture": s["nature_nurture"], "storylines": [], "source": "entry",
                 "note": "trial100: the entry's scope (no scope check yet)", "checkers": []}
        (d / "scope.json").write_text(json.dumps(scope, indent=1, ensure_ascii=False) + "\n")
        der = json.loads(files["derived"].read_text())
        meta = {"imdb_id": i, "run": "runs/archive/codification_trial100", "settled": "2026-12-18",
                "track": track, "rules_version": VERSION,
                "sources": {k: str(p.relative_to(ROOT)) for k, p in files.items()},
                "agents": {}, "errors": [], "curator": NOTES.get(i, []),
                "confidence": "low" if i in LOW else der.get("confidence", "not_applicable")}
        (d / "meta.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False) + "\n")
        n += 1
    print(f"{n} works copied into {out.relative_to(ROOT)}")


if __name__ == "__main__":
    sys.exit(main())
