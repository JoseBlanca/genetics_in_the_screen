"""Run: uv run pytest runs/treatments/round/test_round.py"""
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import answers as A  # noqa: E402
import build as B  # noqa: E402
import check as C  # noqa: E402


def t(i="T1", orders=(1,), who=("A",), remedy="talks", **more):
    base = {"id": i, "remedy": remedy, "recipients": list(who), "orders": list(orders), "care": ["medical"], "given": "yes", "benefit": "yes", "harm": "not_shown", "harm_from": "not_applicable",
            "no_harm_sign": "silent", "died": "no", "death_meant": "no", "other_end": [], "risk": "not_applicable", "pay_risk": "not_applicable", "breach": "not_shown", "lasts": "yes", "stance": "agreed", "familiar": "new", "pay_supply": "nobody", "pay_test": "nobody", "pay_crime": "nobody",
            "pay_note": [], "weight": "main", "evidence": {"benefit": "x", "harm": "x", "pay": "x"}}
    return base | more


PACKET = {"participants": [{"id": "A"}, {"id": "B"}], "acts": [{"order": 1}, {"order": 2}], "treatment_acts": [1]}


def ids(pairs):
    return [(a["id"], b["id"]) for a, b in pairs]


def test_a_tie_goes_to_the_shared_words_and_is_no_doubt():
    one = [t("T1", [], ["other_person"], "tumour operation"), t("T2", [], ["other_person"], "polio vaccine")]
    two = [t("T1", [], ["other_person"], "vaccine against polio"), t("T2", [], ["other_person"], "operation on a tumour")]
    got, alone, doubt = A.pair(one, two)
    assert sorted(ids(got)) == [("T1", "T2"), ("T2", "T1")]
    assert alone == doubt == []


def test_a_tie_that_words_do_not_settle_is_in_doubt():
    _, alone, doubt = A.pair([t("T1", remedy="pills")], [t("T1", remedy="pills"), t("T2", remedy="pills")])
    assert ids(doubt) == [("T1", "T1")]
    assert [x["id"] for x in alone] == ["T2"]


def test_no_shared_act_is_no_pair():
    got, alone, _ = A.pair([t(orders=[1])], [t(orders=[2])])
    assert (got, len(alone)) == ([], 2)


@pytest.mark.parametrize(("change", "want"), [({}, []), ({"given": "refused"}, ["given"]), ({"benefit": "no"}, ["benefit"]), ({"harm": "yes"}, ["harm"]), ({"harm_from": "carer"}, ["harm_from"]), ({"pay_supply": "taken"}, ["pay_supply"]),
                                              ({"pay_test": "given"}, ["pay_test"]), ({"pay_crime": "taken"}, ["pay_crime"]), ({"weight": "minor"}, ["weight"]), ({"care": ["psychiatric"]}, ["care"]), ({"stance": "not_stated"}, ["stance"]),
                                              ({"pay_note": ["implied_donor"]}, ["pay_note"]), ({"familiar": "ordinary", "no_harm_sign": "unharmed"}, []), ({"orders": [1, 2]}, [])])
def test_only_slots_that_decide_go_to_the_third_reader(change, want):
    assert A.find_facts_reasons([t()], [t(**change)], {"medicine": [1]}) == want


def test_a_pair_where_only_one_has_a_listed_act_goes_to_the_third_reader():
    assert A.find_facts_reasons([t(orders=[1, 2])], [t(orders=[2])], {"medicine": [1]}) == ["listed act"]


def test_the_field_of_a_treatment_is_compared_field_by_field():
    both = {"psychology": [1], "psychiatry": [2]}
    assert A.find_facts_reasons([t(orders=[1, 3])], [t(orders=[2, 3])], both) == ["listed act"]


@pytest.mark.parametrize(("change", "want"), [({"other_end": ["punishment"]}, ["other_end"]), ({"died": "yes"}, ["died"]), ({"died": "not_told"}, []), ({"death_meant": "asked"}, ["death_meant"]), ({"pay_risk": "accepted", "risk": "accepted"}, [])])
def test_the_slots_of_the_later_sensitivity_analyses(change, want):
    assert A.find_facts_reasons([t()], [t(**change)], {}) == want


def test_naming_the_other_end_differently_is_no_difference():
    assert A.find_facts_reasons([t(other_end=["punishment"])], [t(other_end=["control"])], {}) == []


def test_a_treatment_of_one_coder_only_and_a_doubtful_pair_have_their_reasons():
    assert A.find_facts_reasons([t(), t("T2", [2])], [t()], {}) == ["list"]
    assert A.find_facts_reasons([t(orders=[], remedy="pills")], [t(orders=[], remedy="rest")], {}) == ["pairing"]


def test_the_best_match_of_acts_wins_and_not_the_first():
    got, _, _ = A.pair([t("T1", [1, 2]), t("T2", [2])], [t("T1", [2]), t("T2", [1, 2])])
    assert sorted(ids(got)) == [("T1", "T2"), ("T2", "T1")]


def test_a_descriptive_difference_is_left_unsettled():
    [got] = A.merge_facts([t()], [t(familiar="ordinary")])
    assert (got["familiar"], got["lasts"]) == ("not_settled", "yes")


def test_crimes_can_be_left_out_and_taken_is_the_worst():
    x = t(pay_supply="given", pay_crime="taken")
    assert (A.others_pay(x), A.others_pay(x, crimes=False)) == ("taken", "given")
    assert A.others_pay(t(pay_test="given", pay_supply="unclear")) == "unclear"


def facts(*ts, left=()):
    return {"imdb_id": "tt1", "treatments": list(ts), "left_out": list(left), "beyond_six": [], "doubts": []}


def test_a_right_answer_has_no_problem():
    assert C.find_facts_problems(facts(t()), PACKET) == []


@pytest.mark.parametrize("change", [{"harm": "not_told"}, {"harm": "yes"}, {"no_harm_sign": "not_applicable"}, {"pay_supply": "given", "pay_note": ["donor"]}, {"pay_note": ["mindless_only"]}, {"care": []},
                                    {"recipients": ["other: a boy"]}, {"orders": [9]}, {"lasts": "not_applicable"}, {"weight": "minor"}, {"orders": [2]}, {"given": "planned"}])
def test_a_wrong_answer_is_reported(change):
    assert C.find_facts_problems(facts(t(**change)), PACKET)


@pytest.mark.parametrize(("change", "want"), [({"orders": [1, 9]}, "T1: orders"), ({"harm": "yes", "no_harm_sign": "not_applicable"}, "T1: harm_from does not fit harm"),
                                              ({"harm": "yes", "harm_from": "remedy"}, "T1: no_harm_sign does not fit harm"),
                                              ({"died": "yes"}, "T1: a death by the treatment not asked for is harm"), ({"pay_test": "given"}, "T1: pay_risk does not fit who pays"),
                                              ({"pay_test": "given", "pay_risk": "deceived"}, "T1: those who are deceived or forced do not give freely")])
def test_each_rule_is_reported_by_itself(change, want):
    assert C.find_facts_problems(facts(t(**change)), PACKET) == [want]


@pytest.mark.parametrize("change", [{"died": "yes", "death_meant": "asked"}, {"pay_test": "given", "pay_risk": "unknown_to_all"}, {"pay_test": "taken", "pay_risk": "not_understood"}, {"pay_test": "given", "pay_risk": "not_understood"}])
def test_a_death_asked_for_and_a_danger_nobody_knew_are_right_answers(change):
    assert C.find_facts_problems(facts(t(**change)), PACKET) == []


def test_an_act_cannot_be_both_used_and_left_out_and_views_must_cover_the_list():
    assert C.find_facts_problems(facts(t(), left=[1]), PACKET) == ["every order of treatment_acts in a treatment or in left_out, never in both"]
    assert C.find_view_problems({"imdb_id": "tt1", "treatments": [], "doubts": []}, [{"id": "T1"}]) == ["the treatments of treatments.json, once each"]


def test_the_second_answer_may_differ_unless_the_first_cannot_tell():
    def v(a, b):
        return {"imdb_id": "tt1", "treatments": [{"id": "T1", "value": a, "without_cost_to_others": b, "reason": "x"}], "doubts": []}
    assert C.find_view_problems(v("negative", "neutral"), [{"id": "T1"}]) == []
    assert C.find_view_problems(v("cannot_tell", "neutral"), [{"id": "T1"}])


def test_batches_hold_every_work_once_and_the_second_coder_goes_backwards():
    got = B.make_coders("facts", [f"tt{n}" for n in range(8)], 1)
    assert got["facts-b01-c1"] == got["facts-b01-c2"][::-1]
    assert sorted(got["facts-b01-c1"] + got["facts-b02-c1"]) == [f"tt{n}" for n in range(8)]


def run(script, *args):
    return subprocess.run([sys.executable, str(HERE / script), *map(str, args)], capture_output=True, text=True, check=False, timeout=60)


def test_a_whole_run_from_the_coders_answers_to_the_settled_ones(tmp_path, monkeypatch):
    """Two works: in tt1 the coders differ in harm and in the portrayal; in tt2 they agree."""
    r = tmp_path / "run"
    for i in ("tt1", "tt2"):
        (r / "packets" / i).mkdir(parents=True)
        A.write_json(r / "packets" / i / "acts.json", PACKET)
    (r / "private").mkdir()
    title = {"tt1": "One", "tt2": "Two"}

    def folder(name, works):
        (r / "coders" / name).mkdir(parents=True)
        (r / "coders" / name / "works.md").write_text("".join(f"- {i} x\n" for i in works), encoding="utf-8")
        return r / "coders" / name

    def view(value):
        return {"treatments": [{"id": "T1", "value": value, "without_cost_to_others": value, "reason": "x"}], "doubts": []}

    seen = {}
    monkeypatch.setattr(B, "render", lambda _run, stage, agents, _title: seen.update({stage: agents}))
    for c, harmed in (("1", {}), ("2", {"harm": "yes", "harm_from": "remedy", "no_harm_sign": "not_applicable"})):
        f = folder(f"facts-b01-c{c}", title)
        A.write_json(f / "tt1.json", facts(t(**harmed)))
        A.write_json(f / "tt2.json", facts(t()) | {"imdb_id": "tt2"})
        assert run("check.py", f).stdout.strip() == "ok, 2 works"
    B.build_settling(r, "facts", {i: A.find_facts_reasons(*B.find_two(r, "facts", i), {"medicine": [1]}) for i in title}, title, 1)
    assert seen["settlefacts"] == {"settlefacts-b01": ["tt1"]}
    s = folder("settlefacts-b01", ["tt1"])
    assert run("reveal.py", s, "tt1").stderr.strip() == "write tt1.first.json first"
    A.write_json(s / "tt1.first.json", facts(t(harm="maybe")))
    assert "fix your first answer" in run("reveal.py", s, "tt1").stderr
    assert not (s / "tt1.coder1.json").exists()
    assert run("reveal.py", s, "tt2").stderr.strip() == "tt2 is not one of your works"
    A.write_json(s / "tt1.first.json", facts(t()))
    assert run("reveal.py", s, "tt1").returncode == 0
    assert (s / "tt1.coder2.json").exists()
    A.write_json(s / "tt1.first.json", facts(t(benefit="no", lasts="not_applicable")))  # An agent launched again writes another one.
    assert "go on from step C" in run("reveal.py", s, "tt1").stdout
    assert A.read_json(s / "tt1.first.json") == facts(t())
    record = {"what": "T1 harm", "decision": "yes", "reason": "x", "sheet_settles_it": "yes"}
    A.write_json(s / "tt1.json", facts(t(harm="yes", harm_from="remedy", no_harm_sign="not_applicable")) | {"adjudication": [record]})
    assert run("check.py", s).stdout.strip() == "ok, 1 works"
    A.write_json(s / "tt1.first.json", facts(t(harm="yes", harm_from="remedy", no_harm_sign="not_applicable")))
    bad = run("check.py", s)
    assert "changed after" in bad.stdout
    assert bad.returncode == 1
    B.build_view(r, title)
    assert A.read_json(r / "settled/tt1.json")["treatments"][0]["harm"] == "yes"
    assert A.read_json(r / "packets/tt1/treatments.json") == [{"id": "T1", "remedy": "talks", "recipients": ["A"], "orders": [1]}]
    for c, value in (("1", "positive"), ("2", "mixed")):
        f = folder(f"view-b01-c{c}", title)
        A.write_json(f / "tt1.json", view(value) | {"imdb_id": "tt1"})
        A.write_json(f / "tt2.json", view("positive") | {"imdb_id": "tt2"})
    B.build_settling(r, "view", {i: B.find_view_reasons(*B.find_two(r, "view", i)) for i in title}, title, 1)
    assert seen["settleview"] == {"settleview-b01": ["tt1"]}
    A.write_json(folder("settleview-b01", ["tt1"]) / "tt1.json", view("mixed") | {"imdb_id": "tt1"})
    B.finish(r)
    got = {i: A.read_json(r / f"settled/{i}.json") for i in title}
    assert (got["tt1"]["treatments"][0]["value"], got["tt1"]["view_by"]) == ("mixed", "third reader")
    assert (got["tt2"]["treatments"][0]["value"], got["tt2"]["view_by"], got["tt2"]["facts_by"]) == ("positive", "coders", "coders")


def test_every_treatment_gets_its_own_settled_portrayal(tmp_path):
    """Two treatments, the coders' files in different orders; one second answer differs."""
    for f in ("private", "settled", "coders/view-b01-c1", "coders/view-b01-c2"):
        (tmp_path / f).mkdir(parents=True)

    def v(i, value, second):
        return {"id": i, "value": value, "without_cost_to_others": second, "reason": i}
    one, two = [v("T1", "positive", "positive"), v("T2", "negative", "mixed")], [v("T2", "negative", "negative"), v("T1", "positive", "positive")]
    assert B.find_view_reasons(one, two) == []
    A.write_json(tmp_path / "private/reasons_view.json", {})
    A.write_json(tmp_path / "settled/tt1.json", {"imdb_id": "tt1", "treatments": [t(), t("T2", [2])]})
    A.write_json(tmp_path / "coders/view-b01-c1/tt1.json", {"treatments": one})
    A.write_json(tmp_path / "coders/view-b01-c2/tt1.json", {"treatments": two})
    B.finish(tmp_path)
    got = A.read_json(tmp_path / "settled/tt1.json")["treatments"]
    assert [(x["value"], x["without_cost_to_others"], x["reason"]) for x in got] == [("positive", "positive", "T1"), ("negative", "not_settled", "T2")]


def test_a_packet_is_found_when_two_runs_hold_the_work_and_its_absence_is_named(tmp_path, monkeypatch):
    monkeypatch.setattr(B, "ROOT", tmp_path)
    for x in ("main", "pilot"):
        (tmp_path / "runs/therapy" / x / "packets/tt1").mkdir(parents=True)
    assert B.find_dossiers("genetics", "tt1")[0] == tmp_path / "runs/therapy/main/packets/tt1/summary.md"
    with pytest.raises(SystemExit, match="tt2: no packet"):
        B.find_dossiers("genetics", "tt2")


FAKE_RUNNER = """import json, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import subprocess
root, run, stage, agents = Path(sys.argv[2]), Path(sys.argv[3]), sys.argv[4], sys.argv[6:]
from test_round import t
for a in agents:
    f = root / run / "coders" / a
    if f"| {a} |" in (root / run / "launch.md").read_text():
        continue
    for i in [x.split()[1] for x in (f / "works.md").read_text().splitlines()]:
        packet = root / run / "packets" / i
        if "view" in stage:
            ids = [x["id"] for x in json.loads((packet / "treatments.json").read_text())]
            value = "positive" if a.endswith("c1") or i != "tt2" else "mixed"
            d = {"imdb_id": i, "treatments": [{"id": x, "value": value, "without_cost_to_others": value, "reason": "x"} for x in ids], "doubts": []}
        else:
            acts = json.loads((packet / "acts.json").read_text())["treatment_acts"]
            more = {"benefit": "no", "lasts": "not_applicable"} if a.endswith("c2") and i == "tt1" else {}
            d = {"imdb_id": i, "treatments": [t(orders=acts, **more)], "left_out": [], "beyond_six": [], "doubts": []}
        if stage.startswith("settle"):
            (f / f"{i}.first.json").write_text(json.dumps(d))
            subprocess.run([sys.executable, sys.argv[1] + "/reveal.py", str(f), i], check=True)
            d["adjudication"] = [{"what": "x", "decision": "x", "reason": "x", "sheet_settles_it": "yes"}]
        (f / f"{i}.json").write_text(json.dumps(d))
    with (root / run / "launch.md").open("a") as h:
        h.write(f"| {a} | opus (headless) | now | done, blind | 1000 |\\n")
"""


@pytest.fixture
def small_run(tmp_path, monkeypatch):
    """The real run.sh, build.py, check.py and reveal.py on two invented works, with a runner that writes answers instead of launching coders."""
    run_folder = tmp_path / "runs/x"
    (run_folder / "private").mkdir(parents=True)
    (run_folder / "private/works.csv").write_text("field,imdb_id,title\npsychology,tt1,One\npsychiatry,tt1,One\nmedicine,tt2,Two\n", encoding="utf-8")
    A.write_json(run_folder / "private/field_acts.json", {"tt1": {"psychology": [1], "psychiatry": [2]}, "tt2": {"medicine": [1]}})
    for i, acts in (("tt1", [1, 2]), ("tt2", [1])):
        (run_folder / "packets" / i).mkdir(parents=True)
        A.write_json(run_folder / "packets" / i / "acts.json", PACKET | {"treatment_acts": acts})
    monkeypatch.setattr(B, "ROOT", tmp_path)
    (run_folder / "launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
    B.render(run_folder, "facts", B.make_coders("facts", ["tt1", "tt2"], 1), {"tt1": "One", "tt2": "Two"})
    (tmp_path / "rule.md").write_text("a rule", encoding="utf-8")
    sums = subprocess.run(["shasum", "rule.md"], cwd=tmp_path, capture_output=True, text=True, check=True, timeout=30).stdout
    (run_folder / "private/rules.sha").write_text(sums, encoding="utf-8")
    (tmp_path / "fake.py").write_text(FAKE_RUNNER, encoding="utf-8")
    script = (HERE / "run.sh").read_text(encoding="utf-8")
    script = script.replace("cd /Users/jose/analyses/film_and_genetics", f"cd {tmp_path}").replace("code=runs/treatments/round", f"code={tmp_path}/code")
    script = script.replace("runner=runs/codification/batch3/run_waves.sh", f"runner={tmp_path}/runner").replace("uv run ", f"{sys.executable} ")
    (tmp_path / "code").mkdir()
    for name in ("answers.py", "check.py", "reveal.py", "build.py", "cost.py", "test_round.py", "prompt.md", "prompt_settle.md"):
        text = (HERE / name).read_text(encoding="utf-8")
        (tmp_path / "code" / name).write_text(text.replace("ROOT = Path(__file__).resolve().parents[3]", f"ROOT = Path({str(tmp_path)!r}).resolve()"), encoding="utf-8")
    (tmp_path / "runner").write_text(f"#!/bin/zsh\n{sys.executable} {tmp_path}/fake.py {tmp_path}/code {tmp_path} $@\n", encoding="utf-8")
    (tmp_path / "runner").chmod(0o755)
    (tmp_path / "run.sh").write_text(script, encoding="utf-8")
    return tmp_path


def start(folder, most):
    return subprocess.run(["zsh", str(folder / "run.sh"), "runs/x", str(most)], capture_output=True, text=True, check=False, timeout=60)


def test_the_real_runner_goes_from_the_facts_to_the_settled_portrayal(small_run):
    got = start(small_run, 1_000_000)
    assert "ALL DONE, 6000 tokens" in got.stdout, got.stdout + got.stderr
    first, second = (A.read_json(small_run / f"runs/x/settled/{i}.json") for i in ("tt1", "tt2"))
    assert (first["facts_by"], first["view_by"], second["facts_by"], second["view_by"]) == ("third reader", "coders", "coders", "third reader")
    assert [x["value"] for x in first["treatments"] + second["treatments"]] == ["positive", "mixed"]
    assert "ALL DONE, 6000 tokens" in start(small_run, 1_000_000).stdout


def test_the_limit_is_exact_for_the_whole_run(small_run):
    """Two works: facts 4 x 25,100, third reader 1.2 x 35,700, portrayal 4 x 21,400, third reader 0.6 x 28,300: 245,820."""
    got = start(small_run, 245_819).stdout
    assert "the whole run is heading past the limit: spent 0, forecast 245820, limit 245819" in got
    assert "done, blind" not in (small_run / "runs/x/launch.md").read_text(encoding="utf-8")
    assert "ALL DONE" in start(small_run, 245_820).stdout


def test_a_passed_limit_stops_it(small_run):
    log = small_run / "runs/x/launch.md"
    log.write_text(log.read_text(encoding="utf-8") + "| facts-b09-c1 | opus | now | FAILED exit 1 | 300000 (cache reads 1 ) |\n", encoding="utf-8")
    assert "the limit is already passed: spent 300000, limit 299999" in start(small_run, 299_999).stdout


def test_an_agent_that_ran_without_a_row_is_an_unknown_cost(small_run):
    (small_run / "runs/x/logs").mkdir()
    (small_run / "runs/x/logs/facts-b01-c1.json").write_text("{}", encoding="utf-8")
    assert "a cost is unknown: facts-b01-c1 ran" in start(small_run, 1_000_000).stdout


def test_a_changed_rule_or_an_unknown_cost_stops_it(small_run):
    log = small_run / "runs/x/launch.md"
    kept = log.read_text(encoding="utf-8")
    log.write_text(kept + "| facts-b09-c1 | opus | now | FAILED exit 1 | unknown |\n", encoding="utf-8")
    assert "a cost is unknown" in start(small_run, 1_000_000).stdout
    log.write_text(kept, encoding="utf-8")
    (small_run / "rule.md").write_text("another rule", encoding="utf-8")
    got = start(small_run, 1_000_000).stdout
    assert "rule.md: FAILED" in got
    assert "STOPPED: the rules changed" in got
    assert "done, blind" not in log.read_text(encoding="utf-8")


def test_the_cost_is_checked_inside_a_stage_and_every_agent_runs_once(small_run, monkeypatch):
    """Twelve works in batches of one: 24 agents in groups of ten. When they cost more than forecast the stage stops half way."""
    monkeypatch.setattr(B, "WORKS_PER_BATCH", 1)
    r, title = small_run / "runs/x", {f"tt{n}": "x" for n in range(11, 23)}
    for i in title:
        (r / "packets" / i).mkdir()
        A.write_json(r / "packets" / i / "acts.json", PACKET)
    for folder in ("rendered", "coders"):
        subprocess.run(["rm", "-r", str(r / folder)], check=True, timeout=30)
    B.render(r, "facts", B.make_coders("facts", list(title), 1), title)
    fake = small_run / "fake.py"
    fake.write_text(fake.read_text(encoding="utf-8").replace("| 1000 |", "| 40000 |"), encoding="utf-8")
    # 14 works are in packets/, 12 of them in the 24 lists of facts. The forecast of the whole run is 24 x 25,100 + 8.4 x 35,700 + 28 x 21,400 + 4.2 x 28,300 = 1,620,340.
    got = start(small_run, 1_650_000).stdout  # After ten: 400,000 + 14 x 25,100 + 1,017,940 = 1,769,340.
    assert "spent 0;" in got
    assert "the whole run is heading past the limit: spent 400000, forecast 1369340, limit 1650000" in got
    assert (r / "launch.md").read_text(encoding="utf-8").count("done, blind") == 10
    start(small_run, 9_000_000)
    names = [x.split("|")[1] for x in (r / "launch.md").read_text(encoding="utf-8").splitlines()[2:] if "facts-b" in x and "settle" not in x]
    assert len(names) == len(set(names)) == 24


@pytest.mark.parametrize(("where", "old", "new", "want"), [
    ("fake.py", "for a in agents:\n", "(root / 'rule.md').write_text('new')\nfor a in agents:\n", "STOPPED: the rules changed"),
    ("fake.py", '"left_out": []', '"left_out": [77]', "fails the check"),
    ("runs/x/private/rules.sha", None, "", "STOPPED: the rules changed, or no rules.sha"),
    ("runner", None, "#!/bin/zsh\nexit 1\n", "STOPPED: the wave runner, facts"),
], ids=["a rule changed during a wave", "an answer that fails the check", "no rules", "the runner fails"])
def test_what_stops_the_run(small_run, where, old, new, want):
    path = small_run / where
    text = path.read_text(encoding="utf-8")
    assert old is None or old in text
    path.write_text(new if old is None else text.replace(old, new), encoding="utf-8")
    got = start(small_run, 1_000_000).stdout
    assert want in got
    assert "settlefacts:" not in got


def test_the_rate_of_the_run_counts_failed_attempts(tmp_path):
    import cost
    for n in range(11):
        folder = tmp_path / f"coders/facts-b{n:02d}-c1"
        folder.mkdir(parents=True)
        (folder / "works.md").write_text("- tt1 x\n" * 6, encoding="utf-8")
    (tmp_path / "rendered/facts").mkdir(parents=True)
    (tmp_path / "launch.md").write_text("| facts-b00-c1 | o | now | FAILED exit 1 | 6000 |\n" + "".join(f"| facts-b{n:02d}-c1 | o | now | done, blind | 6000 |\n" for n in range(10)), encoding="utf-8")
    assert cost.forecast(tmp_path, cost.read_rows(tmp_path), 0)["facts"] == 6600  # 66,000 / 60 works x 6 left.
