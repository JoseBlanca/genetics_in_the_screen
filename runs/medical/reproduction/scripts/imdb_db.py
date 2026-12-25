"""Build a throw-away SQLite copy of the IMDb basics and episode tables, for quick look-ups.

Run: uv run .../imdb_db.py OUT.sqlite
"""
import csv, gzip, sqlite3, sys
from pathlib import Path
R = Path(__file__).resolve().parents[4]
db = sqlite3.connect(sys.argv[1])
db.execute("create table b(id text, type text, t text, o text, adult text, y text, y2 text, run text, g text)")
db.execute("create table e(id text, s text, sn text, en text)")
for name, n in (("basics", 9), ("episode", 4)):
    with gzip.open(R / f"cache/imdb/title.{name}.tsv.gz", "rt") as f:
        r = csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE); next(r)
        db.executemany(f"insert into {name[0]} values({','.join('?'*n)})", (x for x in r if len(x) == n))
db.execute("create index bi on b(id)"); db.execute("create index ei on e(id)"); db.execute("create index es on e(s)")
db.execute("create index bt on b(t collate nocase)"); db.execute("create index bo on b(o collate nocase)")
db.commit()
