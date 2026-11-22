"""Build the static website from data/titles/ into _site/.

Usage:
    uv run scripts/build_site.py [--out DIR]

Produces:
    index.html                main page: results, search, browsable grid
    titles/<imdb_id>.html     one page per entry
    search-index.json         data for the client-side search
    images/, assets/          posters, CSS, JS

All links are relative, so the output works when opened locally and when
served from a sub-path such as jblanca.net/movies/.
"""

import argparse
import hashlib
import json
import math
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

from eval_common import derive

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "data" / "titles"
IMAGES_DIR = ROOT / "data" / "images"
SITE_SRC = ROOT / "site_src"
LANG = "en"

TYPE_LABELS = {"film": "Film", "series": "Series", "episode": "Episode"}
EVAL_FIELDS = [
    ("overall_portrayal", "Overall portrayal of genetics"),
    ("intervention_outcome", "Outcome of the genetic intervention"),
]


def text_of(field: dict, lang: str = LANG):
    value = field.get(lang)
    return value if isinstance(value, dict) else None


SCOPES = [  # filter value, label; the first is the default view
    ("ge", "Genetics and eugenics"),
    ("gp", "Genetics"),
    ("g", "Genetics, including passing mentions"),
    ("eu", "Eugenics"),
    ("nn", "Nature versus nurture"),
    ("fo", "DNA forensics"),
    ("all", "All titles"),
]
DEFAULT_TOKENS = {"gp", "eu"}


def scope_tokens(entry: dict) -> list[str]:
    """gp genetics plot theme, gm genetics mention, eu eugenics, nn nature vs nurture, fo forensics.
    Titles not yet tagged count as genetics plot theme (what the database held before groups existed)."""
    sc = entry.get("scope", "pending")
    if not isinstance(sc, dict):
        return ["gp"]
    tokens = []
    if "genetics" in sc["groups"]:
        tokens.append("gp" if sc["prominence"] == "plot_theme" else "gm")
    if "eugenics" in sc["groups"]:
        tokens.append("eu")
    if "nature_nurture" in sc["groups"]:
        tokens.append("nn")
    if "forensics" in sc["groups"]:
        tokens.append("fo")
    return tokens


def view_model(entry: dict) -> dict:
    t = entry["title"]
    plot = text_of(entry["plot"])
    genetics = text_of(entry["genetics_summary"])
    sources = []
    for txt in (plot, genetics):
        for s in (txt or {}).get("sources", []):
            if s not in sources:
                sources.append(s)
    episode = entry["episode"]
    image = entry["image"] if isinstance(entry["image"], dict) else None
    themes = entry["themes"]["values"] if isinstance(entry.get("themes"), dict) else []
    evaluation = []
    ev = entry.get("evaluation")
    if isinstance(ev, dict):
        for key, label in EVAL_FIELDS:
            v = ev.get(key)
            if isinstance(v, dict):
                evaluation.append({"label": label, "value": v["value"].replace("_", " "),
                                   "key": v["value"], "rationale": v.get("rationale", "")})
    practitioners = []
    pr = ev.get("practitioners") if isinstance(ev, dict) else None
    if isinstance(pr, dict):
        for x in pr["value"]:
            practitioners.append({"name": x["name"], "framing": x["framing"], "valence": x["purpose_valence"],
                                  "purpose": ", ".join(v.replace("_", " ") for v in x["research_purpose"]),
                                  "rationale": x["rationale"]})
    fa = entry["links"]["filmaffinity"]
    return {
        "id": entry["imdb_id"],
        "title": t["en"],
        "original": t["original"] if t["original"] != t["en"] else None,
        "title_es": t["es"] if t["es"] not in (t["en"], t["original"]) else None,
        "year": entry["year"],
        "type": entry["type"],
        "type_label": TYPE_LABELS[entry["type"]],
        "documentary": entry["documentary"] == "yes",
        "episode": (f"{episode['series_title']}, season {episode['season']}, episode {episode['number']}"
                    if isinstance(episode, dict) else None),
        "image": image,
        "plot": plot["text"] if plot else None,
        "genetics": genetics["text"] if genetics else None,
        "ai_written": any(x and x["origin"] == "ai" for x in (plot, genetics)),
        "sources": sources,
        "themes": [th.replace("_", " ") for th in themes],
        "evaluation": evaluation,
        "practitioners": practitioners,
        "imdb": entry["links"]["imdb"],
        "filmaffinity": fa if fa.startswith("https://") else None,
        "scope": scope_tokens(entry),
        "nature_nurture": (entry["scope"]["nature_nurture"] if isinstance(entry.get("scope"), dict)
                           and entry["scope"]["nature_nurture"] != "not_applicable" else None),
    }


# Pie slices in a fixed order, the same in every chart; role -> colour in CSS.
SLICES = {
    "overall_portrayal": [("positive", "Positive", "pos"), ("neutral", "Neutral", "neu"), ("mixed", "Mixed", "mix"),
                          ("negative", "Negative", "neg")],
    "villain_present": [("yes", "Yes", "neg"), ("no", "No", "neu")],
    "harm_present": [("yes", "Yes", "neg"), ("no", "No", "neu")],
    # titles where nobody does genetic work ("none") are left out of the last two
}
MAIN_PIES = ["harm_present", "villain_present"]  # main page
PIE_TITLES = {
    "overall_portrayal": "How does genetics come across?",
    "villain_present": "Is there a villainous geneticist?",
    "harm_present": "Does genetics cause harm?",
}


def arc_path(start: float, end: float, r: float = 96) -> str:
    """SVG path of a pie slice between two fractions of the circle (0 = 12 o'clock, clockwise)."""
    if end - start >= 0.9999:
        return f"M 0 {-r} A {r} {r} 0 1 1 0 {r} A {r} {r} 0 1 1 0 {-r} Z"
    pt = lambda f: (r * math.sin(2 * math.pi * f), -r * math.cos(2 * math.pi * f))
    (x0, y0), (x1, y1) = pt(start), pt(end)
    large = 1 if end - start > 0.5 else 0
    return f"M 0 0 L {x0:.2f} {y0:.2f} A {r} {r} 0 {large} 1 {x1:.2f} {y1:.2f} Z"


def build_charts(values: dict[str, list[str]], preview: bool, fields: list[str]) -> dict | None:
    """values: field -> list of evaluation values, one per evaluated title; one pie per field in FIELDS."""
    if not any(values.values()):
        return None
    pies = []
    for field in fields:
        order = SLICES[field]
        keys = {key for key, _, _ in order}
        vals = [v for v in values.get(field, []) if v in keys]  # values without a slice are left out
        n = len(vals)
        slices, start = [], 0.0
        for key, label, role in order:
            count = vals.count(key)
            if not count:
                continue
            frac = count / n
            slices.append({"label": label, "role": role, "count": count, "pct": round(100 * frac),
                           "path": arc_path(start, start + frac)})
            start += frac
        pies.append({"title": PIE_TITLES[field], "n": n, "slices": slices})
    return {"pies": pies, "n": max(len(v) for v in values.values()), "preview": preview}


def preview_values(directory: Path) -> dict[str, list[str]]:
    """Ratings in DIR/claude*.json (rubric v5 format), e.g. one evaluator before cross-checking."""
    fiction = {p.stem for p in TITLES_DIR.glob("*.json")
               if json.loads(p.read_text(encoding="utf-8"))["documentary"] != "yes"}
    merged = {}
    for f in sorted(directory.glob("claude_[0-9]*.json")) + sorted(directory.glob("claude_redo.json")):
        merged.update(json.loads(f.read_text()))  # redo files come last and override
    ratings = [derive(r) for i, r in merged.items() if i in fiction]
    return {f: [r[f]["value"] for r in ratings if f in r] for f in SLICES}


GENRE_LABELS = {
    "science_fiction": "Science fiction", "horror": "Horror", "thriller": "Thriller", "crime_mystery": "Crime & mystery",
    "action": "Action", "adventure": "Adventure", "drama": "Drama", "comedy": "Comedy", "fantasy": "Fantasy",
    "animation": "Animation", "documentary": "Documentary", "superhero": "Superhero", "family": "Family",
}


def stats_records(entries: list[dict]) -> list[dict]:
    """One compact record per title for the statistics dashboard (stats.js)."""
    recs = []
    for e in entries:
        themes = e["themes"]["values"] if isinstance(e["themes"], dict) else []
        genre = e.get("tags", {}).get("genre")
        rec = {
            "y": e["year"],
            "th": themes,
            "g": [g for g in genre["values"] if g != "documentary"] if isinstance(genre, dict) else [],
            "s": scope_tokens(e),
            "pr": [],
        }
        sc = e.get("scope")
        if isinstance(sc, dict) and sc["nature_nurture"] != "not_applicable":
            rec["nn"] = sc["nature_nurture"]
        ev = e["evaluation"]
        if isinstance(ev.get("practitioners"), dict):  # evaluated titles only
            d = derive(ev)
            rec.update({
                "p": d["overall_portrayal"]["value"],
                "o": d["intervention_outcome"]["value"],
                "h": d["harm_present"]["value"],
                "v": d["villain_present"]["value"],
                "pr": [[x["framing"], x["affiliation"], x["research_purpose"]] for x in ev["practitioners"]["value"]],
            })
        recs.append(rec)
    return recs


def search_record(vm: dict) -> dict:
    return {
        "id": vm["id"],
        "title": vm["title"],
        "alt": " ".join(x for x in (vm["original"], vm["title_es"], vm["episode"]) if x),
        "year": vm["year"],
        "themes": " ".join(vm["themes"]),
        "text": " ".join(x for x in (vm["plot"], vm["genetics"]) if x),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=ROOT / "_site")
    parser.add_argument("--preview-eval", type=Path, metavar="DIR",
                        help="draw the charts from pilot ratings in DIR (labelled as a preview)")
    args = parser.parse_args()
    out: Path = args.out

    # The site covers fiction only (including dramatisations of real events); documentaries stay in the
    # database but are not published.
    entries = [e for e in (json.loads(p.read_text(encoding="utf-8")) for p in sorted(TITLES_DIR.glob("*.json")))
               if e["documentary"] != "yes" and e.get("site_exclusion", "not_applicable") == "not_applicable"
               and scope_tokens(e)]  # a title in no group is out of scope
    vms = sorted((view_model(e) for e in entries), key=lambda v: (v["year"], v["title"].lower()))

    env = Environment(loader=FileSystemLoader(SITE_SRC / "templates"), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    # Cache-busting: links to CSS/JS carry a hash of their content.
    digest = hashlib.sha256()
    for f in sorted((SITE_SRC / "static").rglob("*")):
        if f.is_file():
            digest.update(f.read_bytes())
    env.globals["asset_version"] = digest.hexdigest()[:10]

    if out.exists():
        shutil.rmtree(out)
    (out / "titles").mkdir(parents=True)
    shutil.copytree(SITE_SRC / "static", out / "assets")
    (out / "images").mkdir()
    for vm in vms:
        if vm["image"]:
            shutil.copy2(IMAGES_DIR / Path(vm["image"]["file"]).name, out / "images")

    entry_tpl = env.get_template("entry.html")
    for i, vm in enumerate(vms):
        prev_vm = vms[i - 1] if i > 0 else None
        next_vm = vms[i + 1] if i + 1 < len(vms) else None
        html = entry_tpl.render(root="../", e=vm, prev=prev_vm, next=next_vm)
        (out / "titles" / f"{vm['id']}.html").write_text(html, encoding="utf-8")

    themes = sorted({th for vm in vms for th in vm["themes"]})
    default = [vm for vm in vms if DEFAULT_TOKENS & set(vm["scope"])]
    counts = {k: sum(vm["type"] == k for vm in default) for k in TYPE_LABELS}
    extra = {k: sum(k in vm["scope"] and not DEFAULT_TOKENS & set(vm["scope"]) for vm in vms) for k in ("gm", "nn", "fo")}
    if args.preview_eval:
        values, preview = preview_values(args.preview_eval), True
    else:
        evaluated = [derive(e["evaluation"]) for e in entries
                     if isinstance(e["evaluation"].get("practitioners"), dict)]
        values = {f: [ev[f]["value"] for ev in evaluated if isinstance(ev.get(f), dict)] for f in SLICES}
        preview = False
    charts = build_charts(values, preview, MAIN_PIES)
    theme_keys = sorted({th for e in entries
                         for th in (e["themes"]["values"] if isinstance(e["themes"], dict) else e["themes"])})
    html = env.get_template("statistics.html").render(
        root="", themes=[(k, k.replace("_", " ")) for k in theme_keys], scopes=SCOPES,
        stats_json=json.dumps(stats_records(entries), separators=(",", ":")),
        genre_labels=json.dumps(GENRE_LABELS))
    (out / "statistics.html").write_text(html, encoding="utf-8")
    html = env.get_template("index.html").render(
        root="", charts=charts, titles=vms, themes=themes, counts=counts, total=len(default), extra=extra,
        scopes=SCOPES, first_year=min(vm["year"] for vm in default), last_year=max(vm["year"] for vm in default),
        n_documentaries=sum(vm["documentary"] for vm in vms))
    (out / "index.html").write_text(html, encoding="utf-8")

    (out / "search-index.json").write_text(
        json.dumps([search_record(vm) for vm in vms], ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
    print(f"Built {len(vms)} entry pages into {out} ({size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
