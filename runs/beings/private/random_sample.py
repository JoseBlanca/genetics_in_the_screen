"""Cost and use of coding twice a random draw of the works outside the 133, and what it can show. Run: uv run runs/beings/private/random_sample.py"""
import math
UNIT = {"standing": 1.69, "events": 2.04}  # per session of ten works, second validation
REST = 416 - 133
for n in (30, 40, 60, 80):
    sessions = 2 * math.ceil(n / 10)
    units = math.ceil(n / 10) * sum(UNIT.values())
    # if the true share of works with a missed escape is p, the 95% half-width with a finite population, and the share still possible when none is found
    half = [1.96 * math.sqrt(p * (1 - p) / n * (REST - n) / (REST - 1)) for p in (0.05, 0.1, 0.2)]
    print(n, "works:", sessions, "sessions,", round(units), "units,", f"{units * 0.036:.1f} to {units * 0.067:.1f}% of a week; half-widths at 5, 10, 20%:", [f"{100 * h:.0f}" for h in half], "none found: at most", f"{100 * (1 - 0.05 ** (1 / n)):.0f}%")
