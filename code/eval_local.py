"""Evaluate titles with a local model served by LM Studio (OpenAI-compatible API).

Usage:
    uv run code/eval_local.py INPUT.json OUTPUT.json --model MODEL_ID [--url URL]

INPUT.json is a blind evaluation input (as in runs/archive/eval_full/input_*.json).
OUTPUT.json gets the same format as the agent evaluators (sources and
amendments are empty: a local model cannot browse). The rubric is
docs/agent_docs/evaluate_titles.md. Titles already present in OUTPUT.json are
skipped, so an interrupted run can be resumed.
"""

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUBRIC = ROOT / "docs" / "agent_docs" / "evaluate_titles.md"

PURPOSE = ["benevolent", "malevolent", "revenge", "commercial", "military", "power", "curiosity", "personal",
           "ideological", "not_stated"]
VALENCE = ["positive", "negative", "mixed", "neutral", "not_applicable"]
FRAMING = ["hero", "villain", "ambivalent", "neutral"]
ROLE = ["creator", "deployer", "creator_and_deployer", "sponsor"]
OUTCOME = ["positive", "negative", "neutral", "mixed", "not_applicable"]
PORTRAYAL = ["positive", "negative", "neutral", "mixed"]
AFFILIATION = ["academia", "corporation", "government", "military", "medical", "religious", "criminal",
               "independent", "other", "unknown"]
THEMES = ["nazi", "eugenics", "genetic_engineering", "cloning", "hybrids_chimeras", "human_enhancement", "mutants",
          "nature_nurture", "heredity", "genetic_disease", "genetic_testing", "donor_conception", "genetic_discrimination",
          "dna_identification", "gene_therapy", "regeneration", "engineered_pathogens", "bioweapon", "pandemic", "zombies", "gmo", "de_extinction",
          "evolution", "post_apocalyptic", "human_experimentation", "animal_experimentation", "religion", "real_science"]


def rated(values: list[str]) -> dict:
    return {"type": "object", "additionalProperties": False, "required": ["rationale", "value"],
            "properties": {"rationale": {"type": "string"}, "value": {"enum": values}}}


PRACTITIONER = {
    "type": "object", "additionalProperties": False,
    "required": ["name", "role", "rationale", "research_purpose", "purpose_valence", "framing", "affiliation"],
    "properties": {
        "name": {"type": "string"}, "role": {"enum": ROLE}, "rationale": {"type": "string"},
        "research_purpose": {"type": "array", "items": {"enum": PURPOSE}, "minItems": 1},
        "purpose_valence": {"enum": VALENCE}, "framing": {"enum": FRAMING},
        "affiliation": {"type": "array", "items": {"enum": AFFILIATION}, "minItems": 1},
    },
}

SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["practitioners", "intervention_outcome", "overall_portrayal", "themes", "confidence"],
    "properties": {
        "practitioners": {"type": "array", "items": PRACTITIONER, "maxItems": 5},
        "intervention_outcome": rated(OUTCOME),
        "overall_portrayal": rated(PORTRAYAL),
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

1. **Practitioners** are any characters who carry out or deploy genetic work (scientist or not, human or not):
   a psychologist testing heredity, a farmer breeding animals, a villain using a stolen genetic formula, an
   insider releasing a man-made virus. Scientists who do nothing genetic are ignored. List each central one
   separately: a good creator and a villain who misuses the work are TWO entries, not one "ambivalent" one.
2. **Purpose vs valence vs framing.** `research_purpose` describes what the work is for. `purpose_valence`
   says whether the main aim, as the film presents it, helps or harms; profit counts as selfish (`negative`).
   `framing` is how the film presents the person. Use `ambivalent` only if the film itself presents that
   person as divided. For outcome and portrayal, use `mixed` only when good and bad are of comparable weight;
   a catastrophe followed by a late fix is still `negative`.
3. **What is a genetic intervention?** Something presented in genetic terms and actually done; the outcome also
   counts what genetic power leads people to do (a betrayal, an attempt on someone's identity), even if stopped. Diets, ordinary
   drugs, surgery or care for a patient with a genetic disease are NOT genetic: if nothing else genetic is
   done, outcome is `not_applicable` and the practitioner list is empty.
4. **Portrayal** is about genetic science and its practitioners, judged as the work's makers intended it for
   the audience of its time. It follows what the genetics LEADS TO in the story and how the story ENDS, not who
   is to blame: if genetic work sets off harm, even through human choices, and the story ends on an ominous or
   ironic note, it is `negative`. Follow the genetics the story is ABOUT (a routine therapy in the background
   does not make a cautionary tale `mixed`). A happy ending that the work presents as fake or dystopian
   (copies, conditioning) is `negative`. If a good character must RENOUNCE genetics as a temptation, the
   portrayal is `negative` even though the character is a `hero`. When genetics is incidental, `neutral`.
   Positive portrayals exist: e.g. scientists who save people with sequencing and a vaccine; biopics of real
   research. Use `mixed` only when good and bad really carry comparable weight.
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
              f"{result['intervention_outcome']['value']}, {[x['framing'] for x in result['practitioners']]} "
              f"({time.monotonic() - start:.0f} s)", flush=True)
    print(f"{len(out)}/{len(titles)} rated")
    return 0 if len(out) == len(titles) else 1


if __name__ == "__main__":
    sys.exit(main())
