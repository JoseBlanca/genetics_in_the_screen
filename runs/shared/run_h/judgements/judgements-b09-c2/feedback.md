# Feedback: judgements-b09-c2

## The check command did not test these files

`codify.py check --run runs/shared/run_h --stage judgements --agent judgements-b09-c2` says
"0 files with problems", but it says the same when a file is broken on purpose (a reference to
action 99 and a missing direction, tt0621593). `status` stayed at 100/192 valid files with the
broken file and with the good one. I did not open the source, so I do not know why. The files were
checked instead with `scratch/verify.py`: references, entries, quotes, carried values, minimum set,
directions, scientist records and fields. It finds no problems. Please run the real check on them.

## (a) The sheet

- **Fields with relevance `mention`** ("The fields", §9, format §2): the facts list them in `fields`,
  the sheet says never to judge a field only in the background, and the format says that `fields`
  gives the fields that drive the story. I took `mention` as background and gave no direction,
  outcome or portrayal for it: `medical` in tt0621593 and tt0764037, `medical_research` in
  tt0768302. If the other coder gave them, the difference comes from this, not from the works.
- **§10, a cure that only repairs what the same practice caused** (tt0719102): the rule points to
  `negative` for `genetic`, while D5 and appendix C1 count such a cure as the science as rescuer. I
  chose `mixed`, because the cure is the whole story, by other hands, and the making is one line of
  backstory. The rule could say whether it covers a cure by others and a story about the cure.
- **§6, an experiment that harms** (tt0719102, act 3): the rule gives `condemned` for the victims'
  own failed cure, which the work regrets more than condemns.
- **§9, lay people in medical research** (tt0719102): patients who search for their own cure are
  "doing this work" and also lay patients. I recorded them as practitioners.
- **D3 against D4** (tt0621593, act 6 and ID): an argument for selling a drug without tests is `1` if
  read as using the intervention and `-1` if read as corrupting good research. I chose `-1`.
- **§6 values** (tt0764037, ID): there is no value for an idea shown to be false without blame;
  `condemned` is the closest.
- **§10, two records** (tt0719102, Donatello): the sheet does not say where `genetic` goes when a
  person does it together with `medical` and `medical_research`. I put it in the medical record.
- **§10, portrayal of `medical` when only lay people give the care** (tt0768302): the table asks how
  "those who practise" are shown, but family members are not practitioners. I chose `positive`;
  `neutral` is possible.
- **§8, value after a redemption** (tt0809076, Morgan and Swofford): only an apology is shown. I used
  `endorsed`, following the entry's `redeemed`; `contested` is possible.

## (b) Scientist descriptions

- Too thin for a real description: the Shredder and his scientists (tt0719102, one line of dialogue),
  Dr. Cramer (tt0768302, heard of through a phone call), the Kerns and Dr Hoffmann (tt0621593).
- Three to six sentences fit the main figures well (Dorner, Malinovsky, Donatello, Sydney). For the
  thin ones, three sentences is already more than the sources hold.

## (c) Facts and conflicts

- tt0764037, act 1: no harm outcome is coded, though Bill was injected for years under a lie.
- tt0809076, act 7: no outcome is coded for Galvatron's attack on Prime.
- tt0809076, acts 11 and 13: field `genetic` only as the thread of the germ; the cure is not genetic.
- tt0621593, act 2: Dr Hoffmann is an agent of the testing, while the enrichment gives the doctor
  `medical` only. Malinovsky's end is not told, so he has no fate.

## (d) Minutes per work

The five works were read and coded together, so there is no separate time for each. By the clock,
about 3 minutes passed from the first timed step (after the sheet and the first work were read) to
the five files written: under 1 minute per work on average, reading of the sheet not included.
