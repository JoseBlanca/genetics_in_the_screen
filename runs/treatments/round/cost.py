"""What a run has spent and may still spend. Exits with a message when the run must stop.
Run: uv run runs/treatments/round/cost.py <RUN> <MOST_TOKENS> [<stage about to go on>]"""
import re
import sys
from pathlib import Path

STAGES = ("facts", "settlefacts", "view", "settleview")
# Tokens per work and reader measured in the trial of 30 December, and a tenth more.
RATE = {"facts": 25100, "settlefacts": 35700, "view": 21400, "settleview": 28300}
# Readings per work before a stage is built: two coders; third readers as in the trial (half and a quarter), and a fifth more.
EXPECTED = {"facts": 2.0, "settlefacts": 0.6, "view": 2.0, "settleview": 0.3}
ENOUGH = 60  # Readings after which the run's own rate replaces the trial's: ten coders.


def count_works(folder):
    return len(re.findall(r"^- tt", (folder / "works.md").read_text(encoding="utf-8"), re.M))


def read_rows(run):
    """[(agent, state, tokens)], every attempt; stops on a cost that is not a number, and on an agent that ran and was never entered."""
    rows = [[x.strip() for x in line.split("|")[1:6]] for line in (run / "launch.md").read_text(encoding="utf-8").splitlines() if re.match(r"\| \S+-b\d", line)]
    for agent, _, _, _, tokens in rows:
        if not re.match(r"[1-9]\d*( |$)", tokens):
            sys.exit(f"a cost is unknown: {agent}, {tokens!r}")
    ran = {p.stem for p in run.glob("logs/*.json") if not p.stem.endswith(".failed")}
    if lost := sorted(ran - {r[0] for r in rows}):
        sys.exit(f"a cost is unknown: {', '.join(lost)} ran and launch.md has no row for them")
    return [(a, state, int(tokens.split()[0])) for a, _, _, state, tokens in rows]


def forecast(run, rows, n_works):
    """{stage: tokens still to spend}."""
    out = {}
    for stage in STAGES:
        folders = {p.name: count_works(p) for p in run.glob(f"coders/{stage}-b*")}
        done = {a for a, state, _ in rows if state == "done, blind"}
        ready = sum(n for a, n in folders.items() if a in done)
        spent = sum(t for a, _, t in rows if a.split("-")[0] == stage)
        rate = spent / ready if ready >= ENOUGH else RATE[stage]
        built = (run / "rendered" / stage).exists()
        out[stage] = round(rate * (sum(folders.values()) - ready if built else EXPECTED[stage] * n_works))
    return out


def main():
    run, most = Path(sys.argv[1]), int(sys.argv[2])
    rows = read_rows(run)
    spent = sum(t for *_, t in rows)
    if len(sys.argv) == 3:
        print(spent)
        return
    stage = sys.argv[3]
    left = forecast(run, rows, len(list(run.glob("packets/tt*"))))
    print(f"{stage}: spent {spent}; still to spend {left}; in all {spent + sum(left.values())} of {most}")
    if spent > most:
        sys.exit(f"the limit is already passed: spent {spent}, limit {most}")
    if spent + left[stage] > most:
        sys.exit(f"{stage} would pass the limit: spent {spent}, forecast {left[stage]}, limit {most}")
    if spent + sum(left.values()) > most:
        sys.exit(f"the whole run is heading past the limit: spent {spent}, forecast {sum(left.values())}, limit {most}")


if __name__ == "__main__":
    main()
