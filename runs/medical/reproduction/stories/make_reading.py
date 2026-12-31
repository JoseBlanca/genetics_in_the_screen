"""List the stories on assisted reproduction of each series of run_c, for two blind readers to judge.

    uv run runs/medical/reproduction/stories/make_reading.py

Reads the story table of each series' enrichment and writes here `stories.json` (one record per row whose field is
reproductive, with an id) and `part1.md`, `part2.md`, the same rows for the readers, with the note that follows the table.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parents[3] / "runs/shared/run_c"
N_PARTS = 2


def read_section(imdb_id: str) -> str:
    text = (RUN / "dossiers" / f"{imdb_id}.enrichment.md").read_text(encoding="utf-8")
    found = re.search(r"\n## [^\n]*stories[^\n]*\n(.*?)(?=\n## )", text, re.DOTALL | re.IGNORECASE)
    if found is None:
        msg = f"{imdb_id}: no section with the stories"
        raise ValueError(msg)
    return found.group(1).strip()


def main() -> None:
    works = json.loads((RUN / "works.json").read_text(encoding="utf-8"))["works"]
    series = [w for w in works if w["type"] == "series"]
    records, blocks = [], []
    for work in series:
        lines = read_section(work["imdb_id"]).split("\n")
        rows = [line for line in lines if line.startswith("|")][2:]
        note = "\n".join(line for line in lines if line and not line.startswith("|"))
        block = [f"## {work['imdb_id']} {work['title']}", ""]
        kept = [r for r in rows if "reproductive" in r.split("|")[2]]
        for number, row in enumerate(kept, 1):
            cells = [c.strip() for c in row.strip().strip("|").split("|")]
            story_id = f"{work['imdb_id']}-{number:02d}"
            records.append(
                {
                    "story": story_id,
                    "imdb_id": work["imdb_id"],
                    "title": work["title"],
                    "what": cells[0],
                    "field": cells[1],
                    "kind": cells[2],
                    "episodes": cells[3],
                    "dossiers": cells[4] if len(cells) > 4 else "not_stated",  # noqa: PLR2004
                }
            )
            block.append(f"- **{story_id}** ({cells[2]}; {cells[3]}): {cells[0]}")
        block += ["" if kept else "(no row of the field)", f"Note: {note}", ""]
        blocks.append("\n".join(block))
        print(work["imdb_id"], work["title"], len(rows), "rows,", len(kept), "of the field")
    (HERE / "stories.json").write_text(json.dumps(records, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for part in range(N_PARTS):
        (HERE / f"part{part + 1}.md").write_text("\n".join(blocks[part::N_PARTS]), encoding="utf-8")
    print(len(records), "stories in", len(series), "series")


if __name__ == "__main__":
    main()
