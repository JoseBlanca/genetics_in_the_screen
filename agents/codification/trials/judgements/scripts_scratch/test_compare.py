"""Tests of the alpha implementation and a run of compare_judgements.py on a fake round built
from the hand-made Okja files. Run: uv run scripts_scratch/test_compare.py"""

import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
JUDG = HERE.parent
sys.path.insert(0, str(JUDG))
from compare_judgements import alpha  # noqa: E402

FAILS = []


def check(label, got, want):
    ok = got == want
    print(f"  {'ok  ' if ok else 'FAIL'} {label}: {got!r}" + ("" if ok else f" (want {want!r})"))
    if not ok:
        FAILS.append(label)


# Krippendorff (2011), "Computing Krippendorff's alpha-reliability", binary data, two observers:
# alpha = 0.095
A = [0, 1, 0, 0, 0, 0, 0, 0, 1, 0]
B = [1, 1, 1, 0, 0, 1, 0, 0, 0, 0]
a, p, n = alpha([[(x, y)] for x, y in zip(A, B)])
check("Krippendorff binary example", round(a, 3), 0.095)
check("percent agreement", p, 0.6)
# perfect agreement with variation → 1; no variation → undefined
check("perfect", alpha([[(1, 1)], [(0, 0)]])[0], 1.0)
check("no variation", alpha([[(1, 1)], [(1, 1)]])[0], "undefined")
# ordinal: a -1/1 disagreement weighs more than a -1/0 one
near = alpha([[(-1, 0)], [(1, 1)], [(0, 0)], [(-1, -1)]], "ordinal", [-1, 0, 1])[0]
far = alpha([[(-1, 1)], [(1, 1)], [(0, 0)], [(-1, -1)]], "ordinal", [-1, 0, 1])[0]
check("ordinal near > far", near > far, True)
# pooled pairs: one item with 2x2 pairs all agreeing equals one agreeing pair
check("pooled weights", alpha([[("x", "x")] * 4, [("y", "y")]])[0], 1.0)

# fake round from the Okja fixtures
subprocess.run([sys.executable, str(HERE / "make_okja_fixtures.py")], check=True)
OK = HERE / "fixtures" / "okja"
RD = HERE / "fixtures" / "fake_round"
if RD.exists():
    shutil.rmtree(RD)
for coder in ("A1", "A2", "B1", "B2"):
    (RD / coder).mkdir(parents=True)
    src = json.loads((OK / coder[0] / "tt3967856.judgements.json").read_text())
    if coder.endswith("2"):
        src["judgements"][1]["value"] = "contested"          # act 7: carried condemned → wrong, but a disagreement
        src["analyst_reading"][0]["value"] = "mixed"
        src["judgements"] = src["judgements"][:-1]            # one element fewer (informativeness)
    (RD / coder / "tt3967856.judgements.json").write_text(json.dumps(src, indent=1))
r = subprocess.run([sys.executable, str(JUDG / "compare_judgements.py"), str(RD), "--works",
                    str(JUDG / "works.json"), "--round", "1"], capture_output=True, text=True)
print(r.stdout, r.stderr)
check("compare exit", r.returncode, 0)
out = json.loads((RD / "comparison.json").read_text())
m = out["measures"]
check("informativeness A1-A2 both", m["informativeness"]["pairs"]["A1-A2"]["both"], 16)
check("element pct within A", m["element_judgement"]["within_A"]["pct"], round(15 / 16, 3))
check("across items", m["element_judgement"]["across"]["n_items"], 17)
check("reading agree A1", m["portrayal_vs_reading"]["A1"]["share"], 1.0)
check("reading agree A2", m["portrayal_vs_reading"]["A2"]["share"], 0.0)
check("md written", (RD / "comparison.md").exists(), True)
print("\nFAILED:" if FAILS else "\nall passed", FAILS if FAILS else "")
sys.exit(1 if FAILS else 0)
