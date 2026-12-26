# Feedback: conflicts-b07-c1

## (a) The sheet

- **§6.2, MV-received_order "named wrong in itself"** (tt0280593): a maker who, after the harm,
  acknowledges God and judges himself a danger to mankind does not say that the making was playing
  God. I coded the entry; the row could say whether a maker's religious repentance is enough.
- **§3 MT-A1 against §6.2** (tt0480249, tt0407696): §3 admits MT-A1 when "a catastrophe follows from
  the making itself", while §6.2 says a disaster alone is only the welfare harm for a violation. When
  the maker's aim is respected but the maker is hardly a character (Krippin, one interview), it is
  unclear whether MT-A1 and MV-welfare should both be coded. I coded both.
- **§2 K7, one entry per kind of harm** (tt0345177): a persecuted researcher is harmed in knowledge,
  esteem and freedom by the same campaign, partly by the same acts. I coded three entries; the sheet
  does not say when a second kind of harm is only a facet of the first.
- **§7 `claimed_good`** (tt0345177): in an MV-knowledge by orthodoxy, the violators claim to defend
  true science, so claimed and violated good are both `knowledge`. The sheet does not say if that is
  allowed.
- **§7 `outcome`** (tt0442896): "exposed at a cost the work shows" leaves out a secret that is exposed
  with no cost told (König). I used `unpunished`.
- **§7 `outcome`** (tt0345177): no value for a victim who escapes and is recognised elsewhere while the
  violators pay nothing. I used `prevails`.
- **§4 vices for freedom** (tt0407696): locking up a helper who refuses to go on is `ruthlessness` by
  its definition, but that vice is listed only under welfare. I used `coercion`.
- **§5 MT-C1 with animals** (tt0345177): the harm regretted is suffering (welfare), but pole 1 is
  dignity.
- **Works with two endings** (tt0480249): the sheet gives no rule. I followed the fact coding
  (theatrical); the other ending would change the MT-C1 answer and the AC-G1 result.

## (b) The fact coding

- **tt0345177:** no act for Seema's complaint and her decision not to have a child: the belonging pole
  of MT-D3 has a bearer and no acts, and a dossier quote carries it. No act for Roy's defence of his
  work before the Director, the lecture or the committee.
- **tt0345177:** action 11 (the letter held back) has no stated agent, so it is only evidence.
- **tt0480249:** no act for Anna's argument about God's plan and the colony: the faith pole of WK has
  no acts, and a dossier quote carries it. No act for her question about the dead subjects (MT-C1).
- **tt0442896:** the deaths in the lake and the break-in have no stated agent, and the dead are an
  unnamed group: no entry.
- **tt0407696:** action 9 (the objection to locking people up) has no stated speaker, so it could not
  be given to the grandson.
- **tt0280593:** no act for the plan to remove Gruber's brain apart from his kidnapping (action 22).

## (c) Minutes per work

Not measured per work: the works were read and coded together, not one after another. By the clock,
reading the works, coding all five and the first check took about 3 minutes in total (11:30:44 to
11:33:30), after reading the sheet; an even split is about 0.6 minutes per work.

The order also differed from the prompt: I read all five works first and then wrote all five files.
The dossiers, enrichments and fact codings were read in full, the last three fact codings through
`scratch/show_facts.py`, which leaves out empty and sentinel values. The entries are written by
`scratch/build.py`.
