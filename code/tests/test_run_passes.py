"""Tests for code/run_passes.py on a small fake trial: four works of the facts trial, two
double-coded. Run: uv run --with pytest pytest -q code/tests/"""

import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))

import run_passes as rp  # noqa: E402
import validate_coding as vc  # noqa: E402

ROUND1 = ROOT / "runs/codification/trials/facts/round1"
IDS = ["tt21209692", "tt0901230", "tt0088960", "tt0083959"]


def make_trial(tmp_path):
    rp.DOSSIERS = tmp_path / "dossiers"  # never write into works/dossiers
    rp.DOSSIERS.mkdir()
    trial = tmp_path / "trial"
    (trial / "prompts").mkdir(parents=True)
    works = [{"imdb_id": i, "title": i, "double_coded": n < 2, "held_out": n == 3} for n, i in enumerate(IDS)]
    (trial / "works.json").write_text(json.dumps({"works": works}))
    shutil.copy(ROOT / "runs/archive/codification_trial100/prompts/facts.md", trial / "prompts/facts.md")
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
    # phase 1: sheets A and B, and the redo on the chosen sheet with the phase-2 team
    assert {a["track"] for a in by("conflicts", 1)} == {"A", "B", "chosen"}
    assert sum(a["coder"] == "adjudicator" for a in by("conflicts", 1)) == 3
    assert sum(a["coder"] == "adjudicator" for a in by("conflicts", 2)) == 2
    assert {a["track"] for a in by("tags", 2)} == {"chosen"}
    assert len(by("judgements", 1)) == 7 and len(by("judgements", 2)) == 6
    assert sum(a["coder"] == "adjudicator" for a in by("judgements", 2)) == 2
    assert [a["track"] for a in by("judgements", 1) if a["coder"] == "adjudicator"] == ["chosen"]
    redo = [a for a in by("judgements", 1) if a["track"] == "chosen"]
    assert [a["model"] for a in redo] == ["opus", "opus", "opus"]
    assert [a["model"] for a in by("judgements", 1) if a["track"] == "B"] == ["opus", "sonnet"]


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
                facts = json.loads((ROUND1 / "F2" / f"{i}.facts.json").read_text())
                for p in facts["participants"]:  # moved to the practitioners step (curator, 2026-12-20)
                    for k in vc.MOVED_TRAITS:
                        p.pop(k, None)
                (d / f"{i}.facts.json").write_text(json.dumps(facts))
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


def test_revisers(tmp_path):
    trial = make_trial(tmp_path)
    plan, state = rp.load(trial)
    state["chosen_sheet"] = "B"
    adj = [a for a in plan["agents"] if a["coder"] == "adjudicator"]
    # judgements reviser: own template, judgements output, reads the settled judgements
    jadj = next(a for a in adj if a["stage"] == "judgements")
    jrev = rp.reviser(jadj)
    assert rp.template(jrev) == "judgements_reviser"
    i = jrev["works"][0]
    assert rp.output(trial, jrev, state, i).name == f"{i}.judgements.json"
    assert rp.output(trial, jrev, state, i).parent.name.endswith("-rev")
    ins = rp.inputs_for(trial, plan, state, jrev, i)
    assert "judgements adjudicated" in ins and "conflicts" in ins
    assert not any(k.startswith("judgements analyst") for k in ins)
    # conflicts reviser still reads the analysts and the settled conflicts
    crev = rp.reviser(next(a for a in adj if a["stage"] == "conflicts" and a["phase"] == 1))
    ins = rp.inputs_for(trial, plan, state, crev, crev["works"][0])
    assert "conflicts adjudicated" in ins and "conflicts analyst 1" in ins
    assert rp.output(trial, crev, state, crev["works"][0]).name.endswith(".conflicts.json")
