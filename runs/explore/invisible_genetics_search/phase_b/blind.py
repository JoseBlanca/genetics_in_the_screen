"""Score the blind validation. Presence of the application only; nothing here on mechanism, terms or credit.

uv run --locked python -I -B runs/explore/invisible_genetics_search/phase_b/blind.py STEP

agree     agreement of the two readers and the passages for the third -> tables/blind_agreement.csv, blind/disputed.csv
settle    verdicts and precision -> blind/verdicts.csv, tables/blind_precision.csv, tables/blind_by_application.csv
"""

import argparse
import json
import logging
import sys
from collections import Counter
from collections.abc import Mapping, Sequence
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]  # python -I leaves the script's folder out of the path

import retrieval as r
import run_b as b

ANSWERS = HERE / "blind" / "answers"
N_DRAWS = 20_000
CONFIRMED, INSUFFICIENT, FALSE = "confirmed", "insufficient evidence", "false positive"
TARGETS = {
    "livestock_breeding": "animal_breeding", "crop_breeding": "plant_breeding", "modified_crops": "altered_food", "yeast": "yeast",
    "insulin": "insulin", "hepatitis_b_vaccine": "hepatitis_vaccine", "prenatal_test": "test_of_unborn", "donor_match": "donor_match",
    "eugenic_sterilisation": "sterilisation", "police_identification": "body_trace", "kinship": "parentage_test",
    "brew_process": "brewing_step", "newborn_check": "newborn_check", "tumour_scan": "tumour_scan", "pregnancy_check": "pregnancy_check",
    "farm_process": "farm_care", "outbreak_tracing": "outbreak_source", "transplant_care": "transplant_care", "other_vaccine": "other_vaccine",
    "other_injected_medicine": "other_injection", "fingerprints": "fingerprint_or_bullet",
}  # fmt: skip
OTHER_ACTIVITIES = (
    "newborn_blood_test",
    "germ_comparison",
    "tumour_test",
    "family_cancer_risk",
    "carrier_test",
)
ACTIVITIES = (*TARGETS.values(), *OTHER_ACTIVITIES)
APART = ("police_identification", "kinship", "eugenic_sterilisation")
USES = ("real", "figure", "unclear")
DEPTHS = ("thing_only", "step", "unclear")
log = logging.getLogger("r011b")

type Answer = dict[str, tuple[str, str]]  # activity: use, how far


def parse_answers(text: str, codes: frozenset[str]) -> dict[str, Answer]:
    """One reader's answers by passage. Every passage must be there, with known words only."""
    answers: dict[str, Answer] = {}
    for line in filter(str.strip, text.splitlines()):
        row = json.loads(line)
        mine = answers.setdefault(row["code"], {})
        if row["activity"] == "none":
            continue
        if row["activity"] not in ACTIVITIES or row["use"] not in USES or row["how_far"] not in DEPTHS:
            message = f"unknown word in {line}"
            raise ValueError(message)
        mine[row["activity"]] = (row["use"], row["how_far"])
    if set(answers) != codes:
        message = f"passages missing or unknown: {sorted(set(answers) ^ codes)}"
        raise ValueError(message)
    return answers


def rate(answer: Answer, target: str) -> str:
    use = answer.get(target, ("figure", ""))[0]
    return {"real": CONFIRMED, "unclear": INSUFFICIENT, "figure": FALSE}[use]


def settle(verdicts: Sequence[str]) -> str:
    """The verdict of most readers; insufficient evidence when no two agree."""
    verdict, n = Counter(verdicts).most_common(1)[0]
    return verdict if n > 1 else INSUFFICIENT


def calc_agreement(first: Sequence[bool], second: Sequence[bool]) -> dict[str, float | int]:
    both = sum(x and y for x, y in zip(first, second, strict=True))
    one = sum(x != y for x, y in zip(first, second, strict=True))
    n = len(first)
    neither = n - both - one
    share = (both + neither) / n
    p, q = sum(first) / n, sum(second) / n
    chance = p * q + (1 - p) * (1 - q)
    return {
        "n": n, "both": both, "only_one": one, "neither": neither, "equal": round(share, 3),
        "on_presence": round(2 * both / (2 * both + one), 3) if both + one else 1.0,
        "on_absence": round(2 * neither / (2 * neither + one), 3) if neither + one else 1.0,
        "kappa": round((share - chance) / (1 - chance), 3) if chance < 1 else 1.0,
    }  # fmt: skip


def calc_weighted(
    counts: Mapping[str, tuple[int, int]], hits: Mapping[str, int]
) -> tuple[float, float, float]:
    """Share confirmed weighted by hits, with a 95% interval from Jeffreys posteriors of each application."""
    names = sorted(counts)
    weights = np.array([hits[n] for n in names], dtype=float)
    weights /= weights.sum()
    point = float(weights @ np.array([counts[n][0] / counts[n][1] for n in names]))
    generator = np.random.default_rng(20261231)
    draws = np.column_stack(
        [generator.beta(0.5 + counts[n][0], 0.5 + counts[n][1] - counts[n][0], N_DRAWS) for n in names]
    )
    low, high = np.quantile(draws @ weights, [0.025, 0.975])
    return point, float(low), float(high)


def read_key() -> dict[str, dict[str, str]]:
    return {row["code"]: row for row in b.read_csv(HERE / "blind" / "key.csv")}


def read_reader(name: str, codes: frozenset[str]) -> dict[str, Answer]:
    paths = sorted(ANSWERS.glob(f"{name}_*.jsonl"))
    return parse_answers("\n".join(p.read_text(encoding="utf-8") for p in paths), codes)


def run_agree() -> None:
    key = read_key()
    one, two = (read_reader(name, frozenset(key)) for name in ("first", "second"))
    rows: list[dict[str, object]] = []

    def add(what: str, pairs: Sequence[tuple[bool, bool]]) -> None:
        rows.append({"what": what} | calc_agreement([x for x, _ in pairs], [y for _, y in pairs]))

    add(
        "activity marked, all passages and activities",
        [(a in one[c], a in two[c]) for c in key for a in ACTIVITIES],
    )
    add("activity real, all passages and activities",
        [(rate(one[c], a) == CONFIRMED, rate(two[c], a) == CONFIRMED) for c in key for a in ACTIVITIES])  # fmt: skip
    for stratum in ("application", "comparison"):
        mine = [(c, TARGETS[row["name"]]) for c, row in key.items() if row["stratum"] == stratum]
        add(
            f"target confirmed, {stratum}",
            [(rate(one[c], t) == CONFIRMED, rate(two[c], t) == CONFIRMED) for c, t in mine],
        )
    shared = [(one[c][a][1], two[c][a][1]) for c in key for a in ACTIVITIES if a in one[c] and a in two[c]]
    add("lines show the step, where both marked it", [(x == "step", y == "step") for x, y in shared])
    b.write_csv(HERE / "tables" / "blind_agreement.csv", rows)
    table = Counter(
        (rate(one[c], TARGETS[k["name"]]), rate(two[c], TARGETS[k["name"]]), k["stratum"])
        for c, k in key.items()
        if k["name"] in TARGETS
    )
    b.write_csv(HERE / "tables" / "blind_verdict_table.csv", [{"stratum": s, "first": x, "second": y, "passages": n} for (x, y, s), n in sorted(table.items())])  # fmt: skip
    b.write_csv(
        HERE / "blind" / "disputed.csv",
        [{"code": c, "packet": key[c]["packet"]} for c in key if one[c] != two[c]],
    )


def run_settle() -> None:
    key = read_key()
    disputed = frozenset(row["code"] for row in b.read_csv(HERE / "blind" / "disputed.csv"))
    readers = [
        read_reader("first", frozenset(key)),
        read_reader("second", frozenset(key)),
        read_reader("third", disputed),
    ]
    rows = []
    for code, row in key.items():
        seen = [reader[code] for reader in readers if code in reader]
        target = TARGETS.get(row["name"], "none")
        verdicts = [rate(answer, target) for answer in seen]
        depths = [answer[target][1] for answer in seen if rate(answer, target) == CONFIRMED]
        verdict = settle(verdicts) if target != "none" else "not selected"
        others = Counter(a for answer in seen for a in answer if a != target and answer[a][0] == "real")
        rows.append({"code": code, "stratum": row["stratum"], "name": row["name"], "verdict": verdict, "readers": len(seen),
                     "how_far": Counter(depths).most_common(1)[0][0] if verdict == CONFIRMED else "not_applicable",
                     "other_activities_found_by_two": "|".join(sorted(a for a, n in others.items() if n > 1)) or "none"})  # fmt: skip
    b.write_csv(HERE / "blind" / "verdicts.csv", rows)
    write_precision([row for row in rows if row["stratum"] == "application"], rows)


def write_precision(mine: Sequence[Mapping[str, object]], rows: Sequence[Mapping[str, object]]) -> None:
    selection = b.read_csv(HERE / "selection.csv")
    archive = Counter(row["application"] for row in selection)
    part = Counter(row["application"] for row in selection if row["part"] == b.VALIDATION)
    counts = {name: (sum(x["name"] == name and x["verdict"] == CONFIRMED for x in mine), sum(x["name"] == name for x in mine))
              for name in sorted({str(x["name"]) for x in mine})}  # fmt: skip
    table = []
    for name, (n_yes, n) in counts.items():
        verdicts = Counter(str(x["verdict"]) for x in mine if x["name"] == name)
        depth = Counter(str(x["how_far"]) for x in mine if x["name"] == name)
        table.append({"application": name, "passages": n, CONFIRMED: n_yes, FALSE: verdicts[FALSE], INSUFFICIENT: verdicts[INSUFFICIENT],
                      "confirmed_step": depth["step"], "confirmed_thing_only": depth["thing_only"],
                      "hits_in_validation_part": part[name], "hits_in_archive": archive[name]})  # fmt: skip
    b.write_csv(HERE / "tables" / "blind_by_application.csv", table)
    out = []
    groups = {
        "main applications": [n for n in counts if n not in APART],
        "all eleven applications": list(counts),
    }
    for group, names in groups.items():
        n_yes, n = (sum(counts[x][i] for x in names) for i in (0, 1))
        unclear = sum(x["name"] in names and x["verdict"] == INSUFFICIENT for x in mine)
        low, high = r.calc_wilson(n_yes, n)
        out.append(
            {
                "group": group,
                "estimate": "unweighted",
                "passages": n,
                "precision": n_yes / n,
                "low": low,
                "high": high,
            }
        )
        low, high = r.calc_wilson(n_yes + unclear, n)
        out.append(
            {
                "group": group,
                "estimate": "unweighted, insufficient counted as right",
                "passages": n,
                "precision": (n_yes + unclear) / n,
                "low": low,
                "high": high,
            }
        )
        for label, hits in (
            ("weighted by hits, validation part", part),
            ("weighted by hits, archive: assumes long and old series alike", archive),
        ):
            point, low, high = calc_weighted({x: counts[x] for x in names}, hits)
            out.append(
                {
                    "group": group,
                    "estimate": label,
                    "passages": n,
                    "precision": point,
                    "low": low,
                    "high": high,
                }
            )
    controls = [x for x in rows if x["stratum"] == "comparison"]
    n_yes = sum(x["verdict"] == CONFIRMED for x in controls)
    low, high = r.calc_wilson(n_yes, len(controls))
    out.append(
        {
            "group": "comparisons without genetics",
            "estimate": "unweighted",
            "passages": len(controls),
            "precision": n_yes / len(controls),
            "low": low,
            "high": high,
        }
    )
    b.write_csv(
        HERE / "tables" / "blind_precision.csv",
        [{k: f"{v:.3f}" if isinstance(v, float) else v for k, v in row.items()} for row in out],
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("step", choices=("agree", "settle"))
    {"agree": run_agree, "settle": run_settle}[parser.parse_args().step]()
