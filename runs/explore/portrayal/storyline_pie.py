"""Exploration: the portrayal pie by storyline, with the pilot pies' drawing code. Reads
storylines_portrayal.csv (written by storylines.py: after the revisers' portrayal changes, not settled).
Plain counts. Run: uv run runs/explore/portrayal/storyline_pie.py"""
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code/analysis"))
import pilot_pies as P  # noqa: E402

HERE = Path(__file__).parent
s = pd.read_csv(HERE / "storylines_portrayal.csv", dtype=str, keep_default_na=False)
counted, _ = P.count_values(s["portrayal"], P.PORTRAYAL_SLICES, P.PORTRAYAL_LEFT_OUT)
n = sum(c for _, c in counted)
svg = P.format_pie_svg(title="How does the storyline see genetics?",
                       subtitle=f"{n} storylines in {s.imdb_id.nunique()} works, both batches; 12 works not rated (tags only)",
                       counted=counted, labels=P.PORTRAYAL_LABELS, colours=P.PORTRAYAL_COLOURS)
(HERE / "portrayal_storylines.svg").write_text(svg, encoding="utf-8")
print(dict(counted))
