"""Put the curator's ruling on germs used as weapons into the coder sheets that lack it.

Usage: python3 runs/codification/germ_ruling.py {facts,conflicts,judgements}
Asked for by the curator, 2026-12-24. Judgements waits until batch 6 is settled: its analysts read that sheet.
Afterwards the shared sheets are built again (runs/shared/sheets/CHANGES.md).
"""
import sys
from pathlib import Path

SHEETS = Path(__file__).resolve().parents[2] / "docs/agent_docs/sheets"
EDITS = {
    "facts": ("facts.md", "so that without it the episode would tell another story; a scene or a line is not enough.",
              " A germ that is made or developed, or a natural germ that is developed, held or deployed as a weapon, is a"
              " genetic act here too, even when no gene is mentioned (§5.4); a natural outbreak is not [R 2026-12-22]."),
    "conflicts": ("B/conflicts.md", "a made or altered cause in the background is on (an engineered virus behind a zombie world).",
                  " A germ that is made or developed, or a natural germ that is developed, held or deployed as a weapon, counts"
                  " as a genetic act, and the harm of its spread and use is on, even when no gene is mentioned; a natural"
                  " outbreak is not (facts sheet §5.4) [R 2026-12-22]."),
    "judgements": ("B/judgements.md", "releasing an engineered virus on people)",
                   ", and so does developing, holding or deploying a germ as a weapon, natural germs included, even when no"
                   " gene is mentioned (facts sheet §5.4) [R 2026-12-22]"),
}


def main():
    name, anchor, new = EDITS[sys.argv[1]]
    path = SHEETS / name
    text = path.read_text(encoding="utf-8")
    if new.strip() in text:
        sys.exit(f"{name}: already has it")
    if text.count(anchor) != 1:
        sys.exit(f"{name}: the anchor is there {text.count(anchor)} times")
    path.write_text(text.replace(anchor, anchor + new), encoding="utf-8")
    print(f"{name}: added")


if __name__ == "__main__":
    main()
