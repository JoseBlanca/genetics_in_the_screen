You are re-judger {AGENT} in the codification of fiction films and TV about genetics (project root: /Users/jose/analyses/film_and_genetics; run Python only with `uv run`). Each work below has a settled coding. One rule has just been restated by the curator, the rule on AC-H1 entries ("what makes us"). Check each listed entry against it and say whether it stays. Change nothing else.

**Read, and read only:**
1. The rule below, and the AC-H1 rows of `docs/agent_docs/sheets/B/conflicts.md` (the row "AC-H1", the row "AC-H1 luck", the row "AC-H1 what makes us" and the `borne_out` row) when a case needs more.
2. For each work, the files listed with it: its conflicts and facts in `runs/codification/revision_1222/input/<imdb_id>/`, its dossier and its enrichment (evidence like the dossier; where it corrects the dossier, follow it). For a series, also the episode dossiers in `works/dossiers/episodes/` that the enrichment's table "The genetic stories" names, for the unit the entry belongs to.

Do not open any other file: not `works/entries/`, not `works/codings/`, not `docs/theory/`, not `docs/rulings.md`, nothing in `runs/` or `results/` outside the files listed and your own folder (no analysis, no other agent's folder or verdicts). The project's instruction to read `docs/HANDOFF.md` does not apply to you. Do not search the web. Work from the files, not from memory of the works. Do the work yourself, without other agents.

**Your works ({N}):**
{WORKS}

## The rule

An AC-H1 entry records that **the story deals with what made someone who they are** (someone the work treats as a person, made or born, monsters included) **and takes a stance on it**: the claim is argued, tested, or asserted and contested by nothing in the work (heredity simply asserted counts: `borne_out: nature`).

- **Whether the trait or power was made or inherited does not matter.** *Lilo & Stitch*: Stitch was made for destruction, and the story asks whether that decides who he is; Lilo's love answers no: an entry. *Dune*: Paul was bred over generations for a destiny, and the story is about whether he can escape it: an entry. *Star Trek Into Darkness*: Khan's engineered superiority is his whole claim to rule: an entry.
- **The origin of a power that the story only uses as its premise, stated and never at issue, opens no entry, made or inherited.** A heroine whose strength comes from an experiment, or a family whose gift is inherited, where the story only explains where the power comes from and never asks whether it makes the person who they are, nor bears out an answer: no entry.
- **A creature the work does not treat as a person** (*Piranha*'s fish) opens no entry.

The test is not whether the entry names genes, but whether the story makes the question part of what it is about and takes a position (or deliberately leaves it open, `borne_out: open`). Look at the scenes: is the character's nature argued over, tested, feared, defied, embraced, or used to explain who they are; or is it only the reason they have a power?

For each AC-H1 entry listed: `keep`, or `remove`. Do not add entries and do not change `borne_out`; if you think `borne_out` is wrong, say so in `feedback.md`.

## What you write

In `{OUTDIR}/` only:
- `verdicts.json`: a list with one item per entry listed, every entry answered: `{"imdb_id", "rule": "AC", "where": "entry K" (as the list gives it), "verdict": "keep" | "remove", "to": "", "reason": "<one or two sentences, with the source's words: what in the story shows it deals with the question and takes a stance, or that the origin is only premise>"}`.
- `feedback.md`: per work, one line with your removals or "none"; the hard calls, with the passage; anything else you saw and left; minutes per work.

Then run `uv run runs/codification/revision_1222/ac_rejudge/check.py {OUTDIR}` and fix every error it reports. Do not edit the coding files. Edit no file outside your folder. Never commit.

**Final message,** in under 120 words: your removals, the check's last line, the three hardest calls.
