"""Agreement of the two readings. Run: uv run runs/plots/sequences/agreement.py"""
import statistics as st
from common import HERE, LEVELS, events, read


def shared(x, y, same):  # events in both, in the same order (longest common subsequence), over the mean length
    h = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
    for i, a in enumerate(x, 1):
        for j, b in enumerate(y, 1):
            h[i][j] = max(h[i - 1][j], h[i][j - 1], h[i - 1][j - 1] + same(a, b))
    return 2 * h[-1][-1] / (len(x) + len(y))


whole = lambda a, b: a == b
verb = lambda a, b: a[1] == b[1]
C = read("c1", "c2", "c3", "c4", "c5")
OLD = read("c1", "c2", "c3", "c4", "c5", base=HERE / "round1")
sets = {"ten, round 1": (OLD, read("d1", "d2", base=HERE / "round1")), "ten, revised": (C, read("d1", "d2")),
        "eight new": (C, read("e1"))}
for name, (first, second) in sets.items():
    for level in LEVELS:
        for key in (False, True):
            get = lambda s: events(s, level, key)
            v = [shared(get(first[i]), get(second[i]), verb) for i in second]
            w = [shared(get(first[i]), get(second[i]), whole) for i in second]
            o = [shared(get(first[j]), get(second[i]), whole) for i in second for j in first if i != j]
            print(f"{name:13} {level:6} {'key' if key else 'all'} verb {st.mean(v):.2f} whole {st.mean(w):.2f} other stories {st.mean(o):.2f}")
    print("  medium, whole:", {first[i]["title"][:22]: round(shared(events(first[i], "medium"), events(second[i], "medium"), whole), 2) for i in second})
print("lengths", sorted(len(s["events"]) for s in C.values()))
