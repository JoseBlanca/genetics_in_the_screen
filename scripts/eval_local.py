"""Evaluate titles with a local model served by LM Studio (OpenAI-compatible API).

Usage:
    uv run scripts/eval_local.py INPUT.json OUTPUT.json --model MODEL_ID [--url URL]

INPUT.json is a blind evaluation input (as in agents/eval_full/input_*.json).
OUTPUT.json gets the same format as the agent evaluators (sources and
amendments are empty: a local model cannot browse). The rubric is
agents/evaluate_titles.md. Titles already present in OUTPUT.json are
skipped, so an interrupted run can be resumed.
"""

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUBRIC = ROOT / "agents" / "evaluate_titles.md"

PURPOSE = ["benevolent", "malevolent", "commercial", "military", "curiosity", "revenge", "personal", "ideological", "not_stated", "not_applicable"]
FRAMING = ["hero", "villain", "ambivalent", "neutral", "not_applicable"]
VALENCE = ["positive", "negative", "mixed", "neutral", "not_applicable"]
OUTCOME = ["positive", "negative", "neutral", "mixed", "not_applicable"]
PORTRAYAL = ["positive", "negative", "neutral", "mixed"]
AFFILIATION = ["academia", "corporation", "government", "military", "medical", "religious", "criminal",
               "independent", "other", "unknown", "not_applicable"]
THEMES = ["nazi", "eugenics", "genetic_engineering", "cloning", "hybrids_chimeras", "human_enhancement", "mutants",
          "nature_nurture", "heredity", "genetic_disease", "genetic_testing", "genetic_discrimination",
          "dna_forensics", "gene_therapy", "engineered_pathogens", "pandemic", "gmo", "de_extinction",
          "evolution", "human_experimentation", "religion", "real_science"]


def rated(values: list[str]) -> dict:
    return {"type": "object", "additionalProperties": False, "required": ["rationale", "value"],
            "properties": {"rationale": {"type": "string"}, "value": {"enum": values}}}


SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["overall_portrayal", "intervention_outcome", "research_purpose", "purpose_valence", "geneticist_framing",
                 "geneticist_affiliation", "themes", "confidence"],
    "properties": {
        "research_purpose": {
            "type": "object", "additionalProperties": False, "required": ["rationale", "value"],
            "properties": {"rationale": {"type": "string"},
                           "value": {"type": "array", "items": {"enum": PURPOSE}, "minItems": 1}}},
        "purpose_valence": rated(VALENCE),
        "geneticist_framing": rated(FRAMING),
        "intervention_outcome": rated(OUTCOME),
        "overall_portrayal": rated(PORTRAYAL),
        "geneticist_affiliation": {
            "type": "object", "additionalProperties": False, "required": ["rationale", "value"],
            "properties": {"rationale": {"type": "string"},
                           "value": {"type": "array", "items": {"enum": AFFILIATION}, "minItems": 1}}},
        "themes": {"type": "array", "items": {"enum": THEMES}},
        "confidence": {"enum": ["high", "medium", "low"]},
    },
}

SYSTEM_PREFIX = """You are an evaluator following the rubric below. You cannot browse the web: rate each title
from the material you are given (plot, genetics summary and, when present, a detailed source-based dossier,
which is the most complete and should guide you), plus what you reliably know about the work.
If the summaries and your knowledge are not enough, say so in the rationale and use confidence "low".
Ignore the rubric's instructions about sources, fetching pages, amendments and output files: just
return the JSON object for the single title you are given. Write each rationale before choosing
its value.

"""

# Rules the local models most often broke in the pilot, restated as a checklist.
# Examples are invented, not titles from the test set.
CHECKLIST = """

## Checklist: apply these before answering

1. **Who carries out the genetics?** Any character who carries out or deploys genetic work, scientist or not,
   human or not (a farmer breeding animals, a villain using stolen genetic technology). For example a psychologist raising an animal to test heredity against environment, a psychiatrist
   running a twin study, a doctor doing genetic tests, a backstory scientist who bred people. A character
   whose job is genetics or biotech also counts even if the job plays no part in the plot (then framing
   is `neutral`). Use `not_applicable` for framing ONLY when no such person exists at all.
2. **Purpose vs framing.** `research_purpose` describes what the genetic work is for, not whether the person
   is good. `geneticist_framing` is about the principal geneticist only (whose genetic work drives the plot);
   secondary scientists do not make it `ambivalent`. Use `ambivalent` only if the film itself presents the
   principal geneticist as divided. For outcome and portrayal, use `mixed` only when good and bad are of
   comparable weight; a catastrophe followed by a late fix is still `negative`.
3. **What is a genetic intervention?** Something genetic actually done: engineering, cloning,
   breeding or selection, genetic tests or sequencing, gene therapy, DNA identification, or an
   experiment on heredity. Diets, ordinary drugs, surgery or care for a patient with a genetic
   disease are NOT genetic interventions: if nothing else genetic is done, outcome is
   `not_applicable`. Example: parents who find a dietary treatment for their son's inherited disease →
   outcome `not_applicable`, purpose `not_applicable`, framing `not_applicable` unless a scientist does genetic work.
4. **Portrayal** is about genetic science and its practitioners. When genetics is incidental or only
   the backdrop for a story about something else, portrayal is `neutral`, not `mixed`.
5. **Themes:** only themes that drive a plot event or are an explicit subject; usually 1 to 3.
"""


def call(url: str, model: str, system: str, user: str) -> dict:
    body = {
        "model": model,
        "temperature": 0.2,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "response_format": {"type": "json_schema",
                            "json_schema": {"name": "evaluation", "strict": True, "schema": SCHEMA}},
    }
    req = urllib.request.Request(f"{url}/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as resp:
        data = json.load(resp)
    message = data["choices"][0]["message"]
    # With a JSON schema, LM Studio puts a reasoning model's answer in reasoning_content.
    return json.loads(message.get("content") or message.get("reasoning_content") or "")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--model", required=True)
    parser.add_argument("--url", default="http://localhost:1234/v1")
    args = parser.parse_args()

    system = SYSTEM_PREFIX + RUBRIC.read_text(encoding="utf-8") + CHECKLIST
    titles = json.loads(args.input.read_text(encoding="utf-8"))
    out = json.loads(args.output.read_text()) if args.output.exists() else {}
    for i, (imdb_id, t) in enumerate(titles.items(), 1):
        if imdb_id in out:
            continue
        user = json.dumps({"imdb_id": imdb_id, **t}, ensure_ascii=False, indent=2)
        start = time.monotonic()
        try:
            result = call(args.url, args.model, system, user)
        except Exception as exc:  # report and continue; rerun to retry
            print(f"[{i}/{len(titles)}] {imdb_id} FAILED: {exc}", flush=True)
            continue
        result.update({"sources": [], "amendments": [], "model": args.model})
        out[imdb_id] = result
        args.output.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
        print(f"[{i}/{len(titles)}] {imdb_id} {t['title']}: {result['overall_portrayal']['value']}, "
              f"{result['intervention_outcome']['value']}, {result['geneticist_framing']['value']} "
              f"({time.monotonic() - start:.0f} s)", flush=True)
    print(f"{len(out)}/{len(titles)} rated")
    return 0 if len(out) == len(titles) else 1


if __name__ == "__main__":
    sys.exit(main())
