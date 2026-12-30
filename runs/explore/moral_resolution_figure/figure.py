"""Draws figure.svg from panel_a.csv and panel_b.csv, then figure.png (600 dpi at 180 mm) with Inkscape. Run after analyse.py:
uv run runs/explore/moral_resolution_figure/figure.py"""
import csv, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
INKSCAPE = "/Applications/Inkscape.app/Contents/MacOS/inkscape"
INK, MUTED, GRID = "#1a1a1a", "#55554f", "#e3e2dd"
LOSS, NONE, SIDE, FAN, GREYS = "#1c5cab", "#a9c9f2", "#dbe8fa", "#f1f6fd", {"compromise": "#8f8e89", "open": "#d3d2cc", "tragic": "#4a4a47", "no_ending": "#1a1a1a"}
W = 720  # 180 mm, so 11.3 units are 8 pt
read = lambda n: list(csv.DictReader((HERE / n).open(encoding="utf-8")))
a = {r["group"]: r for r in read("panel_a.csv")}
n = {k: int(r["n"]) for k, r in a.items()}
rows = {r["code"]: r for r in read("panel_b.csv")}
p = []


def text(x, y, s, size=11.5, anchor="start", fill=INK, weight=400):
    p.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-weight="{weight}">{s}</text>')


def rect(x, y, w, h, fill):
    p.append(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def line(x1, y1, x2, y2, stroke=MUTED, width=1.0, extra=""):
    p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{width}" {extra}/>')


# A
X, FULL = 12, 696
text(X, 20, "A", 15, weight=700)
text(X + 18, 20, "How do stories resolve competing goods?", 13.5, weight=600)
text(X, 45, f"All {n['all']} conflicts between two goods")
x, y, H, scale = X, 74, 30, FULL / n["all"]
for k in ("side", "compromise", "open", "tragic", "no_ending"):
    w = n[k] * scale
    rect(x, y, max(w - (1.5 if k != "no_ending" else 0), 1.2), H, SIDE if k == "side" else GREYS[k])
    if k == "side":
        side_w = w - 1.5
        text(x + w / 2, y + 19.5, f"Takes a side: {n[k]} (72%)", 12.5, "middle", weight=600)
    elif k in ("compromise", "open"):
        text(x + w / 2, y + 19.5, n[k], 12.5, "middle", "#ffffff" if k == "compromise" else INK, 600)
        text(x + w / 2, y - 6, {"compromise": "Compromise", "open": "Left open"}[k], 11, "middle")
    x += w
end = X + FULL
tx = end - (n["no_ending"] + n["tragic"] / 2) * scale
line(tx, y + H + 1, tx, y + H + 8)
text(tx + 1, y + H + 19, f"Tragic {n['tragic']}", 11, "end")
line(end - 0.6, y - 2, end - 0.6, y - 18)
text(end, y - 22, f"No ending {n['no_ending']}", 11, "end")
y2, y3 = y + H, 154
p.append(f'<path d="M{X},{y2} L{X + side_w:.1f},{y2} L{end},{y3} L{X},{y3} Z" fill="{FAN}"/>')
text(X + 10, y2 + 23, f"Only these {n['side']}: is the loss of the other good shown?", 11.5, weight=600)
text(X + 10, y2 + 38, "Loss is assessed only when the story endorses a side.", 11, fill=MUTED)
x, scale = X, FULL / n["side"]
for k, fill, ink, label in (("side: loss recorded", LOSS, "#ffffff", "Loss recorded"), ("side: loss not recorded", NONE, INK, "No loss recorded")):
    w = n[k] * scale
    rect(x, y3, w - (1.5 if fill == LOSS else 0), H, fill)
    text(x + w / 2, y3 + 19.5, f"{label}: {n[k]} of {n['side']} ({round(float(a[k]['percent']))}%)", 12.5, "middle", ink, 600)
    x += w

# B
T = 220
text(X, T, "B", 15, weight=700)
text(X + 18, T, "When do stories show the cost of their preferred choice?", 13.5, weight=600)
text(X, T + 19, "Share of the conflicts taking a side in which the loss of the other good is recorded", 11.5, fill=MUTED)
L, R, top, step = 236, 590, T + 56, 23
at = lambda v: L + (R - L) * float(v) / 100
main = sorted((r for c, r in rows.items() if c != "ALL" and r["thin"] == "no"), key=lambda r: -float(r["percent"]))
thin = sorted((r for c, r in rows.items() if c != "ALL" and r["thin"] == "yes"), key=lambda r: -float(r["percent"]))
gap = 26
bottom = top + step * (len(main) + len(thin) - 1) + gap + 14
for v in (0, 25, 50, 75, 100):
    line(at(v), top - 14, at(v), bottom, GRID)
    text(at(v), bottom + 15, f"{v}%", 11, "middle", MUTED)
o = rows["ALL"]
line(at(o["percent"]), top - 14, at(o["percent"]), bottom, INK, 1.2, 'stroke-dasharray="4 3"')
text(at(o["percent"]), top - 20, f"All {o['sided']}: {round(float(o['percent']))}%", 11, "middle")
text(R + 22, top - 20, "Loss / side taken", 11, fill=MUTED)
y = top
for r in [*main, None, *thin]:
    if r is None:
        text(X, y + 9, "Thin samples (fewer than 10)", 11, fill=MUTED, weight=600)
        y += gap
        continue
    few = r["thin"] == "yes"
    text(L - 16, y + 4, r["tension"] + ("†" if r["code"] == "MT-A1" else ""), 11.5, "end", MUTED if few else INK)
    line(at(r["low"]), y, at(r["high"]), y, "#a5a49e" if few else "#7fa6d8", 2)
    p.append(f'<circle cx="{at(r["percent"]):.1f}" cy="{y}" r="5" fill="{"#ffffff" if few else LOSS}" stroke="{MUTED if few else "#ffffff"}" stroke-width="1.5"/>')
    text(R + 22, y + 4, f"{r['loss']} / {r['sided']}", 11.5, fill=MUTED if few else INK)
    y += step
height = bottom + 24
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="180mm" height="{height / 4:.2f}mm" viewBox="0 0 {W} {height:.0f}" font-family="Helvetica, Arial, sans-serif">\n'
       f'<title>How stories about genetics resolve competing goods, and when they show the loss</title>\n<rect width="{W}" height="{height:.0f}" fill="#ffffff"/>\n' + "\n".join(p) + "\n</svg>\n")
(HERE / "figure.svg").write_text(svg, encoding="utf-8")
subprocess.run([INKSCAPE, HERE / "figure.svg", "--export-type=png", "--export-dpi=600", f"--export-filename={HERE / 'figure.png'}"], check=True)
