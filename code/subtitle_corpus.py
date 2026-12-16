"""Find new genetics titles in the OPUS OpenSubtitles corpus (v2024, English, raw), without AI.

    uv run code/subtitle_corpus.py scan      # one pass over the corpus zip: lines with genetics terms
    uv run code/subtitle_corpus.py score     # prefilter: score titles, set police DNA identification aside
    uv run code/subtitle_corpus.py recall    # how many of our own titles each score threshold keeps
    uv run code/subtitle_corpus.py extract IDS_FILE [--ours]   # full dialogue of many titles
    uv run code/subtitle_corpus.py get ID [ID ...]             # one title's or episode's dialogue, on demand

The zip is kept (curator, 2026-12-16): `get` extracts the dialogue of any title or episode in it
to cache/opus/texts/<id>.txt.gz (episodes under their own IMDb id); the dossier enrichment uses it.

The corpus zip (36 GB, cache/opus/) holds several subtitle files per IMDb ID; `scan` reads the
largest one of each. Its hits (each line with a genetics term, plus the line before and after) go to
cache/opus/hits/, so the prefilter can be tuned without reading the corpus again.

The prefilter (`score`) is plain rules. A DNA mention next to police words (match, sample, swab,
evidence, suspect, crime scene...) with no other genetics term in reach counts for nothing, nor do
idioms ("it's in my DNA") and the name Gene. What is left is weighted by term (genetics, clone,
eugenics, mutation...) and by how spread it is through the story. Titles already in the database are
marked. Output: runs/subtitle_discovery/scores.tsv, read by the AI pass that follows.
"""

import argparse
import csv
import gzip
import json
import os
import re
import sys
import zipfile
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZIP = ROOT / "cache" / "opus" / "opensubtitles_v2024_raw_en.zip"
HITS_DIR = ROOT / "cache" / "opus" / "hits"
TEXT_DIR = ROOT / "cache" / "opus" / "texts"
IMDB_DIR = ROOT / "cache" / "imdb"
OUT_DIR = ROOT / "runs" / "subtitle_discovery"
TITLES_DIR = ROOT / "works" / "entries"

# Wide net for the scan: any line with one of these is kept.
NET = re.compile(r"\b(dna|rna|genes?|genetic\w*|geneticist\w*|genom\w*|eugenic\w*|crispr|clon(?:e|es|ed|ing)\b|"
                 r"chromosom\w*|mutat\w*|mutant\w*|heredit\w*|inherited|recombinant|splic\w*|double helix|mendel\w*|"
                 r"embryo\w*|ivf|in vitro|sperm donor|egg donor|designer bab\w*|bioengineer\w*|genetically|"
                 r"nucleotide\w*|allele\w*|transgenic|hybrid\w*|paternity|virus\w*|viral|pathogen\w*|bio-?weapon\w*|"
                 r"biological (?:weapon|warfare|agent)\w*|germ warfare|outbreak\w*|contagion|plague)\b", re.I)

ID_RE = re.compile(r"/(\d+)(?:_\d+_\d+_\d+)?/[^/]+\.xml(?:\.gz)?$")  # <imdb> or <episode>_<series>_<season>_<number>
S_RE = re.compile(r"<s\b[^>]*>(.*?)</s>", re.S)
TAG_RE = re.compile(r"<[^>]+>")


# ---------------------------------------------------------------- scan

def members_by_imdb(zf: zipfile.ZipFile) -> dict[str, zipfile.ZipInfo]:
    """The largest subtitle file of each IMDb ID."""
    best = {}
    for info in zf.infolist():
        m = ID_RE.search(info.filename)
        if not m:
            continue
        imdb = f"tt{int(m.group(1)):07d}"
        if imdb not in best or info.file_size > best[imdb].file_size:
            best[imdb] = info
    return best


def lines_of(raw: bytes, name: str) -> list[str]:
    if name.endswith(".gz"):
        raw = gzip.decompress(raw)
    xml = raw.decode("utf-8", errors="replace")
    out = []
    for body in S_RE.findall(xml):
        text = " ".join(TAG_RE.sub(" ", body).split())
        if text:
            out.append(text)
    return out


def scan_chunk(job: tuple[int, list[tuple[str, str]]]) -> tuple[int, int]:
    index, items = job
    found = 0
    with zipfile.ZipFile(ZIP) as zf, gzip.open(HITS_DIR / f"hits_{index:04d}.jsonl.gz", "wt") as out:
        for imdb, name in items:
            try:
                lines = lines_of(zf.read(name), name)
            except Exception as exc:  # a damaged member: note it and go on
                out.write(json.dumps({"imdb": imdb, "member": name, "error": str(exc)}) + "\n")
                continue
            hits = [{"i": i, "text": t, "before": lines[i - 1] if i else "",
                     "after": lines[i + 1] if i + 1 < len(lines) else ""}
                    for i, t in enumerate(lines) if NET.search(t)]
            out.write(json.dumps({"imdb": imdb, "member": name, "lines": len(lines),
                                  "words": sum(len(t.split()) for t in lines), "hits": hits},
                                 ensure_ascii=False) + "\n")
            found += bool(hits)
    return len(items), found


def cmd_scan(args) -> int:
    HITS_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(ZIP) as zf:
        best = members_by_imdb(zf)
    print(f"{len(best):,} IMDb IDs in the corpus", flush=True)
    (HITS_DIR / "members.json").write_text(json.dumps({k: v.filename for k, v in best.items()}))
    items = sorted((k, v.filename) for k, v in best.items())
    size = 2000
    jobs = [(i, items[s:s + size]) for i, s in enumerate(range(0, len(items), size))
            if not (HITS_DIR / f"hits_{i:04d}.jsonl.gz").exists() or args.redo]
    done = total_found = 0
    with ProcessPoolExecutor(args.workers) as pool:
        for n, found in pool.map(scan_chunk, jobs):
            done += n
            total_found += found
            print(f"  {done:,} files read, {total_found:,} with a genetics term", flush=True)
    return 0


def read_hits():
    for path in sorted(HITS_DIR.glob("hits_*.jsonl.gz")):
        with gzip.open(path, "rt") as f:
            for line in f:
                yield json.loads(line)


# ---------------------------------------------------------------- prefilter

TERMS = {  # class: (pattern, weight)
    "genetics": (r"\bgenes\b|\bgene (?:therapy|editing|pool|sequenc\w*|splic\w*|expression)|"
                 r"\bgenetic\w*|\bgeneticist\w*|\bgenom\w*|\bcrispr\b|\bchromosom\w*|\brecombinant\b|"
                 r"\bdouble helix\b|\bmendel\w*|\bnucleotide\w*|\ballele\w*|\btransgenic\b|\bbioengineer\w*|"
                 r"\bgene[- ]?splic\w*|\bdna (?:sequenc\w*|strand\w*|structure|code|manipulat\w*)|"
                 r"\bsplic\w* (?:\w+ ){0,3}(?:dna|genes?)\b|\b(?:dna|genes?) splic\w*", 3),
    "eugenics": (r"\beugenic\w*|\bdesigner bab\w*|\bmaster race\b|\bselective breeding\b", 4),
    "clone": (r"\bclon(?:e|es|ed|ing)\b", 3),
    "mutation": (r"\bmutat\w*|\bmutant\w*", 2),
    "heredity": (r"\bheredit\w*|\binherited (?:disease|disorder|condition|trait|gene\w*)", 2),
    "reproduction": (r"\bembryo\w*|\bivf\b|\bin vitro\b|\bsperm donor\w*|\begg donor\w*", 1),
    "dna_kinship": (r"(?!x)x", 1),  # filled in by classify(): DNA about family ties
    "splicing": (r"\bsplic(?:e|ed|ing|er|ers)\b", 1),
    "dna": (r"\bdna\b|\brna\b", 1),
    # Lab-made pathogens count as genetics (curator ruling); a plain virus or outbreak counts little.
    "bioweapon": (r"\bbio-?weapon\w*|\bbiological (?:weapon|warfare|agent)\w*|\bgerm warfare\b|"
                  r"\b(?:engineered|man-made|manmade|synthetic|weaponi[sz]ed|lab-made|designer|modified) "
                  r"(?:virus|pathogen|bug|plague|disease|strain|bacteri)\w*", 4),
    "virus": (r"(?<!computer )\bvirus\w*|(?<!went )(?<!go )(?<!going )(?<!gone )\bviral\b|\bpathogen\w*|"
              r"\boutbreak\w*|\bcontagion\b|\bplague\b", 0.5),
}
TERMS = {k: (re.compile(p, re.I), w) for k, (p, w) in TERMS.items()}
# The singular "gene" only in lower case: "Gene" and "GENE:" are mostly a character's name.
TERMS["gene"] = (re.compile(r"\bgene\b(?!:)"), 3)
GENETICS_CI = TERMS["genetics"][0]

# A DNA mention in a window with one of these and no other genetics term is police identification.
FORENSIC = re.compile(
    r"\b(match\w*|samples?|swab\w*|evidence|codis|database|profile\w*|lab\b|labs\b|results?|came back|"
    r"fingernails?|semen|saliva|blood|hairs?|cigarette|rape kit|crime scene|suspects?|victims?|killer|perp\w*|"
    r"touch dna|partial|exonerat\w*|convict\w*|detective|forensic\w*|toothbrush|warrant|autopsy|coroner|"
    r"identif\w*|remains|dental|murder\w*|police|cops?|homicide|scene|trace|test(?:ed|s)?|prints?|fibers?|"
    r"kit|cheek|ran it|run it|hit on)\b", re.I)
# A DNA mention about family ties (a paternity test) is neither police work nor scientific genetics.
KINSHIP = re.compile(r"\b(paternity|maternity|father|mother|dad|daddy|mom|son|daughter|sibling\w*|brother|sister|"
                     r"related|biological|parent\w*|twins?|adopt\w*)\b", re.I)
IDIOM = re.compile(r"\b(?:in|into) (?:my|his|her|our|your|their|its|the [\w']+) dna\b|\bdna of (?:the|this|our)\b", re.I)
# The name Gene: a capitalised singular "Gene" that no genetics word follows.
NAMES_GENE = re.compile(r"\b(?:Gene|GENE)\b(?! (?:therapy|editing|pool|sequenc|splic|expression|drive|bank))")
CLONE_IT = re.compile(r"\bclon(?:e|ed|ing) (?:the |a |his |her |my |your )?(?:phone|card|sim|drive|number|account|"
                      r"key|site|website|server|hard drive|laptop|signal|badge|car)", re.I)
HYBRID = re.compile(r"\bhybrid (?:car|vehicle|engine)\b", re.I)


def classify(hit: dict) -> dict[str, int]:
    """Counts by term class for one line; forensic DNA becomes `dna_forensic`, worth nothing."""
    text = hit["text"]
    window = " ".join((hit["before"], text, hit["after"]))
    text_clean = IDIOM.sub(" ", NAMES_GENE.sub(" ", CLONE_IT.sub(" ", HYBRID.sub(" ", text))))
    counts = Counter()
    for cls, (pat, _) in TERMS.items():
        n = len(pat.findall(text_clean))
        if n:
            counts[cls] += n
    if counts.get("dna"):
        other_genetics = GENETICS_CI.search(window) or TERMS["clone"][0].search(window) \
            or TERMS["mutation"][0].search(window) or TERMS["eugenics"][0].search(window)
        if other_genetics:
            pass
        elif KINSHIP.search(window):
            counts["dna_kinship"] = counts.pop("dna")
        elif FORENSIC.search(window):
            counts["dna_forensic"] = counts.pop("dna")
    return counts


SCENE_GAP = 40  # lines: hits further apart than this are in different scenes


def score_title(rec: dict) -> dict:
    totals = Counter()
    scenes, last = 0, -10**6
    examples = []
    for hit in rec["hits"]:
        counts = classify(hit)
        totals.update(counts)
        weighty = sum(TERMS[c][1] * n for c, n in counts.items() if c in TERMS)
        if weighty:
            if hit["i"] - last > SCENE_GAP:
                scenes += 1
            last = hit["i"]
            if len(examples) < 3:
                examples.append(hit["text"][:120])
    score = sum(TERMS[c][1] * totals[c] for c in TERMS)
    kinds = sum(1 for c in TERMS if c not in ("dna", "dna_kinship", "splicing", "virus") and totals[c])
    return {"score": score, "scenes": scenes, "kinds": kinds, "totals": totals, "examples": examples}


def load_imdb() -> tuple[dict, dict]:
    """IMDb title basics (type, title, year, genres) and episode -> (series, season, episode)."""
    basics, episodes = {}, {}
    with gzip.open(IMDB_DIR / "title.basics.tsv.gz", "rt") as f:
        for row in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            basics[row[0]] = (row[1], row[2], row[5], row[8])
    with gzip.open(IMDB_DIR / "title.episode.tsv.gz", "rt") as f:
        for row in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            episodes[row[0]] = (row[1], row[2], row[3])
    return basics, episodes


NONFICTION = {"Documentary", "News", "Reality-TV", "Game-Show", "Talk-Show"}


def our_ids() -> set[str]:
    return {p.stem for p in TITLES_DIR.glob("*.json")}


def cmd_score(args) -> int:
    basics, episodes = load_imdb()
    ours = our_ids()
    rows = []
    for rec in read_hits():
        if "error" in rec or not rec["hits"]:
            continue
        s = score_title(rec)
        if s["score"] == 0 and not s["totals"].get("dna_forensic"):
            continue
        imdb = rec["imdb"]
        kind, title, year, genres = basics.get(imdb, ("?", "?", "?", "?"))
        series, season, number = episodes.get(imdb, ("", "", ""))
        series_title = basics.get(series, ("", "", "", ""))[1] if series else ""
        series_genres = basics.get(series, ("", "", "", ""))[3] if series else ""
        status = "ours" if imdb in ours or series in ours else \
            "nonfiction" if NONFICTION & set(f"{genres},{series_genres}".split(",")) else \
            "whole_series" if kind == "tvSeries" else \
            "other" if kind in ("videoGame", "podcastEpisode", "podcastSeries", "musicVideo") else "new"
        rows.append({"imdb": imdb, "status": status, "score": s["score"], "scenes": s["scenes"],
                     "kinds": s["kinds"], "dna_forensic": s["totals"].get("dna_forensic", 0),
                     **{c: s["totals"].get(c, 0) for c in TERMS},
                     "words": rec["words"], "type": kind, "title": title, "year": year, "genres": genres,
                     "series": series, "series_title": series_title, "season": season, "episode": number,
                     "examples": " | ".join(s["examples"])})
    rows.sort(key=lambda r: (-r["score"], r["imdb"]))
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUT_DIR / "scores.tsv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    forensic_only = sum(1 for r in rows if r["score"] == 0)
    nonfiction = sum(1 for r in rows if r["status"] == "nonfiction")
    print(f"{len(rows):,} titles with a hit: {forensic_only:,} only police DNA identification (score 0), "
          f"{nonfiction:,} non-fiction (IMDb genre), {sum(1 for r in rows if r['status'] == 'new' and r['score']):,} "
          f"new fiction titles scored")
    return 0


def cmd_recall(args) -> int:
    """Of our titles found in the corpus, how many each threshold keeps, and how many new titles it lets in."""
    scores = {}
    with open(OUT_DIR / "scores.tsv") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            scores[r["imdb"]] = r
    entries = {p.stem: json.loads(p.read_text()) for p in TITLES_DIR.glob("*.json")}
    members = json.loads((HITS_DIR / "members.json").read_text())
    in_corpus = {i: e for i, e in entries.items() if i in members and e["type"] != "series"
                 and e.get("documentary") != "yes" and e["scope"]["groups"]}
    print(f"our films and episodes in scope that are in the corpus: {len(in_corpus)} of "
          f"{sum(1 for e in entries.values() if e['type'] != 'series' and e.get('documentary') != 'yes' and e['scope']['groups'])}")
    groups = {"plot_theme": lambda e: e["scope"].get("prominence") == "plot_theme",
              "mention": lambda e: e["scope"].get("prominence") == "mention",
              "forensics only": lambda e: e["scope"]["groups"] == ["forensics"],
              "nature_nurture only": lambda e: e["scope"]["groups"] == ["nature_nurture"]}
    new = [float(r["score"]) for r in scores.values() if r["status"] == "new"]
    print(f"{'threshold':>9} " + " ".join(f"{g:>20}" for g in groups) + f" {'new titles kept':>16}")
    for t in args.thresholds:
        cells = []
        for g, test in groups.items():
            ids = [i for i, e in in_corpus.items() if test(e)]
            kept = sum(1 for i in ids if i in scores and float(scores[i]["score"]) >= t)
            cells.append(f"{kept}/{len(ids)}")
        print(f"{t:>9} " + " ".join(f"{c:>20}" for c in cells) + f" {sum(1 for s in new if s >= t):>16,}")
    return 0


# ---------------------------------------------------------------- extract

def cmd_extract(args) -> int:
    """Full dialogue of the given IMDb IDs: to cache/opus/texts/<id>.txt.gz, or with --ours to
    works/sources/<id>/dialogue/opus_en.txt (our titles; not in the sources manifest)."""
    ids = [l.strip() for l in Path(args.ids_file).read_text().split() if l.strip()]
    members = json.loads((HITS_DIR / "members.json").read_text())
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    got = 0
    with zipfile.ZipFile(ZIP) as zf:
        for imdb in ids:
            if imdb not in members:
                continue
            text = "\n".join(lines_of(zf.read(members[imdb]), members[imdb])) + "\n"
            if args.ours:
                folder = ROOT / "works" / "sources" / imdb / "dialogue"
                folder.mkdir(parents=True, exist_ok=True)
                (folder / "opus_en.txt").write_text(text, encoding="utf-8")
                (folder / "opus_meta.json").write_text(json.dumps(
                    {"source": "OPUS OpenSubtitles v2024", "member": members[imdb], "words": len(text.split()),
                     "verified": "pending"}, indent=1) + "\n")
            else:
                with gzip.open(TEXT_DIR / f"{imdb}.txt.gz", "wt", encoding="utf-8") as f:
                    f.write(text)
            got += 1
    print(f"{got} of {len(ids)} extracted")
    return 0


def cmd_get(args) -> int:
    """Dialogue of the given IMDb IDs (titles or episodes) to cache/opus/texts/<id>.txt.gz."""
    members = json.loads((HITS_DIR / "members.json").read_text())
    if not ZIP.exists():
        print(f"the corpus zip is not there ({ZIP.relative_to(ROOT)}): download it first", file=sys.stderr)
        return 1
    TEXT_DIR.mkdir(parents=True, exist_ok=True)
    status = 0
    with zipfile.ZipFile(ZIP) as zf:
        for imdb in args.ids:
            out = TEXT_DIR / f"{imdb}.txt.gz"
            if imdb not in members:
                print(f"{imdb}: not in the corpus")
                status = 1
                continue
            if not out.exists():
                text = "\n".join(lines_of(zf.read(members[imdb]), members[imdb])) + "\n"
                with gzip.open(out, "wt", encoding="utf-8") as f:
                    f.write(text)
            print(f"{imdb}: {out.relative_to(ROOT)} (read with gzcat)")
    return status


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan")
    s.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    s.add_argument("--redo", action="store_true")
    sub.add_parser("score")
    r = sub.add_parser("recall")
    r.add_argument("--thresholds", type=int, nargs="+", default=[1, 2, 3, 4, 6, 8, 10, 15, 20, 30])
    e = sub.add_parser("extract")
    e.add_argument("ids_file")
    e.add_argument("--ours", action="store_true")
    g = sub.add_parser("get")
    g.add_argument("ids", nargs="+")
    args = parser.parse_args()
    return {"scan": cmd_scan, "score": cmd_score, "recall": cmd_recall, "extract": cmd_extract,
            "get": cmd_get}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
