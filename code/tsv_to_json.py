"""One-off conversion of the curated TSV into one JSON file per title.

Usage:
    uv run code/tsv_to_json.py [--tsv PATH] [--out DIR]
                                  [--original-rev REV] [--force]

Rows present in the curator's original list (git revision --original-rev) get
origin "curator" for their description and classifications; rows added later
(by AI agents) get origin "ai", reviewed "no". In curator rows a blank
"genetista nazi" cell means "no"; any other blank classification cell means
"not_classified".

A row is an episode if and only if its IMDb ID is in EPISODES below (rows whose
title looks like an episode but are not listed there trigger a warning).

After the conversion, works/entries/ is the source of truth. The script refuses
to overwrite existing JSON files unless --force is given.
"""

import argparse
import csv
import io
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TSV = ROOT / "source_data" / "genetic_movies_and_shows.tsv"
DEFAULT_OUT = ROOT / "works" / "entries"
ORIGINAL_REV = "296d91c"
TSV_REPO_PATH = "source_data/genetic_movies_and_shows.tsv"
# Curator rows whose IMDb ID was missing or wrong in the original list and was
# corrected during cleaning (Pokémon: The First Movie, Buffy "Go Fish", Gav-n,
# Divergent: Allegiant).
CORRECTED_CURATOR_IDS = {"tt0190641", "tt0533431", "tt1805236", "tt3410834"}
# The TSV has no documentary column. Three Identical Strangers, Human Nature,
# Unnatural Selection, I'll Be Gone in the Dark, The Innocence Files,
# Our Father, Make People Better.
DOCUMENTARY_IDS = {"tt7664504", "tt9612680", "tt11063952", "tt8259114", "tt11958922", "tt19704638", "tt19298844"}

COLUMNS = [
    "year", "title_es", "title_original", "type", "imdb", "filmaffinity", "description",
    "intent", "causes_harm", "serves_establishment", "clearly_positive", "nazi",
]
# Single-episode entries: episode IMDb ID -> (series IMDb ID, series title,
# season, episode number, episode title). Checked against Wikidata.
EPISODES = {
    "tt0708447": ("tt0060028", "Star Trek: The Original Series", 1, 22, "Space Seed"),
    "tt0708806": ("tt0092455", "Star Trek: The Next Generation", 5, 13, "The Masterpiece Society"),
    "tt0708527": ("tt0106145", "Star Trek: Deep Space Nine", 5, 16, "Doctor Bashir, I Presume?"),
    "tt0533431": ("tt0118276", "Buffy the Vampire Slayer", 2, 20, "Go Fish"),
    "tt0701092": ("tt0096697", "The Simpsons", 11, 5, "E-I-E-I-(Annoyed Grunt)"),
    "tt0394914": ("tt0112178", "Star Trek: Voyager", 7, 12, "Lineage"),
    "tt0582444": ("tt0106004", "Frasier", 10, 13, "Lilith Needs a Favor"),
    "tt0572179": ("tt0244365", "Star Trek: Enterprise", 4, 4, "Borderland"),
    "tt0640319": ("tt0212671", "Malcolm in the Middle", 5, 19, "Experiment"),
    "tt0702986": ("tt0279600", "Smallville", 4, 17, "Onyx"),
    "tt18971274": ("tt12327578", "Star Trek: Strange New Worlds", 2, 2, "Ad Astra per Aspera"),
    "tt5710974": ("tt2085059", "Black Mirror", 4, 1, "USS Callister"),
}
TYPE_MAP = {"película": "film", "serie": "series"}
INTENT_MAP = {"dañinas": "harmful", "beneficiosas": "beneficial", "mixtas": "mixed"}
YES_NO_MAP = {"sí": "yes", "si": "yes", "no": "no"}
EPISODE_RE = re.compile(r"\b(episodio|episode|temporada \d+|season \d+|S\d+E\d+)\b", re.IGNORECASE)
IMDB_ID_RE = re.compile(r"\btt\d{7,8}\b")
FA_ID_RE = re.compile(r"filmaffinity\.com/\w+/film(\d+)\.html")


class RowError(Exception):
    pass


def read_tsv(text: str) -> list[dict[str, str]]:
    reader = csv.reader(io.StringIO(text), delimiter="\t", quoting=csv.QUOTE_NONE)
    next(reader)  # Spanish header
    rows = []
    for line_no, fields in enumerate(reader, start=2):
        if not any(f.strip() for f in fields):
            continue
        if len(fields) != len(COLUMNS):
            raise RowError(f"line {line_no}: expected {len(COLUMNS)} fields, got {len(fields)}")
        row = {k: v.strip() for k, v in zip(COLUMNS, fields)}
        row["line"] = str(line_no)
        rows.append(row)
    return rows


def normalize_title(title: str) -> str:
    title = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "", title)


def imdb_id_of(row: dict[str, str]) -> str:
    match = IMDB_ID_RE.search(row["imdb"])
    if not match:
        raise RowError(f"no IMDb ID in {row['imdb']!r}")
    return match.group(0)


def original_keys(rev: str) -> tuple[set[str], set[str]]:
    """IMDb IDs and normalized original titles of the curator's original list."""
    text = subprocess.run(
        ["git", "show", f"{rev}:{TSV_REPO_PATH}"], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout
    ids, titles = set(), set()
    for row in read_tsv(text):
        if m := IMDB_ID_RE.search(row["imdb"]):
            ids.add(m.group(0))
        titles.add(normalize_title(row["title_original"]))
    return ids, titles


def text_value(text: str, origin: str) -> dict:
    return {"text": text, "origin": origin, "reviewed": "yes" if origin == "curator" else "no", "sources": []}


def classified(value: str, origin: str) -> dict:
    return {"value": value, "origin": origin, "reviewed": "yes" if origin == "curator" else "no"}


def convert_classification(cell: str, mapping: dict[str, str], origin: str, blank: str, column: str):
    if not cell:
        return classified(blank, origin) if blank != "not_classified" else "not_classified"
    value = mapping.get(cell.lower())
    if value is None:
        raise RowError(f"unknown value {cell!r} in column {column!r}")
    return classified(value, origin)


def convert_row(row: dict[str, str], is_curator: bool) -> dict:
    imdb_id = imdb_id_of(row)
    origin = "curator" if is_curator else "ai"

    if not row["year"].isdigit():
        raise RowError(f"bad year {row['year']!r}")
    kind = TYPE_MAP.get(row["type"].lower())
    if kind is None:
        raise RowError(f"unknown type {row['type']!r}")

    title = {"original": row["title_original"], "es": row["title_es"], "en": row["title_original"]}
    episode = "not_applicable"
    info = EPISODES.get(imdb_id)
    if info is None and kind == "series" and EPISODE_RE.search(f"{row['title_es']} {row['title_original']}"):
        print(f"warning: line {row['line']} ({row['title_original']}) looks like an episode "
              f"but {imdb_id} is not in EPISODES; treated as a series", file=sys.stderr)
    if info is not None:
        if kind != "series":
            raise RowError(f"{imdb_id} is in EPISODES but its type is {row['type']!r}, not 'serie'")
        kind = "episode"
        episode = {
            "series_imdb_id": info[0],
            "series_title": info[1],
            "season": info[2],
            "number": info[3],
        }
        # Spanish episode titles are unknown; the description agents can correct them.
        title = {"original": info[4], "es": info[4], "en": info[4]}

    fa = FA_ID_RE.search(row["filmaffinity"])
    if row["filmaffinity"] and not fa:
        raise RowError(f"bad FilmAffinity URL {row['filmaffinity']!r}")

    # Only the curator's own descriptions become curator notes. One-liners written by
    # AI agents for new rows are dropped: the description agents write plot and
    # genetics_summary from scratch with sources.
    if not is_curator:
        curator_note_es = "not_applicable"
    elif row["description"]:
        curator_note_es = text_value(row["description"], "curator")
    else:
        curator_note_es = "pending"

    nazi_blank = "no" if is_curator else "not_classified"
    return {
        "imdb_id": imdb_id,
        "type": kind,
        "documentary": "yes" if imdb_id in DOCUMENTARY_IDS else "no",
        "year": int(row["year"]),
        "title": title,
        "episode": episode,
        "links": {
            "imdb": f"https://www.imdb.com/title/{imdb_id}/",
            "filmaffinity": f"https://www.filmaffinity.com/es/film{fa.group(1)}.html" if fa else "pending",
        },
        "curator_note": {"es": curator_note_es, "en": "pending" if curator_note_es != "not_applicable" else "not_applicable"},
        "plot": {"en": "pending", "es": "pending"},
        "genetics_summary": {"en": "pending", "es": "pending"},
        "themes": "pending",
        "classification": {
            "geneticist_intent": convert_classification(row["intent"], INTENT_MAP, origin, "not_classified", "intent"),
            "action_causes_harm": convert_classification(row["causes_harm"], YES_NO_MAP, origin, "not_classified", "causes_harm"),
            "geneticist_serves_establishment": convert_classification(row["serves_establishment"], YES_NO_MAP, origin, "not_classified", "serves_establishment"),
            "consequences_clearly_positive": convert_classification(row["clearly_positive"], YES_NO_MAP, origin, "not_classified", "clearly_positive"),
            "nazi_geneticist": convert_classification(row["nazi"], YES_NO_MAP, origin, nazi_blank, "nazi"),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tsv", type=Path, default=DEFAULT_TSV)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--original-rev", default=ORIGINAL_REV)
    parser.add_argument("--force", action="store_true", help="overwrite existing JSON files")
    args = parser.parse_args()

    rows = read_tsv(args.tsv.read_text(encoding="utf-8"))
    orig_ids, orig_titles = original_keys(args.original_rev)

    entries, errors, ai_rows = {}, [], []
    for row in rows:
        label = f"line {row['line']} ({row['title_original'] or row['title_es']})"
        try:
            imdb_id = imdb_id_of(row)
            is_curator = (imdb_id in orig_ids or imdb_id in CORRECTED_CURATOR_IDS
                          or normalize_title(row["title_original"]) in orig_titles)
            entry = convert_row(row, is_curator)
        except RowError as exc:
            errors.append(f"{label}: {exc}")
            continue
        if imdb_id in entries:
            errors.append(f"{label}: duplicate IMDb ID {imdb_id}")
            continue
        if not is_curator:
            ai_rows.append(label)
        entries[imdb_id] = entry

    if errors:
        print(f"{len(errors)} row(s) could not be converted; nothing written:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    args.out.mkdir(parents=True, exist_ok=True)
    existing = [i for i in entries if (args.out / f"{i}.json").exists()]
    if existing and not args.force:
        print(f"{len(existing)} JSON file(s) already exist in {args.out}; use --force to overwrite.", file=sys.stderr)
        return 1

    for imdb_id, entry in entries.items():
        (args.out / f"{imdb_id}.json").write_text(
            json.dumps(entry, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Wrote {len(entries)} files to {args.out}")
    print(f"{len(ai_rows)} row(s) treated as AI-added (not in the curator's original list):")
    for label in ai_rows:
        print(f"  - {label}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
