"""Check one reader's files against the sheet. Run: uv run runs/payers/check.py <folder of the reader>"""
import json
import re
import sys
from pathlib import Path

PAYER = {"taken", "given", "nobody", "unclear"}
ROLE = {"source", "test_subject", "price", "obstacle", "other"}
LOSS = {"life", "health_or_body", "years", "liberty", "material_only"}
FEATURES = {"patient_deceived_or_forced", "only_for_a_few", "other_end", "later_harm"}


def find_problems(d, i):
    if set(d) != {"imdb_id", "payer", "payers", "features", "doubts"}:
        return ["keys"]
    bad = []
    if d["imdb_id"] != i or d["payer"] not in PAYER or not isinstance(d["doubts"], list):
        bad.append("imdb_id, payer or doubts")
    if (d["payer"] == "nobody") != (not d["payers"]):
        bad.append("payers must be [] with nobody, and only then")
    for p in d["payers"]:
        if set(p) != {"who", "role", "loss", "agreed", "evidence"} or p["role"] not in ROLE or not p["loss"] or not set(p["loss"]) <= LOSS or p["agreed"] not in {"yes", "no", "not_told"} or not p["evidence"].strip():
            bad.append(f"payer {p.get('who')}")
    agreed = {p["agreed"] for p in d["payers"]}
    if d["payer"] == "taken" and "no" not in agreed or d["payer"] == "given" and agreed != {"yes"}:
        bad.append("payer does not fit the values of agreed")
    if set(d["features"]) != FEATURES:
        return [*bad, "features"]
    for k, f in d["features"].items():
        if set(f) != {"answer", "evidence"} or f["answer"] not in {"yes", "no", "not_told"} or not f["evidence"].strip() or f["answer"] == "yes" and f["evidence"] == "none":
            bad.append(k)
    return bad


def main():
    folder = Path(sys.argv[1])
    ids = re.findall(r"^- (tt\d+)", (folder / "works.md").read_text(encoding="utf-8"), re.M)
    bad = []
    for i in ids:
        path = folder / f"{i}.json"
        if not path.exists():
            bad.append(f"{i}: missing")
            continue
        try:
            bad += [f"{i}: {b}" for b in find_problems(json.loads(path.read_text(encoding="utf-8")), i)]
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as error:
            bad.append(f"{i}: not in the sheet's format ({type(error).__name__}: {error})")
    print("\n".join(bad) or f"ok, {len(ids)} works")
    sys.exit(bool(bad) or not ids)


if __name__ == "__main__":
    main()
