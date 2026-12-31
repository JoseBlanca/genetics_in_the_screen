# Feedback: judgements-b09-c2

## (a) The sheet: unclear, missing, or forced choices

- **J4, a redeemed violator who also bears both poles of tensions** (tt0844894, Tom). J4 says to judge him at his value over the violating acts, "usually condemned"; it also says his other entries still carry, and those carry `contested`. I kept `carried` `contested` with a change to `endorsed`. The sheet could say which wins.
- **J4 against §6 "never endorsed"** (tt0437498 Kent and Q; tt0844894 Tom). A practitioner whose work brings the harm is never `endorsed`, but a redeemed one may change to `endorsed`. I read the first as a rule on the starting value only.
- **J4, one `redeemed` outcome for several violators** (tt0437498). The company shares the entry's `redeemed` but never turns. I judged it `condemned`, with no change.
- **§5, a protagonist who voices one pole in one conversation** (tt0502907, Cole). Carry-over makes the hero `contested`. I overrode to `endorsed`; the sheet has no case for a bearer whose part in the tension is small.
- **§5 and §6, a losing-pole act with a compassionate aim that brings the disaster** (tt0490240 actions 1-3; tt0844894 action 14). I overrode to `condemned`. The *Jurassic Park* case rests partly on profit and an ignored warning, so another coder may confirm `contested`.
- **§9, attacks on made beings** (tt0486761 actions 14, 15). A villain destroying experiments fits D4 (`-1`), D5 (`-1`) and D6 (`0`). I chose `0`.
- **§9, who is a practitioner**: someone who argues for the science in private talk (Claire, tt0502907: no); an executive who runs the experiment without being its coded agent (Isaacs, tt0490240: yes); an assistant who fetches the donor (Azura, tt0844894: no); paying clients (tt0844894: yes).
- **§6, antagonists with no will of their own**: unclear for a human turned into a creature (Maya, tt0490240) and for obedient made persons (the Leroy clones, tt0486761). Both `unmarked`.
- **§10, `intervention_outcome`** when genetics is only talked about (tt0502907): `neutral` or `not_applicable`. I chose `neutral`.
- **§10, `weighs_people_first`**: a warning given (Kent) or a refusal under threat (Jumba) was read as a choice shown, so `yes`.

## (b) Scientist descriptions

- Three to six sentences fit Kent, Jumba, Hämsterviel, Woods, Forbes and Tom. Tom and Woods needed long sentences to stay within the limit.
- Too thin: the company in tt0437498; the institute and its scientists in tt0502907 (none speaks or is named); Forbes's clients in tt0844894; Q's own attitude to the harm in tt0437498.
- For tt0490240 nothing states how Woods or Isaacs ends.

## (c) What the facts or the conflicts lacked

- tt0437498: the janitor, mortician, mayor and police chief are killed by coded acts but have no `story_end`.
- tt0844894: the same for Calderon. Tom's and Miranda's refusals of the donor plan are not coded as acts, so pole 1 of MT-C1 has none.
- tt0490240: Chris's betrayal, on which his deserved end rests, is only in an amendment; the gas threat to the intruders (action 10) has no outcome for them.
- tt0486761: the takeover of the Alliance has no action; Pleakley shares the ending act but has no `story_end`.

## (d) Minutes per work

The five works were read and coded together, not one after another as the procedure asks, so there is no
measured time for each. From the first clock reading (after the sheet and its format were read) to the
clean check: about 6 minutes for all five, a little over 1 minute per work on average.

The fact codings and conflicts of four works were read through a compact print (`scratch/show.py`)
that leaves out sentinel values (`none`, `no`, `not_stated`, `not_applicable`); tt0437498 was read in full.
The files were written by `scratch/build.py`. `codify.py check` reports 0 files with problems.
