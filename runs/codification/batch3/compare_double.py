"""Agreement of the two blind coders on the double-coded works of a batch: facts and tags.

The facts use the comparison of the trial's facts round (runs/codification/trials/facts/compare_facts.py),
the same code for every batch, so that the figures of two batches can be set side by side. The tags are
compared cell by cell (work, tag). A quality check of the coding, not an analysis of what the works say.

    uv run runs/codification/batch3/compare_double.py RUN OUT
    e.g. uv run runs/codification/batch3/compare_double.py runs/codification/batch3/main runs/codification/batch3/main/compare
"""
import importlib.util
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FACTS = ROOT / "runs/codification/trials/facts/compare_facts.py"


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def pairs(run: Path, stage: str, suffix: str) -> dict[str, tuple[Path, Path]]:
    """{imdb_id: (first coder's file, second coder's file)} of the works coded twice."""
    files: dict[str, dict[int, Path]] = {}
    for a in read(run / "state.json")["agents"][stage]:
        for w in a["works"]:
            files.setdefault(w, {})[a["coder"]] = run / stage / a["name"] / f"{w}.{suffix}.json"
    return {w: (f[1], f[2]) for w, f in sorted(files.items()) if set(f) == {1, 2}}


def kappa(cells: list[tuple[str, str]]) -> float:
    n = len(cells)
    observed = sum(a == b for a, b in cells) / n
    ya, yb = sum(a == "yes" for a, _ in cells) / n, sum(b == "yes" for _, b in cells) / n
    expected = ya * yb + (1 - ya) * (1 - yb)
    return (observed - expected) / (1 - expected)


def compare_tags(run: Path) -> str:
    cells = []
    for a, b in pairs(run, "tags", "tags").values():
        ta, tb = read(a)["tags"], read(b)["tags"]
        if set(ta) != set(tb):
            raise ValueError(f"{a} and {b} do not have the same tags")
        cells += [(ta[t], tb[t]) for t in sorted(ta)]
    same = sum(a == b for a, b in cells)
    return f"tags: {same} of {len(cells)} cells agree ({same / len(cells):.1%}), kappa {kappa(cells):.2f}"


def compare_facts(run: Path, out: Path) -> dict:
    sys.path.insert(0, str(FACTS.parent))
    spec = importlib.util.spec_from_file_location("cf", FACTS)
    cf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cf)
    twice = pairs(run, "facts", "facts")
    for w, files in twice.items():
        for name, source in zip(("c1", "c2"), files, strict=True):
            link = out / name / f"{w}.facts.json"
            link.parent.mkdir(parents=True, exist_ok=True)
            link.unlink(missing_ok=True)
            link.symlink_to(source)
    cf.WORKS[:] = list(twice)
    titles = {w["imdb_id"]: w["title"] for w in read(run / "works.json")["works"]}
    cf.dc.load_works = lambda: {"works": {w: {"title": titles[w]} for w in twice}}
    result = cf.run(out, ["c1", "c2"], with_old=False)
    (out / "comparison.json").write_text(json.dumps(cf.jsonable(result), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "comparison.md").write_text(cf.to_md(result), encoding="utf-8")
    return result


def main():
    run, out = (Path(p).resolve() for p in sys.argv[1:3])
    result = compare_facts(run, out)
    print(len(pairs(run, "facts", "facts")), "works with facts coded twice;", len(pairs(run, "tags", "tags")), "with tags")
    for pair, fields in result["agreement"].items():
        print(pair, {k: v["value"] for k, v in fields.items()})
    print(compare_tags(run))


if __name__ == "__main__":
    main()
