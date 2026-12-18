# Feedback: fact-p1-b06-c2 (tt0866432 Painkiller Jane)

## (a) Rules that were unclear
- S1/S8 on a premise-only series: the enrichment table lists ten "Neuro-of-the-week" episodes as one row. Sheet §2 says each stand-alone genetic episode is a unit, but most of these have only a DNA test. I made one unit "Neuro-of-the-week episodes" (kind `episode`), which is not one story. A kind such as `group` or a rule for premise-only episodes is needed.
- Reveal/conceal technique: §5.4 says a genetic reveal has `trait` not `none`, but gives no `technique` for a reveal or conceal that does not come from a test. I used `not_stated` (Roberts's reveal, Andre's conceal, Abby's reveal of her twin) and `molecular_test` only where the fact came from a DNA test. An explicit line is needed.
- `use` of trial participants (Roberts, "Helios"): the dossier calls the trials a growth-hormone programme and also "genetic research". No rule says whether the act is genetic when the link is only suggested. I coded technique and trait `not_stated`.
- Control of a made being through a designed brain region ("Get her ready", light and micro-bug): `use` or `damage`, and whether `by_heredity` applies ("to counter or reproduce a designed nature"). I chose `use`, `by_heredity: yes`.
- A creature made by a child's unconscious mind (Bolnar): agency `instinctive` or `nonvolitional`, and whether S1(b) covers acts from an inherited variant in an ordinarily conceived person. I coded it with a doubt.
- A fraudulent reveal that happens to be close to true (Baumgartner as "Andre": "Your dna has tested neuro positive"): `reveal` or `conceal`.
- Consent on `raise`: §5.6 says `not_applicable`, so Jane's reuniting of Kristoff with his mother carries no consent at all; fine, but it loses a fact.

## (b) Values needed that the lists lack
- `kind`/`mind` for "a creature from the id" produced by a mind: no value (I avoided coding it as a participant).
- `narrative_role` for a population that is both hunted and hunting (the Neuros): no neutral value besides `supporting`.
- `origin` for a population with several incompatible origin accounts: used `contested`; `mixed` would be more exact.
- A `knowledge` participant per episode is clumsy: I reused "whether a suspect is a Neuro" across units.

## (c) Where the sheet did not decide, ranked
1. How to segment a series whose premise is genetic and whose episodes are mostly formula (units, group unit, Neuros as a population with no single origin).
2. Whether Roberts's "creation" of Jane is a `create` (she existed as a child) or a `modify`; coded `create` with four product patients and technique `not_stated`.
3. Chronological ordering across units (G6) versus grouping by unit; I interleaved by episode, backstory first.
4. Powers given by one Neuro to non-Neuros (The League) and powers from an injury (Beeman): not coded, as not described as genetic.
5. Whether the Vono-Bar is genetic (the German article says "Neurovirus"; the dialogue only "neurological enhancement"): not coded, per the drug rule.
6. `by_heredity` on the chipping and confinement of Neuros (done because of the aberration): coded `yes`, technique `none`.

## (d) Units too thin to code
- None left out, but "Neuro-of-the-week episodes" is thin as a unit: 6 actions (two DNA discovers, one falsified test, Simon's plea and blank chip, the twins' reveals).
- S1E16 "Thanks for the Memories" (clip show) has no dossier and no action.
- Episodes with no genetic act beyond the premise (E2, E4, E5, E7, E9, E11, E15, E17) have no action of their own.

## (e) Minutes per work
- tt0866432: about 45 minutes (reading the series dossier, enrichment and 21 episode dossiers took about half; the validator passed at the first run with 0 errors and 0 warnings).
