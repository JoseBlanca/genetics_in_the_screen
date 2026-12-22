# Scope check: the sheet

You decide, for each work, whether it belongs in a database of fiction about genetics, in which
groups, how relevant the genetics is to its plot, and, for nature versus nurture, which side the
story takes. Another agent decides the same works independently; the curator settles where you
differ. Decide from the evidence; never guess beyond it.

The rules for the groups are the section "Scope: groups and prominence" of
`docs/agent_docs/evaluate_titles.md` (read that section only: from its heading to the next `##`
heading, "Relevance" and "Nature vs nurture" included). This sheet adds the procedure and the output.

## Procedure, for each work

1. Read the dossier. For a series, also the episode dossiers in `works/dossiers/episodes/` that the
   dossier or the series' enrichment file names, and the enrichment file itself if it exists
   (`works/dossiers/<id>.enrichment.md`).
2. Run `uv run code/enrich_context.py <id>` (`--episodes` for a series) to see what dialogue exists.
   Where the dossier leaves a question open (is the gene inherited or made? does the story ask what
   makes the person?), search the dialogue for the words that settle it (`gene`, `DNA`, `heredit`,
   `clone`, `blood`, `born`, `raised`, …) with `zgrep -i` on the files it lists, and read around the
   hits. Quote what you use.
3. Decide the groups by the rules. Then, for genetics and eugenics content, the relevance:
   *what happens to the plot without it?*
   - `central`: the story is about it; without it there is no story;
   - `relevant`: a storyline, a recurring element or a turning point; without it part of the plot
     changes;
   - `mention`: a line, a scene or a background detail; without it the plot stands.
   Genetics in the backstory that creates the premise (the threat or the hero exists because of
   genetic work) is at least `relevant`.
4. For a series, give each storyline with genetic or eugenic content its own relevance to that
   storyline (an arc, or a single episode), and the series' relevance as a whole.
5. Write down every doubt: the question, the scenes that raise it, and what you chose.

Things the trial settled (also in the rules):
- A story only about who counts as family (a swapped baby, biological against social parents) is
  not nature versus nurture unless it asks what makes the person.
- Schoolbook facts (the father's chromosomes decide the sex) are not genetics.
- A DNA test used only to identify someone is `forensics`, which never stands alone.
- Ordinary medicine (a vaccine, a serum, a transfusion) is not genetics unless the story makes it
  genetic.
- Inherited character (evil, madness) is nature versus nurture; it is also genetics when the story
  shows genetic science at work on it (testing people for the gene).

## Output: `<imdb_id>.scope.json`, one per work, valid JSON, no null

```
{
  "imdb_id": "tt…",
  "agent": "<your agent name>",
  "in_scope": "yes" | "no",
  "groups": ["genetics", "eugenics", "nature_nurture", "forensics"],   // [] when out of scope
  "relevance": "central" | "relevant" | "mention" | "not_applicable",  // genetics or eugenics
                                                     // content; not_applicable when neither group
  "nature_nurture": "nature" | "nurture" | "both" | "not_applicable",
  "storylines": [                                    // series only; [] for a film or episode
    {"label": "<short name>", "episodes": ["tt…", …], "relevance": "central" | "relevant" | "mention",
     "content": "one line: the genetic element"}
  ],
  "reason": "two to four sentences: what the genetic content is and why these groups and this relevance",
  "evidence": ["a quote or dossier line, with its source label", …],   // at least one when in scope
  "doubts": [{"question": "…", "scenes": "…", "chose": "…"}]           // [] if none
}
```

`relevance` is the work's: for a series, that of the genetic content across the whole run (a
series is `central` when its genetic being or project is present throughout, even if some storylines are mentions; `relevant` when it belongs to one season or one villain). Central or relevant: see "Relevance" in `docs/agent_docs/evaluate_titles.md` (curator, 2026-12-22).
