"""Second screen (R008): the full dialogue of the 175 works, where it is held locally, for self-description under a label and for a closed or open future.
Reads coverage.csv, cache/dialogues and cache/opus/texts. Writes dialogue_hits.txt (matched lines with the line before and after) and adds the file and hit counts to coverage.csv.
Run after screen.py: uv run runs/explore/diagnosis_identity/screen_dialogue.py"""

import csv
import gzip
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
ILL = r"(?:craz(?:y|ier)|insane|mad\b(?! (?:at|with|about))|sick(?: in the head)?\b|ill\b|psycho\w*|schizo\w*|sociopath|paranoi\w*|bipolar|manic|autistic|addict\w*|alcoholic|neurotic|hysteric\w*|depressi\w+|a? ?freak|a? ?monster|abnormal|not normal|damaged|broken|incurable|obsessive|deranged|disturbed|a lunatic|a case\b|disorder)"
PATTERNS = {
    "self_label": re.compile(rf"\bI(?:'m| am|’m)(?: \w+){{0,3}} {ILL}", re.IGNORECASE),
    "what_i_am": re.compile(r"\b(?:what|who) I (?:really |truly )?am\b|\bpart of (?:me|who)\b|\bthe way I am\b|born (?:this|that) way|(?:not|more than) (?:my|your|a|the|his|her) (?:illness|disease|diagnosis|disorder|condition)", re.IGNORECASE),
    "closed": re.compile(
        r"(?:never|not|can't|cannot) (?:be|get|become) (?:normal|well|better|cured|sane|free of)|no cure|incurable|can't be cured|cannot be cured|always be (?:sick|crazy|like this|ill|mad|this way)|never change|can't change|"
        r"(?:end up|turn out|just|become) like (?:my|your|her|his|him|them) ?(?:mother|father|mom|dad|brother|sister|mum)?|runs in (?:the|my|your|our) (?:family|blood)|in (?:my|your) (?:blood|genes)|rest of (?:my|your) life|have (?:a )?(?:children|kids|normal life)|no future|too late for me",
        re.IGNORECASE,
    ),
    "diagnosis": re.compile(r"diagnos\w*|schizophreni\w*|bipolar|personality disorder|psychopath\w*|sociopath\w*|autis\w*|manic.depress\w*|\bOCD\b|obsessive.compulsive|post.?traumatic|anorexi\w*|dissociative|tourette\w*|borderline|mental(?:ly)? (?:ill\w*|disorder|patient)", re.IGNORECASE),
}


# The corpus file under this id is another episode (said in the packet's dialogue check); the right one is with the sources.
RIGHT_FILE = {"tt0519606": "works/sources/tt0519606/enrich_4.txt"}


def read_dialogue(imdb_id):
    """Lines of dialogue and where they came from; ("none", []) when no file is held."""
    if imdb_id in RIGHT_FILE:
        return RIGHT_FILE[imdb_id], (ROOT / RIGHT_FILE[imdb_id]).read_text(encoding="utf-8").splitlines()
    plain = ROOT / f"cache/dialogues/{imdb_id}.txt"
    if plain.exists():
        return str(plain.relative_to(ROOT)), plain.read_text(encoding="utf-8").splitlines()
    packed = ROOT / f"cache/opus/texts/{imdb_id}.txt.gz"
    if packed.exists():
        with gzip.open(packed, "rt", encoding="utf-8") as handle:
            return str(packed.relative_to(ROOT)), handle.read().splitlines()
    held = ROOT / f"works/sources/{imdb_id}/dialogue/opus_en.txt"
    if held.exists():
        return str(held.relative_to(ROOT)), held.read_text(encoding="utf-8").splitlines()
    return "none", []


def main():
    with (HERE / "coverage.csv").open(encoding="utf-8") as handle:
        works = list(csv.DictReader(handle))
    text = []
    for work in works:
        source, lines = read_dialogue(work["imdb_id"])
        work["dialogue_file"], work["dialogue_lines"] = source, len(lines)
        shown = []
        for name, pattern in PATTERNS.items():
            found = [i for i, line in enumerate(lines) if pattern.search(line)]
            work[f"hits_{name}"] = len(found)
            shown += [(i, name) for i in found]
        text.append(f"\n## {work['imdb_id']} {work['title']} ({work['year']}) {work['fields']} {work['screen']}")
        text += [f"{i + 1} [{name}] {' / '.join(s.strip()[:160] for s in lines[max(0, i - 1):i + 2])}" for i, name in sorted(shown)]
    with (HERE / "coverage.csv").open("w", encoding="utf-8", newline="") as handle:
        out = csv.DictWriter(handle, fieldnames=list(works[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(works)
    (HERE / "dialogue_hits.txt").write_text("\n".join(text) + "\n", encoding="utf-8")
    print(sum(w["dialogue_lines"] > 0 for w in works), "of", len(works), "with dialogue;", "without:", [w["imdb_id"] for w in works if not w["dialogue_lines"]])


if __name__ == "__main__":
    main()
