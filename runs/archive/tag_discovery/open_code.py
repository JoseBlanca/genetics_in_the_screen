"""Open coding of every published title by the local model, blind to the project's theme vocabulary.

Usage (from the project root):
    uv run agents/tag_discovery/open_code.py --shard K/N [--model qwen/qwen3.6-27b]

For each published title (in a scope group, not a documentary) with a dossier, the model describes the
work in its own words along fixed dimensions, as short free-text descriptors. It never sees the
project's themes, so the descriptors can show what the vocabulary is missing. Shards let several
processes share the model's parallel slots; each writes agents/tag_discovery/open_codes_K.json and
resumes where it stopped.
"""

import argparse
import glob
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "agents" / "tag_discovery"

DIMENSIONS = {
    "biological_element": "the genetic, biological or medical element of the story (what is made, changed, inherited or spread)",
    "threat_or_creature": "what threatens people, or the creatures and beings in the story",
    "setting": "where and when the story takes place, and the state of the world",
    "scientists": "each scientist or doctor: what kind of person they are, what drives them, how they relate to other people and to their work (one descriptor per scientist; empty if none)",
    "institutions": "the organisations involved (companies, governments, armies, secret groups, churches...) and their role",
    "conflict_and_outcome": "what goes wrong, what the central conflict is, and how it ends",
    "social_themes": "the social, moral or philosophical questions the story raises (identity, family, class, race, religion, power...)",
    "other_motifs": "any other recurring motif, plot device or trope worth noting",
}
SCHEMA = {"type": "object", "additionalProperties": False, "required": list(DIMENSIONS),
          "properties": {k: {"type": "array", "items": {"type": "string"}} for k in DIMENSIONS}}
SYSTEM = ("You are a film scholar doing open coding of a set of films and TV works for a content analysis. "
          "Read the dossier and describe the work along each dimension below with short descriptors of 2 to 6 "
          "words each (as many as are relevant, usually 1 to 5 per dimension). Use plain, general terms a "
          "scholar would use to compare works (for example 'zombie outbreak', 'post-apocalyptic wasteland', "
          "'obsessed lone scientist'), not names of characters or places. Describe only what the dossier "
          "supports. Dimensions:\n" + "\n".join(f"- {k}: {v}" for k, v in DIMENSIONS.items()))


def call(url: str, model: str, user: str) -> dict:
    body = {"model": model, "temperature": 0.2, "reasoning_effort": "none",
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": user}],
            "response_format": {"type": "json_schema",
                                "json_schema": {"name": "codes", "strict": True, "schema": SCHEMA}}}
    req = urllib.request.Request(f"{url}/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as resp:
        message = json.load(resp)["choices"][0]["message"]
    return json.loads(message.get("content") or message.get("reasoning_content") or "")


def published() -> list[tuple[str, str]]:
    out = []
    for f in sorted(glob.glob(str(ROOT / "data/titles/*.json"))):
        e = json.load(open(f))
        sc = e["scope"]
        if e["documentary"] == "yes" or e["site_exclusion"] != "not_applicable" or not isinstance(sc, dict) or not sc["groups"]:
            continue
        if (ROOT / "data/dossiers" / f"{e['imdb_id']}.md").exists():
            out.append((e["imdb_id"], e["title"]["en"]))
    return out


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--shard", required=True, help="K/N")
    p.add_argument("--model", default="qwen/qwen3.6-27b")
    p.add_argument("--url", default="http://localhost:1234/v1")
    args = p.parse_args()
    k, n = map(int, args.shard.split("/"))
    titles = published()[k - 1::n]
    path = OUT / f"open_codes_{k}.json"
    out = json.loads(path.read_text()) if path.exists() else {}
    for i, (imdb_id, title) in enumerate(titles, 1):
        if imdb_id in out:
            continue
        dossier = re.sub(r"^<!--.*?-->\n", "", (ROOT / "data/dossiers" / f"{imdb_id}.md").read_text())
        start = time.monotonic()
        try:
            out[imdb_id] = {"title": title, **call(args.url, args.model, dossier)}
        except Exception as exc:
            print(f"[{i}/{len(titles)}] {imdb_id} FAILED: {exc}", flush=True)
            continue
        path.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
        print(f"[{i}/{len(titles)}] {imdb_id} {title} ({time.monotonic() - start:.0f} s)", flush=True)
    print(f"shard {k}: {len(out)}/{len(titles)} coded")
    return 0 if len(out) == len(titles) else 1


if __name__ == "__main__":
    sys.exit(main())
