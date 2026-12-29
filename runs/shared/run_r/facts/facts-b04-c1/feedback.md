# Feedback, facts-b04-c1

## (a) Rules that were unclear
- **Experiments by a psychiatrist on a patient's mind** (Zelig: "in experiments before them he becomes a psychiatrist, speaks French"; Bad Dreams: the switched drugs). The dossiers file them under medical research, and Zelig's settled fields keep `medical_research` as a mention; §2.1 says that psychiatry is never also `medical_research`. I coded `psychiatric` {experiment}.
- **A drug for the mind given by doctors with bodily theories** (Zelig, "the experimental drug Somadril hydrate"). "Drugs for the mind: psychiatric" is the rule when no profession is stated; here "doctors" is stated. I coded `medical`.
- **Sex between therapist and patient** (Beyond Therapy, "tries to get her to have sex with him"). §2.1 puts a doctor's love affair outside the field; §5.2 gives talking therapy a new action at "a breach of trust". Pursued inside the session, it could be either. I coded field `none`.
- **A guardian who takes a patient out of treatment** for profit (Zelig, "removes him with her lover Martin Geist"). I used the declined-care rule (`care`, stopped); its purpose slot ("that of what is declined") then says `heal`, which is not the guardian's.
- **A supernatural transformation by a bite** (Full Moon High). `modify` is always genetic, but the story has no genetics: I coded `damage`, field `none`.
- **Suicides driven by drugs** (Bad Dreams): outcomes of the drug switch, or acts of the patients. I coded outcomes.

## (b) Values needed and missing
- `social_axis`: `sexual_orientation` (Beyond Therapy; proposal written).
- `claim`: a theory about a mental disorder that says nothing of heredity (Bad Dreams, "a predisposition to suicidal tendencies"); `mind` is the closest.

## (c) Where the sheet did not decide, ranked
1. `psychiatric` against `medical_research` when a psychiatrist experiments on patients (Zelig 3, Bad Dreams 4).
2. How far the story outside the treatment is on the thread when the treatment is only `relevant` or starts the plot (Full Moon High; the attacks before the clinic in I Like Bats; the pistol in Beyond Therapy).
3. The field of a therapist's sexual pursuit of a patient.
4. `realism` when an ordinary treatment is applied to an impossible condition (Zelig, I Like Bats): I judged the treatment, not the condition.
5. A sign that may be a ghost or a drug vision (Harris in Bad Dreams): no slot for an uncertain event other than a doubt.

## (d) Units too thin to code
None: no series in this batch.

## (e) Minutes per work
From the clock at each validation, rounded; reading the sheets is not included.

| Work | Minutes |
|---|---|
| tt0082425 Full Moon High | 1.5 |
| tt0086637 Zelig | 1.5 |
| tt0091444 I Like Bats | 1 |
| tt0092646 Beyond Therapy | 1 |
| tt0094701 Bad Dreams | 1 |
