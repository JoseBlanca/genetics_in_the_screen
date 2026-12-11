"""Render the stage 2 agents' prompts from `stage2/plan.json` and the templates in `prompts/`.

Writes one `<agent>.txt` per agent (A1…A12, B1, B2, T1-b1…T2-b6, J-b1…J-b6) into OUT, with every
placeholder filled. Pass each file's text, unchanged, as the agent's prompt.

    uv run agents/codification/study/render_prompts.py --scratch <session scratchpad> --out <folder>
"""
import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent


def body(name):
    return (HERE / "prompts" / name).read_text().split("\n---\n", 1)[1].strip() + "\n"


def fill(text, **kw):
    for k, v in kw.items():
        text = text.replace("{" + k + "}", v)
    left = set(re.findall(r"\{[A-Z0-9]+\}", text))
    if left:
        raise SystemExit(f"unfilled placeholders: {left}")
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", required=True, help="the session's scratchpad folder")
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", default="stage2")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    plan = json.loads((HERE / a.stage / "plan.json").read_text())
    cod, ta, aj = body("coder.md"), body("tension_analyst.md"), body("adjudicator.md")
    n = 0
    for ag, works in plan["coders"].items():
        (out / f"{ag}.txt").write_text(fill(cod, AG=ag, STAGE=a.stage, N=str(len(works)),
                                            WORKS=" ".join(works), SCRATCH=a.scratch))
        n += 1
    for b, d in plan["tension_batches"].items():
        works = d["works"]
        for t in d["analysts"]:
            (out / f"{t}.txt").write_text(fill(ta, TA=t, STAGE=a.stage, N=str(len(works)),
                                               WORKS=" ".join(works), SCRATCH=a.scratch))
            n += 1
        (out / f"{d['adjudicator']}.txt").write_text(
            fill(aj, AJ=d["adjudicator"], STAGE=a.stage, TA1=d["analysts"][0], TA2=d["analysts"][1],
                 N=str(len(works)), WORKS=" ".join(works), SCRATCH=a.scratch))
        n += 1
    print(f"wrote {n} prompts to {out}")


if __name__ == "__main__":
    main()
