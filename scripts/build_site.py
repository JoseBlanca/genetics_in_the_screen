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
import json
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent.parent
TITLES_DIR = ROOT / "data" / "titles"
IMAGES_DIR = ROOT / "data" / "images"
SITE_SRC = ROOT / "site_src"
LANG = "en"

TYPE_LABELS = {"film": "Film", "series": "Series", "episode": "Episode"}
EVAL_FIELDS = [
    ("geneticist_intent", "Geneticists' intentions"),
    ("intervention_outcome", "Outcome of the genetic intervention"),
    ("overall_portrayal", "Overall portrayal of genetics"),
]


def text_of(field: dict, lang: str = LANG):
    value = field.get(lang)
    return value if isinstance(value, dict) else None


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
    fa = entry["links"]["filmaffinity"]
    return {
        "id": entry["imdb_id"],
        "title": t["en"],
        "original": t["original"] if t["original"] != t["en"] else None,
        "title_es": t["es"] if t["es"] not in (t["en"], t["original"]) else None,
        "year": entry["year"],
        "decade": entry["year"] // 10 * 10,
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
        "imdb": entry["links"]["imdb"],
        "filmaffinity": fa if fa.startswith("https://") else None,
    }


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
    args = parser.parse_args()
    out: Path = args.out

    entries = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(TITLES_DIR.glob("*.json"))]
    vms = sorted((view_model(e) for e in entries), key=lambda v: (v["year"], v["title"].lower()))

    env = Environment(loader=FileSystemLoader(SITE_SRC / "templates"), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)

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

    decades = sorted({vm["decade"] for vm in vms})
    themes = sorted({th for vm in vms for th in vm["themes"]})
    counts = {k: sum(vm["type"] == k for vm in vms) for k in TYPE_LABELS}
    html = env.get_template("index.html").render(
        root="", titles=vms, decades=decades, themes=themes, counts=counts, total=len(vms),
        n_documentaries=sum(vm["documentary"] for vm in vms))
    (out / "index.html").write_text(html, encoding="utf-8")

    (out / "search-index.json").write_text(
        json.dumps([search_record(vm) for vm in vms], ensure_ascii=False, separators=(",", ":")), encoding="utf-8")

    size = sum(f.stat().st_size for f in out.rglob("*") if f.is_file())
    print(f"Built {len(vms)} entry pages into {out} ({size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
