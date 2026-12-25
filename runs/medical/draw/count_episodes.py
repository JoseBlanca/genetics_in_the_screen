"""How many files each drawn series had in the draw: uv run runs/medical/draw/count_episodes.py  (writes episodes.json)."""

import json
import sys
from collections import Counter

from readings import DRAW, ROOT, load_sample

sys.path.insert(0, str(ROOT / "runs/medical/selection/scripts"))
from sample_pilot import read_scores  # noqa: E402


def main() -> None:
    trial = json.loads((ROOT / "runs/medical/trial_works.json").read_text(encoding="utf-8"))
    excluded = {i for i in json.dumps(trial).replace('"', " ").replace(",", " ").split() if i.startswith("tt")}
    count = Counter(r["unit"] for r in read_scores() if r["imdb"] not in excluded and r["year"].isdigit())
    units = sorted({row["unit"] for row in load_sample()})
    (DRAW / "episodes.json").write_text(json.dumps({u: count[u] for u in units}, indent=1) + "\n", encoding="utf-8")
    print(len(units), "units,", sum(count[u] > 1 for u in units), "with several files; smallest", min(count[u] for u in units))
    print("files", sum(count.values()), "units", len(count))


if __name__ == "__main__":
    main()
