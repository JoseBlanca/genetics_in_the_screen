"""R013: how much of the files the recognition coders read is set aside for scientists, and how much for beings.

Measures the section "How each person doing genetic or scientific work is presented" in the enrichments of the works
in the being coding and in all episode dossiers. Writes asymmetry.csv and prints the counts.
"""

import re
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
DOSSIERS = ROOT / "works/dossiers"
SECTION = "How each person doing genetic or scientific work is presented"
SIGNS = ["perspective", "wishes", "suffering", "relationships", "loss", "welfare"]


def sections(path: Path) -> dict[str, int]:
    """Words under each level-2 heading, without web addresses. Text before the first heading is under ''."""
    counts, heading = {"": 0}, ""
    for line in re.sub(r"https?://\S+", " ", path.read_text(encoding="utf-8")).splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
            counts.setdefault(heading, 0)
        else:
            counts[heading] += len(line.split())
    return counts


def main() -> None:
    beings = pd.read_csv(ROOT / "runs/beings/results/main/beings_first_coding.csv", keep_default_na=False)
    works = sorted(beings["imdb_id"].unique())
    rows, headings, absent = [], set(), []
    files = [("enrichment", DOSSIERS / f"{i}.enrichment.md") for i in works]
    files += [("episode dossier", path) for path in sorted((DOSSIERS / "episodes").glob("tt*.md"))]
    for kind, path in files:
        if not path.exists():
            absent.append(path.name)
            continue
        counts = sections(path)
        headings |= set(counts)
        rows.append([kind, path.name.split(".")[0], sum(counts.values()), counts.get(SECTION, 0), SECTION in counts])
    table = pd.DataFrame(rows, columns=["kind", "imdb_id", "words", "words_on_scientists", "has_section"])
    table["share"] = (table["words_on_scientists"] / table["words"]).round(4)
    table.to_csv(HERE / "asymmetry.csv", index=False, lineterminator="\n")

    print(f"works in the being coding: {len(works)}; without an enrichment: {len(absent)}")
    for kind, group in table.groupby("kind"):
        share = group["share"]
        print(f"{kind}: n={len(group)}, with the section {group['has_section'].sum()}, share mean {share.mean():.3f}, "
              f"median {share.median():.3f}, quartiles {share.quantile(0.25):.3f}-{share.quantile(0.75):.3f}, "
              f"over all words {group['words_on_scientists'].sum() / group['words'].sum():.3f}")
    print("headings:", sorted(headings))
    print(f"beings: {len(beings)}; told:", beings["told"].value_counts().to_dict())
    for sign in SIGNS:
        print(sign, beings[sign].value_counts().to_dict())
    print("R1", beings["R1"].value_counts().to_dict())


if __name__ == "__main__":
    main()
