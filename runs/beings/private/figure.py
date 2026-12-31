"""The proposed figure on breaking away, and a table for each panel. The manuscript is not touched.
Run: uv run --with matplotlib==3.11.2 runs/beings/private/figure.py -> runs/beings/figure/breaking_away.{svg,pdf,png} and panel_*.csv"""
import random

import matplotlib as mpl
import matplotlib.pyplot as plt
import pandas as pd
from check_v2 import HAPPENED
from main_data import HERE, OUT, endorse, make, read_settled, share
from scipy.stats import beta

mpl.rcParams |= {"font.family": ["Helvetica", "Arial"], "font.size": 8, "svg.fonttype": "none", "pdf.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False, "hatch.linewidth": 0.6, "svg.hashsalt": "breaking away"}
INK, SOFT, LINE = "#191919", "#5c6166", "#c2c2c2"
BLUE, YELLOW, RED, GREY = "#257de0", "#f2a600", "#dc3c3d", "#d3d7da"
PARTS = [("approved", "Endorses it", BLUE, "white", ""), ("divided", "Divided", YELLOW, INK, ""), ("condemned", "Condemns it", RED, "white", ""), ("no_side", "Takes no side", GREY, INK, ""), ("not_shown", "Not enough evidence", "white", INK, "/////")]
SEED, DRAWS = 20270301, 4000
FOLDER = HERE.parent / "figure"

a = make("c1", read_settled())
act = a[a.breaks].copy()
act["endorsed"] = act.judge_breaking_away.map(endorse)
n_works = lambda t: t.index.get_level_values(0).nunique()  # noqa: E731


def estimate(t):
    """Share endorsed: beings averaged in each work, then works. The interval redraws works; with fewer than two works that endorse, the exact interval on works."""
    t = t[t.endorsed.notna()].assign(weight=1.0)
    per = t.groupby(level=0).endorsed.mean()
    row = {"beings_judged": len(t), "works": len(per), "beings_endorsed": int(t.endorsed.sum()), "share": share(t, "endorsed")}
    k = int((per > 0).sum())
    if k < 2:
        return row | {"low": 0.0 if k == 0 else beta.ppf(0.025, k, len(per) - k + 1), "high": beta.ppf(0.975, k + 1, len(per) - k), "interval": "exact, on works"}
    rng, values = random.Random(SEED), sorted(per)
    drawn = pd.Series([sum(rng.choices(values, k=len(values))) / len(values) for _ in range(DRAWS)])
    return row | {"low": drawn.quantile(0.025), "high": drawn.quantile(0.975), "interval": "bootstrap of works"}


def save(name, rows):
    t = pd.DataFrame(rows)
    t.to_csv(FOLDER / f"panel_{name}.csv", index=False, lineterminator="\n", float_format="%.3f")
    return t


def title(ax, letter, text, kind):
    ax.set_title(f"{letter}  {text}", loc="left", fontsize=9, fontweight="bold", color=INK, pad=17)
    ax.text(0, 1.0, kind, transform=ax.transAxes, fontsize=7.5, color=SOFT, va="bottom", style="italic")


def dots(ax, rows, colours):
    for y, (r, c) in enumerate(zip(rows, colours, strict=True)):
        ax.plot([r["low"] * 100, r["high"] * 100], [y, y], color=c, lw=2, solid_capstyle="round")
        ax.plot(r["share"] * 100, y, "o", ms=8, color=c, mec="white", mew=1.2)
        ax.annotate(f"{r['share'] * 100:.0f}%", (r["share"] * 100, y), xytext=(0 if r["share"] > 0.05 else 3, 7), textcoords="offset points", ha="center" if r["share"] > 0.05 else "left", fontsize=8, color=INK)
    ax.set(xlim=(-3, 100), ylim=(len(rows) - 0.5, -0.65), xticks=range(0, 101, 25), xticklabels=[f"{x}%" for x in range(0, 101, 25)])
    ax.set_yticks(range(len(rows)), [r["label"] for r in rows])
    ax.set_xlabel("Breaking away endorsed, of those judged", color=SOFT)
    ax.grid(axis="x", color="#e7e7e7", lw=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, colors=INK)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(LINE)


fig = plt.figure(figsize=(7.2, 6.7))
grid = fig.add_gridspec(3, 2, height_ratios=[1.0, 1.35, 1.35], hspace=0.95, wspace=0.78, left=0.2, right=0.965, top=0.885, bottom=0.075)

ax = fig.add_subplot(grid[0, :])
rows = []
for y, (r, label) in enumerate((("yes", "Recognised\nas somebody"), ("no", "Not\nrecognised"))):
    t = act[act.R1 == r]
    left = 0.0
    for key, name, colour, ink, hatch in PARTS:
        q = t[t.judge_breaking_away == key]
        width = len(q) / len(t) * 100
        rows.append({"recognised": r, "judgement": name, "beings": len(q), "of_beings": len(t), "share_of_beings": width / 100, "works": n_works(q) if len(q) else 0, "of_works": n_works(t)})
        ax.barh(y, width, left=left, height=0.62, color=colour, hatch=hatch, edgecolor="#8a9096" if hatch else "white", lw=0.8 if hatch else 1.2)
        if len(q):
            ax.text(left + width / 2, y, f"{len(q)}", ha="center", va="center", color=ink, fontsize=8 if width > 3 else 7, bbox={"fc": "white", "ec": "none", "pad": 1} if hatch else None)
        left += width
unknown = act[act.R1 == "unknown"]
rows += [{"recognised": "cannot be told", "judgement": p[1], "beings": int((unknown.judge_breaking_away == p[0]).sum()), "of_beings": len(unknown), "share_of_beings": (unknown.judge_breaking_away == p[0]).mean(), "works": n_works(unknown[unknown.judge_breaking_away == p[0]]), "of_works": n_works(unknown)} for p in PARTS]
save("a", rows)
ax.set_yticks([0, 1], [f"{l}\n{len(act[act.R1 == r])} beings, {n_works(act[act.R1 == r])} works" for r, l in (("yes", "Recognised as somebody"), ("no", "Not recognised"))])
ax.set(xlim=(0, 100), ylim=(1.5, -0.5), xticks=range(0, 101, 25), xticklabels=[f"{x}%" for x in range(0, 101, 25)])
ax.tick_params(length=0, colors=INK)
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_color(LINE)
ax.set_xlabel("Share of the beings that break away (numbers: beings)", color=SOFT)
title(ax, "A", "How the story judges a being’s breaking away", "Planned")
handles = [mpl.patches.Patch(fc=c, ec="#8a9096" if h else c, hatch=h, label=n) for _, n, c, _, h in PARTS]
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.19, 0.995), ncol=5, frameon=False, fontsize=8, handlelength=1.3, columnspacing=1.4, handletextpad=0.5)


def labelled(name, t):
    e = estimate(t)
    return {"label": f"{name}\n{e['beings_judged']} beings, {e['works']} works"} | e


rec = act[act.R1 == "yes"]
ax = fig.add_subplot(grid[1, 0])
rows = [labelled("Human", rec[rec.human]), labelled("Not human", rec[~rec.human])]
save("b", [r | {"label": r["label"].split("\n")[0]} for r in rows])
dots(ax, rows, [BLUE, BLUE])
title(ax, "B", "Recognised beings", "Planned")

ax = fig.add_subplot(grid[1:, 1])
rows, colours = [], []
for r, name, c in (("yes", "Recognised", BLUE), ("no", "Not recognised", "#6d747a")):
    for h, m in (("no harm", act.harm_after_break == "no"), ("later harm", act.harm_after_break.isin(HAPPENED))):
        rows.append(labelled(f"{name},\n{h}", act[(act.R1 == r) & m]))
        colours.append(c)
save("c", [r | {"label": " ".join(r["label"].split("\n")[:2])} for r in rows])
dots(ax, rows, colours)
title(ax, "C", "Later harm to innocent people", "Exploratory")

ax = fig.add_subplot(grid[2, 0])
o = pd.read_csv(OUT / "order.csv", keep_default_na=False)
names = [("from the start", "From the start"), ("sign first", "Before"), ("together", "In the same event"), ("breaking away first", "After")]
n_all = sum((o.order == k).sum() for k, _ in names)
rows = [{"recognition": n, "beings": int((o.order == k).sum()), "of_beings": int(n_all), "works": o[o.order == k].imdb_id.nunique()} for k, n in names]
rows += [{"recognition": f"left out: {k}", "beings": int((o.order == k).sum()), "of_beings": len(o), "works": o[o.order == k].imdb_id.nunique()} for k in ("not_shown", "coders differ", "never recognised")]
save("d", rows)
for y, r in enumerate(rows[:4]):
    ax.barh(y, r["beings"], height=0.58, color=BLUE)
    ax.text(r["beings"] + 4, y, f"{r['beings']}  ({r['beings'] / n_all:.0%})", va="center", fontsize=8, color=INK)
ax.set_yticks(range(4), [n for _, n in names])
ax.set(ylim=(3.6, -0.6), xlim=(0, 225), xticks=[0, 50, 100, 150])
ax.set_xlabel(f"Beings recognised at some point ({n_all})", color=SOFT)
ax.tick_params(length=0, colors=INK)
ax.spines["left"].set_visible(False)
ax.spines["bottom"].set_color(LINE)
title(ax, "D", "When is it first recognised,\n     relative to breaking away?", "Planned")
for kind in ("svg", "pdf", "png"):
    fig.savefig(FOLDER / f"breaking_away.{kind}", dpi=300, metadata={"svg": {"Date": None}, "pdf": {"CreationDate": None}}.get(kind))
for f in sorted(FOLDER.glob("panel_*.csv")):
    print(f.name, "\n", f.read_text())
