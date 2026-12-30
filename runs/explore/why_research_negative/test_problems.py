"""Hand-made works for problems.py. Run: uv run pytest runs/explore/why_research_negative/test_problems.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from problems import describe


def person(i, **k): return {"id": i, "kind": ["human"], "collectivity": "single", "mind": "person"} | k
def patient(i, role="affected", consent="not_stated", *out): return {"id": i, "role": role, "consent": consent, "outcomes": [dict(zip(("domain", "valence", "foresight"), o, strict=True)) for o in out]}
def act(order, patients, **k):
    return {"order": order, "patients": patients, "agents": ["DR"], "instigator": ["none"], "caused_by": [], "purpose": ["know"], "motive": ["curiosity"], "success": "achieved", "act": "use", "experimental": "yes"} | k
def run(acts, research, entries=(), warned=(), people=()):
    facts = {"imdb_id": "x", "participants": [person("DR"), person("S"), person("T"), person("RAT", kind=["animal"], mind="sentient"), person("CITY", collectivity="population"), *people], "actions": acts}
    return describe(facts, {"entries": list(entries)}, {"entries": list(warned)}, research)


HARM, FINE = ("body", "harm", "unforeseen"), ("body", "benefit", "intended")


def test_harm_without_violation():
    r = run([act(1, [patient("S", "affected", "agreed", HARM)])], [1])
    assert (r["harm_subject"], r["harm_unforeseen"], r["harm_sought"], r["violated"], r["knowledge_at_cost"]) == (True, True, False, False, False)
    assert (r["harm_status"], r["consent_status"]) == ("harm", "agreed")


def test_violation_without_harm_is_knowledge_at_cost():
    r = run([act(1, [patient("S", "affected", "deceived", FINE)])], [1])
    assert (r["harm_subject"], r["misled"], r["forced"], r["knowledge_at_cost"], r["harm_status"]) == (False, True, False, True, "shown_unharmed")


def test_no_harm_coded_is_not_shown_unharmed():
    assert run([act(1, [patient("S")])], [1])["harm_status"] == "not_told"
    assert run([act(1, [patient("RAT", "affected", "no_one", HARM)])], [1])["harm_status"] == "no_human_subject"


def test_harm_outside_research_is_not_counted():
    r = run([act(1, [patient("S", "affected", "agreed", FINE)]), act(2, [patient("T", "affected", "overridden", HARM)])], [1])
    assert not (r["harm_later"] or r["violated"] or r["harm_subject"])


def test_harm_that_follows_is_kept_apart():
    r = run([act(1, [patient("S", "affected", "agreed", FINE)]), act(2, [patient("T", "affected", "overridden", HARM), patient("CITY", "affected", "not_stated", HARM)], agents=["S"], caused_by=[1])], [1])
    assert (r["harm_subject"], r["harm_later"], r["harm_wide"], r["violated"]) == (False, True, True, False)


def test_self_experiment_and_stopped_acts():
    r = run([act(1, [patient("DR", "affected", "agreed", HARM)]), act(2, [patient("S", "affected", "overridden", HARM)], success="stopped")], [1, 2])
    assert (r["self_experiment"], r["harm_researcher"], r["harm_subject"], r["violated"]) == (True, True, False, False)


def test_only_a_stopped_act_leaves_no_act():
    assert run([act(1, [patient("S")], success="stopped")], [1])["no_act"]


def test_animals_and_made_beings_apart():
    r = run([act(1, [patient("RAT", "affected", "no_one", HARM), patient("T", "product", "not_applicable")]), act(2, [patient("T", "affected", "overridden", HARM)], agents=["S"], caused_by=[1])], [1])
    assert (r["harm_animal"], r["harm_made"], r["harm_later"], r["harm_subject"]) == (True, True, False, False)


def test_concealment_needs_a_researcher():
    base = act(1, [patient("S")])
    assert run([base, act(2, [], act="conceal", caused_by=[1])], [1])["concealed"]
    assert not run([base, act(2, [], act="conceal", caused_by=[1], agents=["T"])], [1])["concealed"]


def warning(code, stance, how, acts): return {"warning": code, "stance": stance, "how": how, "acts": acts}


def test_warnings_need_a_research_act_and_rejected_ones_are_apart():
    acts = [act(1, [patient("S")]), act(2, [patient("T")])]
    r = run(acts, [1], warned=[warning("B5", "endorsed", "voiced", [1]), warning("A6", "rejected", "voiced", [1]), warning("B8", "endorsed", "shown", [2])])
    assert (r["w_used"], r["w_flawed"], r["w_hidden"], r["w_rejected"], r["w_only_voiced"]) == (True, False, False, True, True)


def test_instrumentalisation_is_a_dignity_entry_on_the_research():
    entry = lambda acts: {"code": "MV-dignity", "acts": acts, "other": {"vice": "exploitation"}}
    acts = [act(1, [patient("S")]), act(2, [patient("T")])]
    assert run(acts, [1], entries=[entry([1])])["used_as_tool"]
    assert not run(acts, [1], entries=[entry([2])])["used_as_tool"]


def test_a_hybrid_person_is_a_subject_and_a_germ_is_not():
    people = [person("HY", kind=["human", "animal"]), person("GERM", kind=["microbe"], mind="non_sentient")]
    r = run([act(1, [patient("HY", "affected", "no_one", HARM), patient("GERM")])], [1], people=people)
    assert (r["harm_subject"], r["harm_animal"], r["nobody_asked"], r["violated"], r["consent_status"]) == (True, False, True, False, "could_not_decide")
    assert run([act(1, [patient("GERM")])], [1], people=people)["harm_status"] == "no_human_subject"


def test_a_cover_up_warning_is_linked_through_the_hiding():
    acts = [act(1, [patient("S")]), act(2, [], act="conceal"), act(3, [], act="conceal", agents=["T"])]
    assert run(acts, [1], warned=[warning("B8", "endorsed", "shown", [2])])["w_hidden"]
    assert not run(acts, [1], warned=[warning("B8", "endorsed", "shown", [3])])["w_hidden"]
    assert not run(acts, [1], warned=[warning("B5", "endorsed", "shown", [2])])["w_any"]
