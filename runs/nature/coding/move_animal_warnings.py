"""Move the settled `other` warnings about animals in research to F2 (runs/medical/decisions.md, 16).

    uv run runs/nature/coding/move_animal_warnings.py

The curator added F2 on 2026-12-27, after these five medical works were settled with the same warning in the coder's own
words. Only the code, its free sentence and the sufferers change (`animals` did not exist either); each entry was read by
the session. Stops if an entry is not as expected, so it runs once.
"""

import json
from pathlib import Path

CODINGS = Path(__file__).resolve().parents[2] / "shared/codings"
MOVED = {
    "tt0167360": "Animals will be made to suffer and put at risk of death in experiments done for people's benefit.",
    "tt0345177": "Medical research will make animals suffer and die for human ends",
    "tt0557327": "Researchers will make animals suffer and die for the sake of human medicine",
    "tt1185952": "Research will make animals suffer and die for its ends",
    "tt15574988": "Animals will be made to suffer for the sake of research",
}


def main() -> None:
    for imdb_id, sentence in MOVED.items():
        path = CODINGS / imdb_id / "warnings.json"
        text = path.read_text(encoding="utf-8")
        coding = json.loads(text)
        found = [entry for entry in coding["entries"] if entry["other_warning"] == sentence]
        if len(found) != 1 or found[0]["sufferers"] != "subjects":
            msg = f"{path}: expected one entry {sentence!r} with sufferers 'subjects', found {len(found)}"
            raise ValueError(msg)
        found[0] |= {"warning": "F2", "other_warning": "not_applicable", "sufferers": "animals"}
        path.write_text(json.dumps(coding, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(imdb_id, "moved to F2")


if __name__ == "__main__":
    main()
