"""Print the 40 sequences in medium terms."""
from align import A, T
from common import events
for i, s in sorted(A.items(), key=lambda t: t[1]["title"]):
    print(f"{T[i]} [{s['whose_story']}]:", "; ".join(" ".join(e) + ("(t)" if x["tried"] else "") for e, x in zip(events(s, "medium"), s["events"])))
