# Doubts and notes of run_r (and run_s, two works). Not for coders

The psychiatrists' list (`runs/mind/lists.json`), started on 29 December 2026 by the session, on the curator's delegation ("use your own judgement").

## Decided by the session, for the curator to confirm
- **Only the psychiatrists' list is coded.** The psychologists' waits for the curator's decision 1 of `runs/mind/handoff.md`.
- **No separate trial:** the sheets already had the fields of the mind, tried on six works in `run_a`, and nothing was changed for this list.
- **The curator's rule of 28 December on weapon and property** went into the shared warnings sheet before this run (`runs/shared/sheets/CHANGES.md` §11). Works coded before do not have it.
- **Wrong subtitles, replaced by the next two of the draw** (*The Soul Keeper* tt0349995, *Web of Deception* tt0108530, coded in `run_s`): *From Beyond* 2006 (tt0865892; the text is the 1986 film's) and
  *Public Enemies* of RoboCop (tt0687760; the text is another episode's, apparently "Midnight Minus One"; its own is filed under tt0687754). `lists.json` is not changed: the two limits of the draw,
  and so the chances and weights of 1990-2009 central, have to be worked out again before weights are used. *From Beyond* 2006 is in the psychologists' list too.
- **Out, both checkers agreeing, not replaced:** *5150 Elm's Way* (tt1331291), psychiatry only a mention.

## Evidence
- *Secretos de familia* (tt13279628): the first agent missed the scene in the psychiatric residence and wrote "none found"; its dossier was written again by another agent. The first is in `logs/superseded/`.
  Every other dossier was compared with the reading of the list: none else lacks its field of the mind, but *Voices Carry* (tt0502809), where the doctor's profession is not stated.
- *Red Dragon* (tt0289765): the dialogue file has a commentary track after line 1650; the dossier says so.

## Scope
- 88 of 100 agreed. The other 12 are settled in `scope/rulings.json`, with the reason (`runs/mind/coding/settle_scope.py`); where the two split on psychiatry, the readers of the list broke the tie.

## Result (29 December 2026)
- 99 works coded and settled into `runs/shared/codings/`: 97 from `run_r` and 2 from `run_s`; 98 in full, and *Don't Open the Door* (tt11309740) with tags, facts and conflicts only. No failed agents;
  rules unchanged from start to end. None had a shared coding before. About 48.5 million tokens (46.9 in `run_r`, 1.6 in `run_s`), cache reads apart.
- One derivation error, *Psych:9* (tt0901504): the forced admission of a child, an act of the antagonist, had not been judged. A reviser added it as `unmarked`; the work's portrayal did not change.
- `psychiatric` is portrayed in 93 of the 98: 48 negative, 26 mixed, 13 positive, 6 neutral. Counts of the program, without weights: not an analysis.
- **The other 5 have no portrayal of psychiatry**, though they came from this list: *The Death of Richie* (tt0075923, profession not stated), *Listeners: The Whispering* (tt15170164, psychological),
  *Luciferous* (tt3970874, medical), *Eden* (tt5877196) and *What Doesn't Kill Us* (tt6050396), both medical and psychological. To be left out of any count about psychiatrists.
- Thin, by the coders' own account: *Relentless* (tt0098184), *Secretos de familia* (tt13279628), *The Girl on the Train* (tt8907992), *An Unjust Death* (tt2069189), *The Boys of St. Vincent* (tt0225219).

## Codings that may be wrong (nothing changed)
- *Don't Open the Door* (tt11309740): the session settled it as `genetic`, central, for its question of inherited evil; two coders object that the descent is supernatural and the dossier finds no genetics.
- *Dogra Magra* (tt0223154): two conflicts hold both professors guilty and cite act 10, which the facts give to Masaki alone.
- *The Brain Man* (tt2208020): act 17, the mother agreeing to the programme, has the psychiatrist as agent; Suzuki's story ends at act 14, but he acts again in 16.
- *The Soul Keeper* (tt0349995) and *Listeners* (tt15170164): the coders report that Spielrein and Minh, who later practise, are listed as lay people. Not checked by the session.
- People who treat, missing from the facts according to the coders (not checked): Marta Boll (*Die Physiker*), Dr Beadley (*Home Before Dark*), Dr Park (*Relentless*), Dunsmore (*Don Juan DeMarco*),
  Thompson (*Hunger Point*), Broadwin (*Basic Instinct 2*), Dr Lopez (*Episode #1.1*, tt11405300), Mira's doctor (*The Girl on the Train*).
- Poor translations of the dialogue: *Die Physiker*, *Creature with the Blue Hand*, *The Case Is Closed*, *The Boys of St. Vincent*, *Episode #1.1*, *Eden*.

## Rules the coders found unclear (not changed)
From a digest of the coders' feedback made by one agent; the counts are of batches in one stage, some approximate. The first six are also in `runs/codification/pending_problems.md`.
- **How much of a crime plot is part of the psychiatric story** when a therapy only starts it (facts, ~15 batches): *Red Dragon*, *Basic Instinct 2*, *Disrupted*.
- **Warnings missing:** someone declared mad to be silenced (13); a dangerous patient misjudged or released (8); harm to those who treat (~8).
- **Consent "never stated"** for people locked up: read literally, forced treatment gets no warning (12): *Between Wars*, *House on Haunted Hill*.
- **Is an illness "nature"?** And is "ill, so not responsible" an account of what someone is? (conflicts, ~11): *Der rote Rausch*, *Rampage*.
- **Psychiatrists who experiment on patients:** research too, or only psychiatry (scope, 8): *Bad Dreams*, *The Mad Whale*.
- **"Therapist" and nothing more:** which field of the mind (scope, 10); it bears on decision 2 of `runs/mind/handoff.md`.
- Acts done in madness, blackout or possession (~10); cruel "treatment", care or harm (~9); love between therapist and patient, an act of the field or private life (~9); events that may be dreamed (~9);
  the head of an asylum (~10); false memories (~5).
- **Tags:** the rule for `dystopia` fires on ordinary commitment and was overruled every time (25); escapes from asylums are not `escape`; a tag for love between therapist and patient is missing.
- **Sheet against program:** an unnamed person counts as a human agent in the sheet and the program warns of it; `practice_status: not_applicable` is refused where the sheet gives it.
