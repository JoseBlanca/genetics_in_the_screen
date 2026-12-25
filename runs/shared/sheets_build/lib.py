import re
from rulings import fill
from pathlib import Path
S = Path("/Users/jose/analyses/film_and_genetics/runs/shared/sheets")
O = Path("/Users/jose/analyses/film_and_genetics/docs/agent_docs/sheets")
def edit(name, pairs):
    """Build the copy again from the original with each replacement applied exactly once."""
    t = (O / name).read_text()
    for a, b in pairs:
        n = t.count(a)
        if n != 1:
            raise SystemExit(f"{name}: {n} times: {a[:90]!r}")
        t = t.replace(a, b)
    # the coders run the programs of the shared rules, not those in code/
    t = re.sub(r"(?<![\w/])code/(validate_coding|warning_coding)\.py", r"runs/shared/code/\1.py", t)
    # each run keeps its dossiers in a folder of its own, which the prompts name
    t = t.replace("(`works/dossiers/episodes/<id>.md`)", "(`episodes/<id>.md`, beside the dossier)")
    t = re.sub(r"`works/dossiers/<(?:imdb_)?id>\.md`", "the file your prompt lists", t)
    t = fill(t)
    (S / name).write_text(t)
    print(name, len(t.split()), "words, was", len((O / name).read_text().split()))
