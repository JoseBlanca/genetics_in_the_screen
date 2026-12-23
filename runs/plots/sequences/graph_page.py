"""Writes graph/index.html, the graph of plot parts. Run: uv run runs/plots/sequences/graph_page.py"""
import csv, json
from common import HERE
from graph_data import paths
P = paths()
with (HERE / "pilot_works.csv").open(encoding="utf-8", newline="") as f: W = {r["imdb_id"]: f"{r['title']} ({r['year']})" for r in csv.DictReader(f)}
# id: (column, row, label)
NODES = {
 "death": (0, 0, "Someone dies"), "made": (0, 2, "A being is made"), "altered": (0, 4, "A person or animal|is altered"), "germ": (0, 6, "A germ is made"),
 "plan": (0, 7.2, "Someone plans|who will be born"), "suspect": (0, 8.4, "Bad blood|is suspected"),
 "copied": (1.35, 0, "A person|is copied"), "rejected": (1.5, 1.05, "It is rejected|or hunted"), "loose": (1.75, 3.2, "It gets loose"), "transforms": (1.4, 4.35, "It transforms"),
 "proves": (2.75, 0, "It saves others"), "used": (2.0, 2.1, "It is used|or locked up"), "infects": (2.7, 5.5, "A germ infects|people"),
 "loved": (3.3, 1.05, "Someone loves it|or takes it in"), "attacks": (3.3, 3.15, "It attacks people"), "hidden": (4.1, 0, "Its origin|is hidden"),
 "learns": (5.1, .7, "It learns|the truth"), "found": (4.45, 4.6, "Others find out|the truth"), "turns": (5.5, 2.6, "It turns against|its makers"), "cure": (5.4, 5.75, "A cure is found"),
 "love": (2.2, 7.2, "Love between|two people"), "defied": (4.4, 7.2, "The plan is defied|or given up"),
 "bkills": (1.35, 8.4, "They kill"), "bfound": (2.7, 8.4, "They are|found out"), "bkills2": (4.05, 8.4, "They strike|again"), "bstopped": (5.4, 8.4, "They are|stopped"),
 "end_rejected": (7, .1, "Rejected"), "end_accepted": (7, 1.2, "Accepted"), "end_free": (7, 2.3, "Free"), "end_destroyed": (7, 3.5, "Destroyed"),
 "end_open": (7, 4.8, "Left open"), "end_healed": (7, 5.9, "Healed"), "end_captive": (7, 8.4, "Locked up")}
used = {x for _, _, p, e in P for x in [*p, e]}
assert used == set(NODES), used ^ set(NODES)
data = {"nodes": {k: {"x": c, "y": r, "t": t.split("|")} for k, (c, r, t) in NODES.items()},
        "paths": [{"p": p, "s": W[i], "n": [*steps, end]} for p, i, steps, end in P]}
html = (HERE / "graph" / "template.html").read_text(encoding="utf-8").replace("/*DATA*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
(HERE / "graph" / "index.html").write_text(html, encoding="utf-8")
