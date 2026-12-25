from pathlib import Path
S = Path("/Users/jose/analyses/film_and_genetics/runs/medical/sheets")
O = Path("/Users/jose/analyses/film_and_genetics/docs/agent_docs/sheets")
def edit(name, pairs):
    """Build the copy again from the original with each replacement applied exactly once."""
    t = (O / name).read_text()
    for a, b in pairs:
        n = t.count(a)
        if n != 1:
            raise SystemExit(f"{name}: {n} times: {a[:90]!r}")
        t = t.replace(a, b)
    (S / name).write_text(t)
    print(name, len(t.split()), "words, was", len((O / name).read_text().split()))
