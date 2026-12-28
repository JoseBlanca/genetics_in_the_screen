"""uv run runs/explore/harm_cells/test_cells.py"""
from cells import ACCEPTED, ALL, OUTSIDE, OWN, SOUGHT, UNFORESEEN, find_harms

PEOPLE = {k: "people" for k in ("DOC", "PAT", "CLONE", "THIEF", "COP")} | {"BEAST": "animals"}


def act(order, doer, victim, foresight, purpose="heal", after=(), role="affected", harm=True, experimental="no"):
    outcomes = [{"domain": "life", "valence": "harm", "foresight": foresight}] if harm else []
    return {"order": order, "agents": [doer], "instigator": ["none"], "purpose": [purpose], "act": "use", "experimental": experimental, "caused_by": list(after), "patients": [{"id": victim, "role": role, "outcomes": outcomes}]}


def run(*acts, own=(1,), treating=False, blamed=(2, 3)):
    return {(s, k) for s, k, _, _ in find_harms(list(acts), frozenset(own), frozenset(own), PEOPLE, {"DOC"}, set(), blamed=blamed, treating=treating)}


make = act(1, "DOC", "CLONE", "intended", role="product", harm=False)
weapon = act(1, "DOC", "CLONE", "intended", "weapon", role="product", harm=False)
assert run(act(1, "DOC", "PAT", "unforeseen")) == {(OWN, UNFORESEEN), (ALL, UNFORESEEN)}
assert run(act(1, "DOC", "PAT", "foreseen")) == {(OWN, ACCEPTED), (ALL, ACCEPTED)}
assert run(act(1, "DOC", "PAT", "intended")) == {(OWN, SOUGHT), (ALL, SOUGHT)}
assert run(act(1, "COP", "DOC", "intended", "punish")) == {(OWN, OUTSIDE), (ALL, OUTSIDE)}  # a court punishes the doctor
assert run(make, act(2, "DOC", "PAT", "intended", "weapon", [1]), own=(1, 2)) == {(OWN, SOUGHT), (ALL, SOUGHT)}
assert run(make, act(2, "CLONE", "PAT", "intended", "punish", [1])) == {(ALL, UNFORESEEN)}
assert run(weapon, act(2, "CLONE", "PAT", "intended", "weapon", [1])) == {(ALL, SOUGHT)}
assert run(weapon, act(2, "CLONE", "DOC", "intended", "punish", [1])) == {(ALL, UNFORESEEN)}
assert run(make, act(2, "THIEF", "PAT", "intended", "acquire", [1])) == {(ALL, OUTSIDE)}
assert run(make, act(2, "DOC", "PAT", "intended", "evade", [1])) == {(ALL, OUTSIDE)}  # the doctor, but not the work
assert run(make, act(2, "BEAST", "PAT", "intended", "food", [1])) == {(ALL, UNFORESEEN)}
assert run(make, act(2, "THIEF", "PAT", "intended", "acquire")) == set()  # not caused by the practice
killing = act(2, "CLONE", "PAT", "intended", "punish", [1])
assert run(make, killing, act(3, "COP", "CLONE", "intended", "protect", [2])) == {(ALL, UNFORESEEN)}  # the defence is left out
assert run(make, act(3, "COP", "CLONE", "intended", "protect", [1])) == {(ALL, OUTSIDE)}  # the clone had harmed nobody
assert run(act(1, "DOC", "PAT", "intended", harm=False), act(2, "none", "PAT", "not_applicable", "not_applicable", [1]), treating=True) == set()
treat = act(1, "DOC", "PAT", "intended", harm=False)
assert run(treat, act(2, "PAT", "THIEF", "intended", "punish", [1])) == {(ALL, OUTSIDE)}  # a patient who is only treated is no creation
tried = act(1, "DOC", "PAT", "intended", harm=False, experimental="yes")
assert run(tried, act(2, "PAT", "THIEF", "intended", "punish", [1])) == {(ALL, UNFORESEEN)}
assert run(make, act(2, "CLONE", "PAT", "intended", "punish", [1]), blamed=()) == set()  # the story does not blame the work
assert run(act(1, "DOC", "PAT", "unforeseen"), blamed=()) == {(OWN, UNFORESEEN), (ALL, UNFORESEEN)}
print("all tests pass")
