"""R003: the proposed heatmap, from prevalence.csv and cases.csv. Writes heatmap.svg and heatmap.csv.
Run after tables.py: uv run runs/explore/why_research_negative/figure.py"""
import csv, sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from tables import read, wilson

RAMP = ("#cce3fd", "#b6d5f8", "#9dc8f7", "#84b9f3", "#6aabf1", "#519ced", "#338ced", "#257de0", "#2370cd", "#1b64be")  # one step per 10 points
INK, MUTED = "#1c1c1a", "#5c5b57"
FIELDS = (("medical", "Medicine"), ("psychological", "Psychology"), ("psychiatric", "Psychiatry"), ("genetic", "Genetics"))
ROWS = (
    ("What the research does to people", (("harm_subject", "Those it is tried on are hurt"), ("harm_unforeseen", "… and nobody foresaw it"), ("harm_sought", "… and it was meant or foreseen"),
        ("violated", "They are forced, deceived or not told"), ("nobody_asked", "They cannot decide, and nobody decides for them"), ("knowledge_at_cost", "Acts to learn that override or knowingly hurt them"))),
    ("What follows from it", (("harm_later", "Others are hurt later"), ("harm_wide", "A whole population is hurt"), ("harm_researcher", "Those who do the research are hurt"), ("concealed", "Those who do the research hide something"))),
    ("How the story takes it", (("used_as_tool", "It wrongs people by using them as things"), ("w_used", "Warning: people used without consent"), ("w_flawed", "Warning: untested or flawed, they sicken"),
        ("w_out_of_hand", "Warning: what is made gets out of hand"), ("w_animals", "Warning: research makes animals suffer"))),
    ("None of it", (("clean", "No harm to people and no violation found"), ("unharmed", "Those it is tried on are shown unharmed"))),
)
NOT_ASKED = {("genetic", "w_animals")}


def main():
    rows = read("cases.csv")
    for r in rows:
        r["clean"] = "no" if r["harm_or_violation"] == "yes" or r["nobody_asked"] == "yes" else "yes"
        r["unharmed"] = "yes" if r["harm_status"] == "shown_unharmed" else "no"
    left, w, h, gap = 372, 92, 40, 2
    x_of = lambda f, k: left + f * (2 * w + 14) + k * w
    width, y, parts, table = x_of(4, 0) + 10, 132, [], []
    text = lambda x, y, s, size=13, colour=INK, weight=400, anchor="start": parts.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{colour}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')
    text(20, 32, "What fiction shows in its research, and in the research it portrays badly", 20, INK, 600)
    text(20, 55, "Share of works with each problem, among all works that show research and among those that portray it negatively. A work can have several problems.", 13, MUTED)
    for f, (field, name) in enumerate(FIELDS):
        here = [r for r in rows if r["field"] == field]
        few = " (few works)" if len(here) < 30 else ""
        text(x_of(f, 1), 92, name + few, 14, INK, 600, "middle")
        for k, label in enumerate((f"all, {len(here)}", f"negative, {sum(r['portrayal'] == 'negative' for r in here)}")):
            text(x_of(f, k) + w / 2, 112, label, 12, MUTED, 400, "middle")
    for title, problems in ROWS:
        text(20, y + 14, title, 14, INK, 600)
        y += 24
        for problem, label in problems:
            text(32, y + h / 2 + 4, label)
            for f, (field, name) in enumerate(FIELDS):
                for k, sample in enumerate(("all", "negative")):
                    base = [r for r in rows if r["field"] == field and (k == 0 or r["portrayal"] == "negative")]
                    x, cw = x_of(f, k), w - gap
                    if (field, problem) in NOT_ASKED:
                        parts.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{h - gap}" rx="3" fill="url(#hatch)" stroke="#bbbab5"/>')
                        text(x + cw / 2, y + 24, "not asked", 12, MUTED, 400, "middle")
                        table.append([label, name, sample, "not_asked", len(base), "not_asked", "not_asked", "not_asked"])
                        continue
                    n = sum(r[problem] == "yes" for r in base)
                    p, lo, hi = (100 * v for v in wilson(n, len(base)))
                    step = min(int(p // 10), 9)
                    ink = "#ffffff" if step >= 7 else INK
                    parts.append(f'<g><title>{escape(f"{name}, {sample}: {label}. {n} of {len(base)} works, {p:.0f}% (95% interval {lo:.0f} to {hi:.0f})")}</title>'
                                 f'<rect x="{x}" y="{y}" width="{cw}" height="{h - gap}" rx="3" fill="{RAMP[step] if n else "#f4f3ef"}"/>')
                    text(x + cw / 2, y + 17, f"{p:.0f}%", 14, ink, 600, "middle")
                    text(x + cw / 2, y + 31, f"{n}/{len(base)} · {lo:.0f}–{hi:.0f}", 11, ink, 400, "middle")
                    parts.append("</g>")
                    table.append([label, name, sample, n, len(base), f"{p:.1f}", f"{lo:.1f}", f"{hi:.1f}"])
            y += h
        y += 12
    y += 14
    for line in ("Each cell: share, works with the problem / works, and 95% Wilson interval. One work, one vote; not weighted. Psychology and psychiatry: experiments only, and one work moves a share by 5 to 9 points.",
                 "Harm: to body, life, mind or genome. The problems go together, and harm is part of what the coders judged, so no row is the effect of one problem alone.",
                 "\"Using them as things\" is itself a verdict that the story condemns the act. Not found is not the same as absent: works seldom say that nobody was harmed (last row).",
                 "Not asked: added after most genetics works were coded. Two genetics works with no research act to link are left out. Series are judged whole in genetics, by one episode elsewhere."):
        text(20, y, line, 12, MUTED)
        y += 17
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{y + 6}" viewBox="0 0 {width} {y + 6}" font-family="system-ui, Helvetica, Arial, sans-serif"><defs><pattern id="hatch" width="7" height="7" '
           f'patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="7" height="7" fill="#ffffff"/><line x1="0" y1="0" x2="0" y2="7" stroke="#e2e1dc" stroke-width="2"/></pattern></defs>'
           f'<rect width="{width}" height="{y + 6}" fill="#ffffff"/>' + "\n".join(parts) + "</svg>\n")
    (HERE / "heatmap.svg").write_text(svg, encoding="utf-8")
    with (HERE / "heatmap.csv").open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n"); out.writerow(["problem", "field", "among", "works_with_it", "works", "percent", "low", "high"]); out.writerows(table)


if __name__ == "__main__":
    main()
