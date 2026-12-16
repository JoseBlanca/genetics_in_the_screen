# Prompt for the facts sheet writer

---

You are the writer of the **facts sheet** in a codification study of fiction films and TV about genetics (project: /Users/jose/analyses/film_and_genetics; read its CLAUDE.md first). The curator is a geneticist and decides methodology. Fact coding is pass 1 of a layered pipeline: facts, then conflicts, judgements, tags and script derivations, each read from the layers before it. The design document for facts is long (`2_facts.md`, draft 13, 682 lines) and was written for designers. Your job is to compile from it a **sheet for coders**: reliable, valid and small. Coders will read only your sheet, its format and the dossier, never the design documents.

## Read, in this order

1. `agents/codification/pipeline_spec.md` (the passes, §3 sheet sizes and style, §8 step 5)
2. `agents/codification/pilot/rulings.md` (the curator's decisions: the sheet must follow them)
3. `agents/codification/1_foundations.md` (principles, evidence rules, units, glossary)
4. `agents/codification/2_facts.md` (the rules to compile)
5. `agents/codification/pilot/format.md`, the facts part (the current JSON format) and `pilot/prompts/coder.md` (how coders were asked)
6. As examples of finished sheets for the later passes (style, size, how a rule is cited): `agents/codification/sheets/A/conflicts.md` and `sheets/A/conflicts_format.md`, `sheets/B/judgements.md`
7. What the later passes read from the facts: `sheets/A/conflicts.md` and `sheets/B/conflicts.md` (their pointers to facts fields), `sheets/A/judgements.md` and `sheets/B/judgements.md`, the scripts `trials/judgements/derive_common.py`, `trials/judgements/derive_A.py`, `trials/judgements/derive_B.py`, `trials/tags/derive_tags.py`
8. The findings about the facts in the trial reports: `trials/judgements/round1/report.md` and `round2/report.md` (§3), `trials/tags/round1/report.md` (§2), and the notes on facts in `sheets/A/notes.md` and `sheets/B/notes.md`

## Write

- `agents/codification/sheets/facts.md`: the sheet, at most 300 lines; worked examples may go in one appendix, `sheets/facts_appendix_examples.md`, at most 150 lines.
- `agents/codification/sheets/facts_format.md`: the output format of `<imdb_id>.facts.json`, with a complete short example.
- `agents/codification/sheets/facts_notes.md`: your notes (see below).

Write nothing else outside `agents/codification/trials/facts/writer/` (your scratch folder).

## What the sheet must do

1. **Keep every rule of `2_facts.md` draft 13 and the rulings that a coder needs**, in coder language: what to code, when, which value, the hard boundaries, as tables and decision keys rather than prose. Drop the design discussion, history and justification. Every rule you drop or merge goes in the notes with its reason.
2. **Keep the field names and values** of draft 13, because the scripts and the later sheets read them. Change one only to fix a problem below; list every changed, added or removed field or value in the notes, for the scripts.
3. **Move in `central_conflict`**: one sentence per work, written on first reading the dossier, before any other coding, never revised (rulings 2026-12-10; `3_judgements.md` §3.5). It now goes in the facts file.
4. **Fix what the trials found the facts do not show** (reports cited above):
   - **The action that ends a participant's story.** The judgements pass rates a fate for each participant whose story ends with a significant outcome (death, transformation, captivity, release…), set against its earlier acts; coders could not see which action ends a story and guessed. Make it a fact.
   - **Units in series.** A series coded in units (`1_foundations.md`, Units) has participants and actions that belong to one unit; participants carry no unit now. Make the unit visible wherever the later passes pool by unit.
   - **Facts missed in the tags trial** (check each against its dossier, `data/dossiers/<imdb_id>.md`, and its current fact coding, path in `trials/judgements/works.json`): *Annihilation* (tt2798920): the doubles are genetic copies but carry no `cloning` technique; *The Good Fight* (tt21209692): the gene therapy that is refused or not funded has technique `none`; *Never Let Me Go* (tt1334260): the donation regime has access `universal` though it is imposed on the clones; *Eureka* (tt1232285): evolution in the story gets no `evolution` technique; *Okja* (tt3967856): animal experimentation and *Looking for Eternity* (tt0098107): human experimentation are not visible (the derivation needs research acts: purpose `know`, or an untested intervention with purpose `enhance` or `mastery`). For each, find the rule that failed or is missing, and fix the rule, not the work: the sheet must give the right value on works like these.
5. **Fields that misfire or that nothing reads.** The context `audience` is `family` for works no one would call family films and no tag uses it any more. Check every field: if no later sheet, script or design document reads it, or the trials show it misfires and it cannot be fixed by a clear rule, propose dropping it in the notes (do not drop it from the sheet; the curator decides). The curator prefers dropping an unreliable field to adding rules for it.
6. **Settled rules from this month** are already in `2_facts.md` and the rulings (S1 (b) on made beings and conception, practitioners `by_heredity`, the genetic thread). Keep them.
7. **Judgement over counting.** The curator prefers the coder's judgement to mechanical tests where a rule cannot draw a sharp line; say so where it applies, with one or two examples, rather than piling up conditions.
8. **Examples:** prefer the examples of `2_facts.md` §7 and well-known films. Never use these held-out works, anywhere: *The Escape* (1914), *The Very Idea*, *Picnic on the Grass*, *Rabid*, *Street Fighter*, *Stargate Atlantis*.

## Notes (`sheets/facts_notes.md`)

- Sources: which documents and sections each part of the sheet compiles.
- Dropped or merged rules, with reasons.
- Every change to fields and values (added, renamed, removed), for the scripts.
- The fixes for item 4, case by case: the failed rule and the new rule.
- Proposals for the curator (fields to drop, rules you could not settle), each with a short plot context of any work it cites.
- Doubts: places where the design documents contradict each other or leave a value undecided.

## Rules

- Do not read `data/titles/` (the curator's ratings) or anything in `source_data/` (copyrighted).
- Do not read the coders' folders of the trials (`trials/*/round*/A1` … `B2`, `trials/tags/round1/A1` … `B2`): of the trial folders, read only the reports named above and the current fact codings named in item 4.
- Do not edit any file except the four you write; do not download anything; do not commit.

Your final message: under 300 words: the sheet's size, the main changes to fields, the proposals for the curator, and the files written.
