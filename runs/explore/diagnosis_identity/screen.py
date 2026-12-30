"""Coverage and word screen of the two split samples (R008). Reads the two settled.csv and the main packets; reads no portrayal.
Writes coverage.csv (one row per work, with screen group) and passages.txt (every line that matched). Run: uv run runs/explore/diagnosis_identity/screen.py"""

import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FIELDS = ("psychiatry", "psychology")
# A label said of a person, or a diagnosis as such.
LABEL = re.compile(
    r"diagnos|schizo|psychopath|sociopath|psychotic|psychosis|paranoi|bipolar|manic|borderline|autis|asperger|personality disorder|multiple personalit|split personalit|dissociative|"
    r"obsessive|\bOCD\b|\bPTSD\b|post-traumatic|shell.?shock|hysteri|neuro(?:sis|tic)|depress(?:ion|ive|ed)|narcissis|amnesi|delusion|dementia|alzheimer|anorexi|bulimi|addict|tourette|"
    r"mentally ill|mental illness|mentally|insan(?:e|ity)|mad(?:man|ness|woman)?\b|craz(?:y|ier)|lunatic|incurable|untreatable|phobi|disorder|syndrome",
    re.IGNORECASE,
)
# A self, a future or a fate.
SELF = re.compile(
    r"\bI(?:'m| am| was)\b|who (?:I|he|she|they) (?:am|is|are|was)|identity|\bmyself|himself|herself|normal|freak|monster|destin|\bfate\b|doomed|inherit|heredit|runs in|never (?:be|get|marry|have|leave)|"
    r"\bcure|recover|future|forever|for life|rest of (?:my|his|her)|hopeless|accept|refus|den(?:y|ies|ied)|label|stigma|leave[s]? the (?:hospital|asylum)|children|suicide|kills? (?:him|her)self",
    re.IGNORECASE,
)


def read_frame():
    """imdb_id -> title, year and the fields it was sampled for. Portrayal columns are not kept."""
    frame = {}
    for field in FIELDS:
        path = ROOT / f"runs/{field}_split/private/results/settled.csv"
        with path.open(encoding="utf-8") as handle:
            ids = []
            for row in csv.DictReader(handle):
                work = frame.setdefault(row["imdb_id"], {"title": row["title"], "year": row["year"], "fields": []})
                work["fields"].append(field)
                ids.append(row["imdb_id"])
        if len(ids) != len(set(ids)):
            message = f"duplicate imdb_id in {path}"
            raise ValueError(message)
        print(field, len(ids), "works")
    return frame


def read_lines(imdb_id, field):
    packet = ROOT / f"runs/{field}_split/main/packets/{imdb_id}"
    for name in ("summary.md", "enrichment.md"):
        for number, line in enumerate((packet / name).read_text(encoding="utf-8").splitlines(), 1):
            yield name, number, line


def main():
    frame = read_frame()
    rows, text = [], []
    for imdb_id, work in sorted(frame.items()):
        field = work["fields"][0]
        packet = ROOT / f"runs/{field}_split/main/packets/{imdb_id}"
        lines = list(read_lines(imdb_id, field))
        # Both patterns in one sentence, quotes and list items included.
        hits = [(n, i, s) for n, i, line in lines for s in re.split(r"(?<=[.!?\"])\s+(?=[A-Z\"\[])", line) if LABEL.search(s) and SELF.search(s) and not line.startswith(("<!--", "Sources used"))]
        label = any(LABEL.search(line) for _, _, line in lines)
        group = "screen_positive" if len(hits) >= 2 else "one_sentence" if hits else "label_only" if label else "no_label"
        pilot = [f for f in work["fields"] if (ROOT / f"runs/{f}_split/pilot/packets/{imdb_id}").exists()]
        rows.append({
            "imdb_id": imdb_id, "title": work["title"], "year": work["year"], "fields": "|".join(work["fields"]),
            "summary": (packet / "summary.md").exists(), "enrichment": (packet / "enrichment.md").exists(), "episodes": len(list(packet.glob("episodes/*.md"))),
            "in_pilot": "|".join(pilot) or "none",
            "packet_kb": round(sum((packet / n).stat().st_size for n in ("summary.md", "enrichment.md")) / 1000, 1), "sentences_matched": len(hits), "screen": group, "packet": str(packet.relative_to(ROOT)),
        })
        text.append(f"\n## {imdb_id} {work['title']} ({work['year']}) {'|'.join(work['fields'])} {group}\n" + "\n".join(f"{n[0]}{i}: {s}" for n, i, s in hits))
    with (HERE / "coverage.csv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.DictWriter(handle, fieldnames=list(rows[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    (HERE / "passages.txt").write_text("\n".join(text) + "\n", encoding="utf-8")
    counts = {}
    for row in rows:
        for key in (("screen", row["screen"]), ("fields", row["fields"]), ("pilot", row["in_pilot"])):
            counts[key] = counts.get(key, 0) + 1
    print(len(rows), "unique works", counts)


if __name__ == "__main__":
    main()
