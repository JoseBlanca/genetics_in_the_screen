# Feedback, facts-b09-c1

## (a) Rules that were unclear
- **A weapon pathogen that nobody says was engineered** (§5.4, biological agent; *Pandemic*: "They're testing a weapon... a biological weapon. And a perfect one"). "Harming with a made pathogen stays genetic", but the files only say it is a weapon, not that it was made or how. I coded the releases `biologic` and did not code a `create`.
- **How far S1 (c) reaches in a crime plot** (*Born to Kill*: Lucas "escapes on the way to prison"; "Lucas takes a hostage"). One `caused_by` step from the DNA match is the arrest; the escape and the hostage are two, and he acts to protect the child, not from his status. I left them out, although S9 asks for the end of a central participant's story (his end is not stated).
- **Order with time travel** (*The Last Mimzy*: the "damage done to DNA by ecological catastrophes" lies in the future and causes everything). G6 does not say whether the calendar or the causes rule. I followed the causes.
- **Consent of a child who helps willingly** (*The Last Mimzy*: "Mimzy absorbs a tear from Emma containing her DNA"). The key gives `no_one`, which reads as if she had been used against her will.
- **Halt when only the site is lost** (*Extinction*: "the North American facility is lost" but "our plans remain unchanged"). I coded a `halt` with agent `not_stated`.
- **`access` for a secret act on one child** (*A Number*). The first question of the key gives `imposed`; the fourth, `not_applicable`. The first yes wins, so `imposed`.

## (b) Values missing from the lists
- `known_at_start`: a relation unknown to both A and B but known to a third (Salter knows that Bernard 1 is the source of the clones). `secret_to_both` loses who knows.
- No value for a gain of powers with no genetic or medical framing (the toys of *The Last Mimzy*); `care` is the closest.

## (c) Where the sheet did not decide, most important first
1. *Pandemic*: whether the weapon virus is genetic at all, and whether the Army is a stated or a `contested` agent (the film conveys it only by an accusation and the ending).
2. *Extinction*: whether Alice's powers are a genetic change (the dossier: "not explicitly described as genetic"; the White Queen: "Your blood has bonded with the T-virus").
3. *A Number*: whether Bernard 1 kills Bernard 2 `by_heredity`; no motive is stated.
4. *Born to Kill*: how much of the crime plot is on the thread (the copycat murder in, the escape and the hostage out).
5. *A Number*: `borne_out` `mixed` or `no` for "heredity decides who a person becomes".

## (d) Units too thin to code
None: no work is in units.

## (e) Minutes per work
The clock was read for the batch, not for each work: about 8 minutes in all for the five. The works were read one after another (each `central_conflict` written before the next was opened) and the last four coded together, so a time per work would be a guess.
