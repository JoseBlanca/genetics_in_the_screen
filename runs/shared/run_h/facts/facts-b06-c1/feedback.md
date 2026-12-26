# Feedback, facts-b06-c1

## (a) Rules that were unclear

- **`backstory` in a film told as one long flashback** (tt0215225, "The story opens years after the main events"): read literally, "before the first scene as told" makes 14 of 19 actions backstory, although they are the main story. I followed the letter. The slot then says nothing about what is background.
- **Killing someone to take something from the body** (tt0277705, "the lethal injection given to take the agent from Bill"): §5.1 A3 says a killing is always `damage`, and A5 says that organs taken are `use`. I coded `damage`, purpose `material`.
- **Death on the operating table** (tt0215225, "the patient dies on the table"): §5.2 separates a death from the illness from harm done by the treatment, but the dossier does not say which it was. I coded the death as an outcome of the operation, `foreseen`.
- **A patient who is held and is offered a choice** (tt0277705, "offers the agent to her sister as a present, and lets her give the injection"): `coerced` or `agreed`. He gives freely, but under captivity and a claimed right to force him.
- **An unborn child who refuses to be born** (tt0242424, "birth refusal"): coded as a declined `care`. The rule speaks of declining a treatment.
- **Topics of `argue`** (tt0217498, "she asks Jack whether he will care for her"): every `argue` needs a topic, but a request to one person is neither an idea nor a practice. I made a `knowledge` participant.
- **Placement in a care facility** (tt0217498, Albert): `care` {nursing} or `confine`. I coded `care` with a harm to liberty.
- **`practice_status` when the performer's profession is not stated** (tt0279493, Smart Brother decodes the data): it is unclear whether an inquiry by a technician carries out a practice. I coded `not_stated`.
- **Mass drugging after the trial is over** (tt0279493, the chicken): it is not learning or developing, but it is a drug given to healthy people to change them. I kept `medical_research`.

## (b) Values needed that the lists did not have

- `claim`: an idea about what an illness takes from the person (tt0217498, "Diane with Alzheimer's"). In `proposals`.
- `purpose`: attending an ordinary birth (tt0242424). I used `heal`.
- `practice_status`: a practice that was once ordinary and has been abandoned (tt0242424, "the old-fashioned way"). I used `new`.
- `act`: founding, building or equipping an institution of a field, the opposite of `halt` (tt0215225, the new hospital). Left out, with a doubt.

## (c) Where the sheet did not decide, most important first

1. `damage` or `use` for a killing that harvests something (tt0277705, action 17).
2. `coerced` or `agreed` for a captive who consents in the end (tt0277705, action 17).
3. What the rifle does to the baby, and whether it is a killing or a "procedure" (tt0242424, action 9): here the dossier is silent, not the sheet.
4. `backstory` in a framed story (tt0215225).
5. The field of spreading a drug after its trial (tt0279493, action 5).
6. `care` or `confine` for a care facility (tt0217498, action 13).

## (d) Units of series too thin to code

None: the five works are films. tt0242424 is `coding_basis: thin`, because no source tells its resolution.

## (e) Minutes per work

By the clock, from the times printed after each validation; reading the sheets is counted with the first work.

| Work | Minutes |
|---|---|
| tt0215225 Surya Sikha | about 2.5 |
| tt0217498 Forget Me Never | about 1 |
| tt0242424 Désiré | about 1 |
| tt0277705 Final | about 1.5 |
| tt0279493 Undercover Brother | about 1.5 |

Helper scripts are in `scratch/`: `expand.py` writes the usual traits of an ordinary adult person into each participant, `check_quotes.py` checks that every quote is in the dossier or the enrichment. The codings of tt0217498, tt0242424, tt0277705 and tt0279493 were written as `scratch/<id>.src.json` and expanded.
