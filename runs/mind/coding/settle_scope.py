"""Write the session's rulings on the scope differences of run_r or run_u: <run>/scope/rulings.json.

    uv run runs/mind/coding/settle_scope.py run_u

For each work, which checker's answer stands for each field in dispute (c1, c2 or none: the field is left out); the
fields both gave alike are taken from c1. Read by codify.py scope-settle.
"""

import argparse
import json
from pathlib import Path

SHARED = Path(__file__).resolve().parents[3] / "runs/shared"
FIRST, SECOND = 0, 1
N_CHECKERS = 2
# work: ({field: checker}, checker whose groups stand, why)
RULINGS = {
    "run_r": {
        "tt0061409": ({"psychiatric": SECOND}, FIRST, "the plot keeps running on the asylum; the readers of the list also said central"),
        "tt0069698": ({"psychiatric": FIRST}, FIRST, "clinic, scandal and trial are the main conflict; the readers of the list also said central"),
        "tt0075923": ({"mind_not_stated": FIRST}, FIRST, "the help refused runs through the film; the readers of the list also found it a thread of the plot"),
        "tt0086637": ({"medical": SECOND, "medical_research": FIRST}, FIRST, "the board's own treatment is what the psychiatrist fights"),
        "tt0114746": ({"medical_research": SECOND, "medical": SECOND}, FIRST, "the mission is the search for a cure; the bullet's age matters, not the care"),
        "tt0335163": ({"psychiatric": FIRST, "psychological": FIRST}, FIRST, "a family story; the readers of the list also said relevant; the therapist is confronted for the death"),
        "tt0407236": ({"medical": FIRST, "mind_not_stated": SECOND}, FIRST, "the sham therapy fills the first part and leads to the asylum"),
        "tt11309740": ({"genetic": SECOND}, FIRST, "what the son is, by blood or by upbringing, is the film's question (sheet 4.4)"),
        "tt1140918": ({"medical_research": SECOND}, FIRST, "the drugs taken to become stronger are the mystery and its solution (sheet 3)"),
        "tt15170164": ({"reproductive": FIRST}, FIRST, "the treatment is only spoken of (sheet 3)"),
        "tt4459156": ({"medical": FIRST}, FIRST, "the care of the body fills a few scenes and the case stands without it"),
        "tt5017936": ({}, SECOND, "a mutation named in passing puts the work in the group, as a mention (sheet 4.3)"),
    },
    "run_u": {
        "tt0109086": ({}, FIRST, "a study of twins and heredity named in a lecture puts the work in the group, as a mention (sheet 4)"),
        "tt0212275": ({"medical_research": SECOND}, FIRST, "the recording is part of the same experiment on violent minds, and one act is never both"),
        "tt0233910": ({"psychiatric": SECOND}, FIRST, "the drugs are planned and never given; the counsellor's work is already the psychological field"),
        "tt0331013": ({"psychological": SECOND}, FIRST, "the delinquency and the ending stand without him; the readers of the list also said relevant"),
        "tt0425395": ({"genetic": FIRST}, FIRST, "whether he is what his birth parents are is the film's question (sheet 4.4)"),
        "tt0710300": ({"psychological": SECOND}, FIRST, "the seminars are the main plot; the readers of the list also said central"),
        "tt0910555": ({"psychological": FIRST}, FIRST, "it ends one storyline; both readers of the list also said relevant"),
        "tt1052344": ({"psychological": FIRST, "mind_not_stated": FIRST}, FIRST, "psychoanalyst is the only profession stated, with no medical role; taking the patient off the drugs is a turning point"),
        "tt10887736": ({"medical": FIRST}, FIRST, "a visit and a call; the plot goes the same way whatever the test says"),
        "tt1591622": ({"psychological": SECOND, "mind_not_stated": SECOND}, FIRST, "the educators do a counsellor's work; the reader of the list also said so"),
        "tt2229377": ({"psychological": SECOND}, FIRST, "his effort to get help recurs in the present; both readers of the list also said relevant"),
        "tt22938576": ({"medical": SECOND}, FIRST, "the hospital is the setting (sheet 3)"),
        "tt2419354": ({"psychological": SECOND}, FIRST, "the counselling camp is the premise that gathers the victims (sheet 3); both readers of the list also said relevant"),
        "tt2459792": ({"psychological": FIRST}, FIRST, "the counsellor's practice is the mystery and its climax; the reader of the list also said central"),
        "tt2475226": ({"psychological": SECOND}, FIRST, "the use of the patients is the crime the inquiry uncovers; the reader of the list also said central"),
    },
}  # fmt: skip


def read_answers(scope: Path, imdb_id: str) -> list[dict]:
    paths = sorted(scope.glob(f"scope-b*-c?/{imdb_id}.scope.json"))
    if len(paths) != N_CHECKERS:
        msg = f"{imdb_id}: {len(paths)} answers, not {N_CHECKERS}"
        raise ValueError(msg)
    return [json.loads(p.read_text(encoding="utf-8")) for p in paths]


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("run", choices=sorted(RULINGS))
    run = parser.parse_args().run
    scope, rulings = SHARED / run / "scope", RULINGS[run]
    questions = json.loads((scope / "compare.json").read_text(encoding="utf-8"))["questions"]
    if set(questions) != set(rulings):
        msg = f"rulings and questions differ: {set(questions) ^ set(rulings)}"
        raise ValueError(msg)
    settled = {}
    for imdb_id, (chosen, groups_of, why) in rulings.items():
        answers = read_answers(scope, imdb_id)
        given = [{f["field"]: f for f in a["fields"]} for a in answers]
        disputed = {
            k
            for k in given[0].keys() | given[1].keys()
            if k not in given[0] or k not in given[1] or given[0][k]["relevance"] != given[1][k]["relevance"]
        }
        if disputed != set(chosen):
            msg = f"{imdb_id}: in dispute {disputed}, ruled {set(chosen)}"
            raise ValueError(msg)
        names = [*given[0], *(k for k in given[1] if k not in given[0])]
        fields = [given[chosen.get(k, FIRST)][k] for k in names if k in given[chosen.get(k, FIRST)]]
        settled[imdb_id] = {
            "groups": answers[groups_of]["groups"],
            "nature_nurture": answers[groups_of]["nature_nurture"],
            "fields": fields,
            "storylines": [],
            "decided_by": "session",
            "note": why,
        }
    path = scope / "rulings.json"
    path.write_text(json.dumps(settled, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(path, len(settled))


if __name__ == "__main__":
    main()
