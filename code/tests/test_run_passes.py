"""Tests for code/run_passes.py on a small fake trial: four works of the facts trial, two
double-coded. Run: uv run --with pytest pytest -q code/tests/"""

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

import run_passes as rp  # noqa: E402

ROUND1 = ROOT / "runs/codification/trials/facts/round1"
IDS = ["tt21209692", "tt0901230", "tt0088960", "tt0083959"]


def make_trial(tmp_path):
    rp.DOSSIERS = tmp_path / "dossiers"  # never write into works/dossiers
    rp.DOSSIERS.mkdir()
    trial = tmp_path / "trial"
    (trial / "prompts").mkdir(parents=True)
    works = [{"imdb_id": i, "title": i, "double_coded": n < 2, "held_out": n == 3} for n, i in enumerate(IDS)]
    (trial / "works.json").write_text(json.dumps({"works": works}))
    shutil.copy(ROOT / "runs/codification/trial100/prompts/facts.md", trial / "prompts/facts.md")
    (trial / "prompts/enrich.md").write_text("Enrich {WORKS} into {OUTDIR} as {AGENT}.\n")
    plan = rp.make_plan(trial, batch={"enrich": 2, "facts": 2})
    (trial / "plan.json").write_text(json.dumps(plan))
    return trial


def run(trial, *args):
    return rp.main([args[0], "--trial", str(trial), *args[1:]])


def test_plan_shape(tmp_path):
    trial = make_trial(tmp_path)
    plan, _ = rp.load(trial)
    by = lambda st, ph: [a for a in plan["agents"] if a["stage"] == st and a["phase"] == ph]
    # two coders in phase 1; in phase 2 one, but two for the held-out work (its own batch)
    assert len(by("facts", 1)) == 2 and len(by("facts", 2)) == 3
    held = [a for a in by("facts", 2) if "tt0083959" in a["works"]]
    assert len(held) == 2 and all(a["works"] == ["tt0083959"] for a in held)
    assert len(by("enrich", 2)) == 1  # enrichment is done once, whatever the coding
    assert {a["track"] for a in by("conflicts", 1)} == {"A", "B"}
    assert sum(a["coder"] == "adjudicator" for a in by("conflicts", 1)) == 2
    assert sum(a["coder"] == "adjudicator" for a in by("conflicts", 2)) == 2
    assert {a["track"] for a in by("tags", 2)} == {"chosen"}
    assert len(by("judgements", 1)) == 4 and len(by("judgements", 2)) == 6
    assert sum(a["coder"] == "adjudicator" for a in by("judgements", 2)) == 2
    assert not any(a["coder"] == "adjudicator" for a in by("judgements", 1))


def test_gates_and_render(tmp_path, capsys):
    trial = make_trial(tmp_path)
    assert run(trial, "render", "--stage", "facts", "--phase", "1") == 0
    assert "blocked: stage enrich of phase 1 not approved" in capsys.readouterr().out
    assert run(trial, "approve", "--stage", "enrich", "--phase", "1") == 1  # nothing written yet
    # enrichment renders (no upstream), then its outputs are written and approved
    assert run(trial, "render", "--stage", "enrich", "--phase", "1") == 0
    plan, state = rp.load(trial)
    enr = next(a for a in plan["agents"] if a["stage"] == "enrich" and a["phase"] == 1)
    for i in enr["works"]:
        rp.output(trial, enr, state, i).write_text("Notes.\n")
    assert run(trial, "approve", "--stage", "enrich", "--phase", "1", "--note", "test") == 0
    capsys.readouterr()
    assert run(trial, "render", "--stage", "facts", "--phase", "1") == 0
    out = capsys.readouterr().out
    assert "2 prompts rendered" in out
    text = (trial / "rendered/facts/fact-p1-b01-c1.md").read_text()
    assert "{" not in text.replace("{\"", "")  # every placeholder filled
    assert "tt21209692" in text and "enrichment" in text and "--fill" in text
    # conflicts cannot start: no template, facts not approved
    capsys.readouterr()
    run(trial, "render", "--stage", "conflicts", "--phase", "1")
    out = capsys.readouterr().out
    assert "no prompt template prompts/conflicts.md" in out and "stage facts of phase 1 not approved" in out


def test_check_facts(tmp_path, capsys):
    trial = make_trial(tmp_path)
    plan, state = rp.load(trial)
    for a in plan["agents"]:
        if a["stage"] == "facts" and a["phase"] == 1:
            d = rp.out_dir(trial, a, state)
            d.mkdir(parents=True)
            for i in a["works"]:
                shutil.copy(ROUND1 / "F2" / f"{i}.facts.json", d / f"{i}.facts.json")
    # F2's Dobie Gillis breaks the consent rule (decided after it was coded): one invalid file per coder
    assert run(trial, "check", "--stage", "facts", "--phase", "1") == 1
    out = capsys.readouterr().out
    assert "tt0901230" in out and "consent" in out and "4 files, 2 not valid" in out


def test_choose(tmp_path, capsys):
    trial = make_trial(tmp_path)
    run(trial, "render", "--stage", "tags", "--phase", "2")
    assert "not chosen yet" in capsys.readouterr().out
    assert run(trial, "choose", "--sheet", "B") == 0
    plan, state = rp.load(trial)
    a = next(a for a in plan["agents"] if a["stage"] == "tags" and a["phase"] == 2)
    assert rp.out_dir(trial, a, state).parent.name == "B"
