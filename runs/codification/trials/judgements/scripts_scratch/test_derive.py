"""Tests of derive_A.py and derive_B.py on the format examples (Jurassic Park) and on hand-made
judgements for Okja (tt3967856). Run: uv run scripts_scratch/test_derive.py"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
JUDG = HERE.parent
sys.path.insert(0, str(JUDG))
sys.path.insert(0, next(str(p / "code/codification") for p in Path(__file__).resolve().parents if (p / "code/codification").is_dir()))
import derive_A  # noqa: E402
import derive_portrayal as derive_B  # noqa: E402
import derive_common as C  # noqa: E402

subprocess.run([sys.executable, str(HERE / "make_jp_fixtures.py")], check=True)
subprocess.run([sys.executable, str(HERE / "make_okja_fixtures.py")], check=True)

FAILS = []


def check(label, got, want):
    ok = got == want
    print(f"  {'ok  ' if ok else 'FAIL'} {label}: {got!r}" + ("" if ok else f" (want {want!r})"))
    if not ok:
        FAILS.append(label)


def pract(derived, pid):
    return next((p for p in derived["practitioners"] if p["participant"] == pid), {})


def ethics(derived, pid):
    return next((p for p in derived["scientist_ethics"] if p["participant"] == pid), {})


JP = HERE / "fixtures" / "jp"
facts = C.Facts(C.load_json(JP / "facts.json"))
conf = C.Conflicts(C.load_json(JP / "conflicts.json"))
GROUPS = ["genetics"]

for sheet, mod in (("A", derive_A), ("B", derive_B)):
    print(f"\n== Jurassic Park, sheet {sheet}, full judgements (3_judgements §16)")
    d, rep = mod.derive(C.load_json(JP / f"full_{sheet}.judgements.json"), "tt0107290", facts, conf, GROUPS)
    check("errors", rep.errors, [])
    check("overall_portrayal", d["overall_portrayal"], "negative")
    check("science_valence", d["science_valence"], "negative")
    check("working tier/pos/neg", (d["working"]["tier"], d["working"]["pos"], d["working"]["neg"]), (1, 1, 4))
    check("what_makes_us", d["what_makes_us"], "none")
    check("identity_stance", d["identity_stance"], "unmarked")
    check("WU ethics", ethics(d, "WU").get("value"), "unmarked")
    check("MA ethics", ethics(d, "MA").get("value"), "not_applicable")
    check("WU role", pract(d, "WU").get("role"), "creator")
    check("IG role", pract(d, "IG").get("role"), "sponsor")
    check("WU research_purpose", pract(d, "WU").get("research_purpose"), ["benevolent", "commercial"])
    # B: aims both ways, central acts still both → mixed (the B example); A: no main_aim → flagged
    check("WU purpose_valence", pract(d, "WU").get("purpose_valence"), "mixed" if sheet == "B" else "flagged")
    check("WU framing", pract(d, "WU").get("framing"), "ambivalent")
    check("IG affiliation", pract(d, "IG").get("affiliation"), "corporation")
    check("practitioners", sorted(p["participant"] for p in d["practitioners"]), ["IG", "WU"])
    check("nature_nurture", d["nature_nurture"], "not_applicable")
    check("confidence", d["confidence"], "high")
    ov = d["for_curator"]["overrides"]
    check("overrides", ov, [{"element": "action", "ref": 1, "unit": "not_applicable"}] if sheet == "A" else [1])
    check("reading differs", d["for_curator"]["reading_differs"], [] if sheet == "A" else "no")

    print(f"\n== Jurassic Park, sheet {sheet}, the format's example verbatim (abridged)")
    d, rep = mod.derive(C.load_json(JP / f"example_{sheet}.judgements.json"), "tt0107290", facts, conf, GROUPS)
    for e in rep.errors:
        print("     error:", e)
    for w in rep.warnings:
        print("     warn: ", w)
    check("example has intervention_outcome", any("intervention_outcome" in e for e in rep.errors), False)
    check("overall_portrayal (abridged)", d["overall_portrayal"], "negative")

OK = HERE / "fixtures" / "okja"
works = C.load_works()
of, oc = C.work_inputs("tt3967856", works)
for sheet, mod in (("A", derive_A), ("B", derive_B)):
    print(f"\n== Okja (real work), sheet {sheet}, hand-made")
    d, rep = mod.derive(C.load_json(OK / sheet / "tt3967856.judgements.json"), "tt3967856", of, oc, None)
    check("errors", rep.errors, [])
    for w in rep.warnings:
        print("     warn: ", w)
    check("working tier/pos/neg", (d["working"]["tier"], d["working"]["pos"], d["working"]["neg"]), (1, 1, 5))
    check("overall_portrayal", d["overall_portrayal"], "negative")
    check("identity_stance", d["identity_stance"], "person_defines")
    check("what_makes_us", d["what_makes_us"], "none")
    check("JW", (ethics(d, "JW").get("value"), ethics(d, "JW").get("changes")), ("not_applicable", []))
    ch = [{"value": "conflicted", "after": 16, "because_of": [16]}] if sheet == "A" else [{"value": "conflicted", "after": 16}]
    check("LS (turn after 16)", (ethics(d, "LS").get("value"), ethics(d, "LS").get("changes")), ("indifferent", ch))
    check("MC", (pract(d, "MC").get("role"), pract(d, "MC").get("research_purpose"), pract(d, "MC").get("purpose_valence"),
                 pract(d, "MC").get("framing")),
          ("creator", ["commercial"] if sheet == "A" else ["commercial", "personal"], "negative", "villain"))
    check("LU role (agent only of a genetic conceal)", pract(d, "LU").get("role"), "flagged")
    check("LS", (pract(d, "LS").get("role"), pract(d, "LS").get("purpose_valence"), pract(d, "LS").get("framing")),
          ("deployer", "flagged" if sheet == "A" else "negative", "flagged" if sheet == "A" else "not_applicable"))
    check("nature_nurture without scope", d["nature_nurture"], "flagged")
    print("     flags:", d["for_curator"].get("flagged", d["for_curator"].get("flags")))

    print(f"\n== run_folder robustness, sheet {sheet}")
    tmp = HERE / "fixtures" / "run" / sheet
    if tmp.exists():
        shutil.rmtree(tmp)
    shutil.copytree(OK / sheet, tmp)
    res = C.run_folder(tmp, mod.derive, sheet, write=True)
    check("files seen", sorted(res), ["tt0000001", "tt0000002", "tt3847626", "tt3967856"])
    check("bad JSON reported", bool(res["tt0000001"]["errors"]) and "derived" not in res["tt0000001"], True)
    check("unknown work reported", "not in works.json" in res["tt0000002"]["errors"][0], True)
    bad = res["tt3847626"]["errors"]
    check("bad refs and null reported", any("99" in e for e in bad) and any("null" in e for e in bad), True)
    check("entry missing from the conflicts file reported", any("not in the conflicts file" in e for e in bad), True)
    wrong = C.load_json(OK / sheet / "tt3967856.judgements.json")
    wrong["judgements"][0]["value"] = "endorsed"     # action 1 carried from MV-dignity, which carries condemned
    _, rep2 = mod.derive(wrong, "tt3967856", of, oc, None)
    msgs = rep2.errors if sheet == "B" else rep2.warnings
    check("wrong carried value reported (B error; A warning)", any("but the entries carry 'condemned'" in m for m in msgs), True)
    check("good file derived", (tmp / "tt3967856.derived.json").exists(), True)
    check("report written", (tmp / f"derive_report_{sheet}.json").exists(), True)

print("\nFAILED:" if FAILS else "\nall passed", FAILS if FAILS else "")
sys.exit(1 if FAILS else 0)
