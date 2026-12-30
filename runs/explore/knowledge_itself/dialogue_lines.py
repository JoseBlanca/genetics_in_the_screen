"""R005: finds dialogue lines that speak for or against knowing, in the 422 works with a judged research (R003's cases.csv).
Case finding only: the patterns are a wide net, chosen by hand, and a hit is not an objection. Says too whether the line is in the files the
coders read. Writes scratch/dialogue_hits.csv (dialogue is copyrighted: not in git) and dialogue_coverage.csv. Run: uv run runs/explore/knowledge_itself/dialogue_lines.py"""
import csv, gzip, re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PATTERNS = {
    "forbidden": r"(?:not|never|n't) (?:meant|supposed|intended|ready|allowed) to (?:know|understand|see|discover|find out|learn|look|meddle|tamper)|forbidden (?:knowledge|science|fruit|research)|tree of knowledge|pandora|things? (?:man|men|mankind|humans?|we|people) (?:was|were|is|are|should|must)(?: not|n't)",
    "left_alone": r"(?:better|best) (?:left|not) (?:alone|unknown|unsaid|undiscovered|buried|to know|knowing|undisturbed)|(?:should|must) (?:just )?be left alone|(?:some|certain) (?:things|secrets|doors|mysteries|questions) (?:are|should|must|we|that)|(?:should|must) (?:never|not) have (?:been )?(?:discovered|found|opened|looked|known)|leave (?:well enough|nature) alone",
    "too_much": r"(?:know|knew|knows|learned|discovered) too much\b|too much knowledge|knowledge (?:is|can be) (?:a )?(?:danger|power|curse|burden)|dangerous knowledge|price of knowledge",
    "god": r"play(?:ing|ed|s)? (?:at )?(?:being )?god|god'?s (?:domain|work|territory|realm)|secrets? of (?:life|nature|creation|god)|against nature|laws? of nature|mother nature|tamper(?:ing|ed)? with|meddl(?:e|ing|ed) (?:with|in)",
    "limits": r"(?:science|scientists?|research|curiosity) (?:has|have|had|must have|needs?|without|knows? no|goes|gone|went) (?:gone )?(?:too far|limits?|bounds|boundaries|conscience|ethics|morals?)|curiosity (?:killed|kills)|just because (?:we|you|they|it) can|whether (?:or not )?(?:they|we|you) (?:could|should)|(?:burn|destroy|erase|delete) (?:all )?(?:the|your|my|his|her|our|their|this|that)? ?(?:research|notes|data|papers|formula|findings|records)",
    "in_favour": r"(?:pursuit|quest|search|thirst) (?:of|for) (?:knowledge|truth|understanding)|(?:advance|name|cause|sake|interests?) of (?:science|knowledge|human knowledge)|for science|(?:right|need|want|deserve)s? to know|scientific curiosity|knowledge (?:for|is|belongs|should|must)|(?:stop|stand in the way of|halt) (?:science|progress|knowledge)",
}
NETS = {k: re.compile(v, re.I) for k, v in PATTERNS.items()}
words = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def read_dialogue(i):
    p = ROOT / f"cache/opus/texts/{i}.txt.gz"
    if p.exists():
        with gzip.open(p, "rt", encoding="utf-8") as h:
            return h.read().splitlines()
    for q in sorted((ROOT / f"works/sources/{i}/dialogue").glob("*.txt")):
        return q.read_text(encoding="utf-8").splitlines()
    return []


def read_packet(i):
    files = [ROOT / f"works/dossiers/{i}.md", ROOT / f"works/dossiers/{i}.enrichment.md", *sorted((ROOT / "runs/shared").glob(f"run_*/dossiers/{i}*.md")), *sorted((ROOT / "runs/activity/main/packets" / i).rglob("*.md"))]
    return words(" ".join(p.read_text(encoding="utf-8") for p in files if p.exists()))


def write(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)


def main():
    with (ROOT / "runs/explore/why_research_negative/cases.csv").open(encoding="utf-8") as h:
        cases = list(csv.DictReader(h))
    fields = {}
    for r in cases:
        fields.setdefault(r["imdb_id"], []).append(f'{r["field"]}:{r["portrayal"]}')
    info = {r["imdb_id"]: r for r in cases}
    hits, coverage = [], []
    for i, r in info.items():
        lines, packet = read_dialogue(i), read_packet(i)
        n = 0
        for k, line in enumerate(lines):
            around = " / ".join(lines[max(0, k - 2):k + 3])
            pair = line + " " + (lines[k + 1] if k + 1 < len(lines) else "")
            kinds = [name for name, net in NETS.items() if (m := net.search(pair)) and m.start() < len(line)]
            if kinds:
                n += 1
                hits.append({"imdb_id": i, "title": r["title"], "medium": r["medium"], "research": "|".join(fields[i]), "kinds": "|".join(kinds), "line": k, "in_files": "yes" if len(words(line)) > 8 and words(line) in packet else "no", "context": around})
        coverage.append({"imdb_id": i, "title": r["title"], "medium": r["medium"], "research": "|".join(fields[i]), "dialogue_lines": len(lines), "hits": n})
    write("scratch/dialogue_hits.csv", hits); write("dialogue_coverage.csv", coverage)
    print("works", len(info), "with dialogue", sum(c["dialogue_lines"] > 0 for c in coverage), "with a hit", sum(c["hits"] > 0 for c in coverage), "hits", len(hits), "in the coders' files", sum(h["in_files"] == "yes" for h in hits))
    print(Counter(k for h in hits for k in h["kinds"].split("|")), Counter((c["medium"], c["dialogue_lines"] > 0) for c in coverage))


if __name__ == "__main__":
    main()
