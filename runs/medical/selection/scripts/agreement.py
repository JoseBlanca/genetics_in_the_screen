"""How the model's answers of the pilot compare with the second reader's.

    uv run runs/medical/selection/scripts/agreement.py

Two comparisons: with the readings made before seeing the model's answers (pilot/blind_reading.tsv), and with the
labels after the review of its answers (pilot/reviewed.tsv; titles not there were accepted as the model had them).
The second is not independent: the reviewer saw the answers. Writes pilot/agreement.tsv.
"""

import csv
import json
from collections import Counter

from frame import OUT

PILOT = OUT / "pilot"
KINDS = {"medicine": "medical", "psychiatry": "psychiatric", "psychology": "psychological", "mind, not stated": "mind_not_stated",
         "vets": "veterinary", "DNA": "plot_point"}


def read_table(name: str) -> dict[tuple[str, str], frozenset]:
    with open(PILOT / name, encoding="utf-8", newline="") as f:
        return {(r["imdb"], r["task"]): frozenset((r.get("labels") or r.get("drives") or "").split("|")) for r in csv.DictReader(f, delimiter="\t")}


def main() -> None:
    model = {}
    for task in ("acts", "dna"):
        for line in (PILOT / f"qwen_{task}.jsonl").read_text(encoding="utf-8").splitlines():
            a = json.loads(line)
            model[a["imdb"], task] = frozenset(a["driving_kinds"] if task == "acts" else [a["identification"]])
    sampled = set()
    for task in ("acts", "dna"):
        with open(PILOT / f"sample_{task}.tsv", encoding="utf-8", newline="") as f:
            sampled |= {(r["imdb"], task) for r in csv.DictReader(f, delimiter="\t")}
    model = {k: v for k, v in model.items() if k in sampled}
    lines = ["compared with\tkind\tboth yes\tonly the model yes\tonly the reader yes\tboth no\tonly the model\tonly the reader"]
    for name, reader in (("blind", read_table("blind_reading.tsv")), ("review", model | read_table("reviewed.tsv"))):
        for kind, label in KINDS.items():
            task = "dna" if kind == "DNA" else "acts"
            cells, ids = Counter(), {(True, False): [], (False, True): []}
            for key in reader.keys() & model.keys():
                if key[1] == task:
                    pair = (label in model[key], label in reader[key])
                    cells[pair] += 1
                    if pair in ids:
                        ids[pair].append(key[0])
            lines.append(f"{name}\t{kind}\t{cells[True, True]}\t{cells[True, False]}\t{cells[False, True]}\t{cells[False, False]}\t"
                         + " ".join(sorted(ids[True, False])) + "\t" + " ".join(sorted(ids[False, True])))
    text = "\n".join(lines) + "\n"
    (PILOT / "agreement.tsv").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
