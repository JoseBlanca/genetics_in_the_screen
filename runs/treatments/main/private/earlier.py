"""Why the figures differ from R006's earlier ones: the same works, both codings. Run: uv run runs/treatments/main/private/earlier.py
Writes results/earlier.csv (field, step, works in each coding, mean values). Also the kept and the excluded genetic series on the earlier data."""
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[3] / "runs/explore/comparable_care")]
import csv  # noqa: E402

import analyse as N  # noqa: E402

own = sys.modules.pop("analyse")
sys.path.remove(str(HERE))
import importlib.util  # noqa: E402

spec = importlib.util.spec_from_file_location("old", HERE.parents[3] / "runs/explore/comparable_care/analyse.py")
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def mean(x):
    x = list(x)
    return sum(x) / len(x) if x else float("nan")


def main():
    new, ws = N.read_run(), old.works()
    out_ids = {r["imdb_id"] for r in csv.DictReader((HERE / "excluded.csv").open(encoding="utf-8"))}
    rows = []
    for new_step, old_step, name in ((1, 0, "helped, no harm"), (2, 1, "+ nobody else pays")):
        got, _, _ = N.select(new, step=new_step)
        before = {(f, i): v[3] for f, d in old.shares(ws, old_step)[0].items() for i, v in d.items()}
        for f in N.FIELDS:
            a = {i: v for (g, i), v in before.items() if g == f}
            kept = {i: v for i, v in a.items() if (f, i) in new}
            b = {i: v for (g, i), v in got.items() if g == f}
            both = sorted(kept.keys() & b.keys())
            rows.append((name, f, len(a), N.pct(mean(a.values())), len(kept), N.pct(mean(kept.values())), len(b), N.pct(mean(b.values())), len(both), N.pct(mean(kept[i] for i in both)), N.pct(mean(b[i] for i in both)),
                         len(kept) - len(both), N.pct(mean(v for i, v in kept.items() if i not in b)), len(b) - len(both), N.pct(mean(v for i, v in b.items() if i not in kept))))
        x = [v for (f, i), v in before.items() if f == "genetics" and i in out_ids]
        print(name, "excluded genetic series, earlier data:", len(x), N.pct(mean(x)), "; kept series:", *(lambda y: (len(y), N.pct(mean(y))))([v for (f, i), v in before.items() if f == "genetics" and i not in out_ids and new.get((f, i), {}).get("series")]))
    N.write("earlier.csv", ("circumstances", "field", "works_before", "before", "before_kept_works", "before_kept", "works_now", "now", "in_both", "both_before", "both_now", "only_before", "only_before_value", "only_now", "only_now_value"), rows)
    # Why a work of genetics or medicine that had nobody paying before has a payer now, and the reverse.
    for f in N.FIELDS:
        c = Counter()
        for (g, i), w in new.items():
            if g == f and ws[f, i]["acts"]:
                mine = [t for t in w["treatments"] if N.belongs(t, f, w["acts"]) and N.qualifies(t, 1)]
                if mine:
                    c["before " + old.payer(ws[f, i]), "now " + ("nobody" if any(N.qualifies(t) for t in mine) else "+".join(sorted({N.others_pay(t) for t in mine})))] += 1
        print(f, "(before: the worst payer of the whole work; now: nobody, if at least one qualifying treatment has no payer)", dict(c))


if __name__ == "__main__":
    main()
