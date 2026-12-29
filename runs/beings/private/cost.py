"""What each design would cost for the 416 works, from the validation's sessions. The unit is the session's own cost at list price (`total_cost_usd`), used only as a measure of size;
the share of a week is worked out from it with WEEK_PER_UNIT, read from the usage before and after the validation. Run: uv run runs/beings/private/cost.py [WEEK_PER_UNIT]"""
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WORKS, BATCH = 416, 10
DESIGNS = {  # sessions per batch of ten works: (standing, events, both in one)
    "both sheets by one coder, once": (0, 0, 1),
    "both sheets by one coder, two coders per work": (0, 0, 2),
    "two separate coders (one per sheet), once": (1, 1, 0),
    "the same, a third of the works coded twice": (4 / 3, 4 / 3, 0),
    "two separate coders, everything coded twice": (2, 2, 0),
}


def main():
    cost, minutes = {}, {}
    for path in sorted((HERE.parent / "val/logs").glob("*.json")):
        if not path.read_text(encoding="utf-8").strip():
            continue
        d, kind = json.loads(path.read_text(encoding="utf-8")), path.name.split("-")[0]
        cost.setdefault(kind, []).append(d["total_cost_usd"])
        minutes.setdefault(kind, []).append(d["duration_ms"] / 60000)
    for k in cost:
        print(f"{k}: {len(cost[k])} sessions, mean cost {statistics.mean(cost[k]):.2f} (from {min(cost[k]):.2f} to {max(cost[k]):.2f}), {statistics.mean(minutes[k]):.1f} minutes")
    print(f"the validation: {sum(map(sum, cost.values())):.1f}")
    week = float(sys.argv[1]) if len(sys.argv) > 1 else None
    batches = math.ceil(WORKS / BATCH)
    for name, (s, e, j) in DESIGNS.items():
        n = [math.ceil(x * batches) for x in (s, e, j)]
        total = sum(x * statistics.mean(cost[k]) for x, k in zip(n, ("standing", "events", "joint"), strict=True) if x)
        print(f"{name}: {sum(n)} sessions, cost {total:.0f}" + (f", {100 * total * week:.0f}% of a week" if week else ""))


if __name__ == "__main__":
    main()
