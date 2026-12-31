"""Keyness of words and two-word phrases in our titles' plot synopses against two references.

Usage (from the project root): uv run agents/tag_discovery/keyness.py

Target: the Plot / Synopsis / Premise sections of the English Wikipedia article of every published
title (in a scope group, not a documentary), from the cached sources (data/sources/<id>/wikipedia_en.txt).
Season and list pages are skipped, since they describe other episodes too. Same register as the reference. References:
  - film plots in general: the CMU Movie Summary Corpus (42,306 Wikipedia plot summaries),
    agents/tag_discovery/reference/cmu_plot_summaries.txt (fetched through webget);
  - general English: wordfreq word frequencies.
Statistic: Dunning's log-likelihood (G2) for significance and log2 ratio of relative frequencies
for effect size, as is usual in corpus linguistics. Terms must appear in at least MIN_DF titles,
so that one title's repetitions (character names) cannot make a term key. Mostly capitalised
words (names) are dropped, except all-caps acronyms (DNA).

For each key term, the themes most often carried by the titles that contain it show whether the
current vocabulary already covers it: coverage = share of those titles that carry its most
associated theme.
Writes agents/tag_discovery/keyness.json and keyness.md.
"""

import glob
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

from wordfreq import word_frequency

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "agents" / "tag_discovery"
MIN_DF = 8
G2_MIN = 15.13  # p < 0.0001, 1 d.f.
TOKEN = re.compile(r"[A-Za-z][A-Za-z'-]*[A-Za-z]|[A-Za-z]")
STOP = set("""a an the and or but if of to in on at by for with from as into onto over under about after before
between through during without within against among is are was were be been being has have had do does did
it its this that these those he she they them his her their him we you i me my our your who whom whose which
what when where why how not no nor so than then there here also too very can could will would shall should may
might must just only even still yet again ever never one two three s t""".split())


def tokens(text: str) -> list[str]:
    text = re.sub(r"\[[^\]]*\]", " ", text)  # citation labels like [wikipedia_en]
    text = re.sub(r"not stated in the sources", " ", text, flags=re.I)
    return TOKEN.findall(text)


PLOT_HEAD = re.compile(r"^==+ *(Plot|Synopsis|Premise|Plot summary|Summary|Story|Storyline|Episodes?) *==+ *$", re.I | re.M)


def plot_section(text: str) -> str:
    out = []
    for m in PLOT_HEAD.finditer(text):
        nxt = re.compile(r"^== [^=]", re.M).search(text, m.end())
        out.append(text[m.end():nxt.start() if nxt else len(text)])
    return "\n".join(out)


def g2(a: int, b: int, n1: int, n2: int) -> float:
    e1, e2 = n1 * (a + b) / (n1 + n2), n2 * (a + b) / (n1 + n2)
    return 2 * sum(o * math.log(o / e) for o, e in ((a, e1), (b, e2)) if o)


def main() -> None:
    # target corpus
    docs, themes_of = {}, {}
    for f in sorted(glob.glob(str(ROOT / "data/titles/*.json"))):
        e = json.load(open(f))
        sc = e["scope"]
        if e["documentary"] == "yes" or not isinstance(sc, dict) or not sc["groups"]:
            continue
        folder = ROOT / "data/sources" / e["imdb_id"]
        if not (folder / "wikipedia_en.txt").exists():
            continue
        url = next((m["url"] for m in json.load(open(folder / "manifest.json")) if m["file"] == "wikipedia_en.txt"), "")
        if re.search(r"season|series_\d|List_of|episodes", url, re.I):
            continue
        plot = plot_section((folder / "wikipedia_en.txt").read_text(encoding="utf-8"))
        if len(plot) < 300:
            continue
        docs[e["imdb_id"]] = tokens(plot)
        themes_of[e["imdb_id"]] = e["themes"]["values"] if isinstance(e["themes"], dict) else []
    caps, total = Counter(), Counter()
    uni, bi, df_uni, df_bi = Counter(), Counter(), defaultdict(set), defaultdict(set)
    for i, toks in docs.items():
        low = [t.lower() for t in toks]
        for t, l in zip(toks, low):
            total[l] += 1
            if t[0].isupper() and not t.isupper():
                caps[l] += 1
        words = [l for l in low if l not in STOP]
        uni.update(words)
        for w in words:
            df_uni[w].add(i)
        pairs = [f"{x} {y}" for x, y in zip(low, low[1:]) if x not in STOP and y not in STOP]
        bi.update(pairs)
        for p in pairs:
            df_bi[p].add(i)
    n_uni, n_bi = sum(uni.values()), sum(bi.values())

    # reference corpus: CMU plot summaries
    ref_uni, ref_bi = Counter(), Counter()
    for line in open(OUT / "reference/cmu_plot_summaries.txt", encoding="utf-8", errors="replace"):
        low = [t.lower() for t in tokens(line.partition("\t")[2])]
        ref_uni.update(l for l in low if l not in STOP)
        ref_bi.update(f"{x} {y}" for x, y in zip(low, low[1:]) if x not in STOP and y not in STOP)
    r_uni, r_bi = sum(ref_uni.values()), sum(ref_bi.values())

    def coverage(ids: set[str]) -> tuple[float, list]:
        c = Counter(t for i in ids for t in themes_of[i])
        top = c.most_common(3)
        return (top[0][1] / len(ids) if top else 0.0), [[t, n] for t, n in top]

    rows = []
    for kind, counts, dfs, n, ref, rn in (("word", uni, df_uni, n_uni, ref_uni, r_uni),
                                          ("phrase", bi, df_bi, n_bi, ref_bi, r_bi)):
        for term, a in counts.items():
            if len(dfs[term]) < MIN_DF:
                continue
            if kind == "word" and caps[term] / max(1, total[term]) > 0.7:
                continue  # mostly a proper name
            b = ref[term]
            score = g2(a, b, n, rn)
            lr = math.log2(((a + 0.5) / n) / ((b + 0.5) / rn))
            if lr <= 0 or score < G2_MIN:
                continue
            gen = None
            if kind == "word":
                wf = word_frequency(term, "en")
                gen = round(math.log2((a / n) / wf), 2) if wf else None
            cov, top = coverage(dfs[term])
            rows.append({"term": term, "kind": kind, "titles": len(dfs[term]), "count": a, "ref_count": b,
                         "g2": round(score, 1), "log_ratio_vs_films": round(lr, 2),
                         "log_ratio_vs_english": gen, "coverage": round(cov, 2), "top_themes": top})
    rows.sort(key=lambda r: -r["log_ratio_vs_films"] * math.log(r["titles"]))
    json.dump(rows, open(OUT / "keyness.json", "w"), ensure_ascii=False, indent=1)
    with open(OUT / "keyness.md", "w") as fh:
        fh.write(f"# Key terms in {len(docs)} Wikipedia plot sections vs {r_uni:,} words of general film plots\n\n")
        fh.write("| term | titles | log2 ratio vs films | vs English | coverage | top themes |\n|---|---|---|---|---|---|\n")
        for r in rows:
            fh.write(f"| {r['term']} | {r['titles']} | {r['log_ratio_vs_films']} | {r['log_ratio_vs_english']} | "
                     f"{r['coverage']} | {', '.join(f'{t} {n}' for t, n in r['top_themes'])} |\n")
    print(len(docs), "plot sections;", len(rows), "key terms")


if __name__ == "__main__":
    main()
