# Practitioners sheet (draft 5, 2026-12-20; after the recode)

You describe **how the work presents each person who does the work of a field that drives the story**
(genetics, assisted reproduction, medicine, medical research, psychiatry, psychology, the care of animals,
the study of nature: the field or fields are given with each person) [shared §5]: their temperament and
their relation to the work, as the story shows them. You write `<imdb_id>.practitioners.json` as
`practitioners_format.md` says. Each trait is your judgement of the story, from the evidence; the
definitions and examples below guide that judgement, they are not a list of cases to match.

## 1. Whom you code

The list of people to code is given with each work (from its judgements): every individual who is
a scientist or a clinician, and every individual who carries out, orders, pays for or argues for an
intervention of genetics or assisted reproduction, whatever their profession; in the other fields lay people
are not on the list (curator, 2026-12-26), but in the study of nature whoever studies is, amateurs included
(curator, 2026-12-25). Groups and organisations acting as one (a company, an army, a cult) are not coded here.
Code every person on the list; never add or drop one. If someone on the list is not who the dossier
describes, or someone is missing, write it in `doubts`.

A series coded in units: one record per person and unit they appear in, since a person can be shown
differently in each storyline.

## 2. Ground rules

| # | Rule |
|---|---|
| P1 | **As the work shows them.** Code what the story shows: what the person does, says and chooses, how others speak of them, how it ends. A cold hero is `cold`; an obsessive scientist the film admires is `obsessive`. Whether the work approves is coded elsewhere. |
| P2 | **Evidence.** Every value other than `not_shown` has one evidence line: a plot fact, a line of dialogue, or a characterisation the dossier or enrichment attributes to a source (`[wikipedia_en]`, a review), quoted or closely paraphrased with its source tag. A characterisation with no source tag, written by the dossier's author, is not evidence. |
| P3 | **`not_shown`** when the story gives no ground for a value. Do not fill a trait by default or by the stereotype of the role: a geneticist is not `rigorous` because scientists are, nor a nurse `warm`, nor a psychiatrist `cold`. A minor figure seen in one scene will usually be `not_shown` for most traits; that is a correct answer. The ordinary value needs its own evidence as much as the marked one: `committed`, `measured`, `team`, `aligned` only when the story shows it (defending the work, heeding a warning, colleagues at the bench, serving the employer's aims); a person who merely does the work, with nothing said either way, is `not_shown`. |
| P4 | **One value per trait**, the one that holds for most of the story. When the story turns on a change (a scientist who comes to regret the work, a mind that breaks down), give the value before the change and record the change (`changes`), with the moment of the story where it shows, in a few words. A twist that reveals what the person was all along (a kindly doctor unmasked as the experimenter) is not a change: code what they were. |
| P5 | **Stereotypes are not values.** Never write "mad scientist", "Frankenstein", "playing God" as a value. A sourced stereotype label may be evidence for the traits it states ("a mad scientist" for `mental_state: unstable`; "a brilliant but eccentric scientist" for `manner: eccentric`), but only when the scenes do not contradict it: what the story shows wins over a label. Cold, calculated cruelty is `cold`, not `unstable`. |
| P6 | **Blind.** Read only the files your prompt names. |
| P7 | **Harm and wrongs as the work frames them.** Where a trait turns on harm the person did (`remorse`, `redemption`, `fate_as`), count what the work presents as harm or wrong, not what you would: killing the monsters the story asks us to fear is not, by itself, harm to make amends for. |
| P8 | **The time of the story.** Code the person as the story shows them, not a past only reported (a former army post, research done decades before), unless the story turns on that past. |
| P9 | **Doubts.** Where the evidence is thin or two values are close, choose and write one line in `doubts` (person, trait, chosen, alternative, why). |

## 3. The traits

Every trait also takes `not_shown`. Examples are of well-known works.

**Only for a scientist or clinician.** `fixation`, `warmth`, `mental_state`, `manner`,
`practical_sense`, `life_outside_work`, `method` and `works_with` are coded only when `capacity` is
`scientist` or `clinician`. For a parent, an authority or anyone else they are `not_applicable`, with
no evidence and no change; `capacity`, `overreach`, `attitude_to_own_work`, `organisation` and the
endings (§4) are coded for everyone, except that for a person with `capacity` `other` (who does no work
of the field) `overreach`, `attitude_to_own_work` and `organisation` may be `not_applicable` (curator, 2026-12-22).

| Trait | Values | What it asks |
|---|---|---|
| `capacity` | `scientist` · `clinician` · `parent` · `authority` · `other` | In what capacity does the person do or order the work of the field? `scientist`: does research or makes beings; `clinician`: treats, nurses, assesses or tests patients, minds and animals included; `parent`: as a parent or would-be parent (choosing an embryo, commissioning a child, passing on a trait knowingly); `authority`: as a ruler, officer, official or boss who orders, funds or runs the work without doing it. One value per storyline (unit), the one that matters most for their work of the field in it: a person can be the boss in one storyline and the scientist in another, and the scientist-only traits follow. `other` with a line in `doubts` saying who they are; a person whose part is seeking or taking the intervention on their own body (a test subject, a patient after their own cure) is `other`, while a scientist who experiments on themselves stays `scientist`. What decides is what the person does with the field in the storyline, not their profession: a scientist or doctor who neither does nor orders the work of the field there is `other`, with the profession in `doubts`. Genetic work includes analysing or testing genetic material or a made organism; it does not include treating its effects, holding custody of it, explaining it or witnessing it; in the other fields, treating a patient is the work itself, and one who treats and also orders is `clinician`; who does research (`medical_research`) or studies nature (`nature_study`, an amateur too) is `scientist`, also when they are a doctor; one who both treats and does research has the value of the activity the story gives more weight, with a line in `doubts` on the other (their two activities are judged apart in the judgements; the traits here are of the person as a whole); giving a gene therapy to a patient is `clinician`. A person who both does and orders the work is `scientist` (curator, 2026-12-22). Never `not_shown`. |
| `fixation` | `balanced` · `obsessive` | Does one goal come before everything else? `obsessive`: the person sacrifices or overrides people, safety, health, law or their own life for it, or cannot stop when they should. Ambition alone is not obsession; what shows it is what they are willing to give up. The goal is the work of the field or what it serves (a cure for a child, a master race, power through a super-soldier); a fixation unrelated to it is `not_shown` here (P3), with a line in `doubts`; one unethical act done for a career is not `obsessive` [R 2026-12-22]. *Splice*: Elsa pursues the hybrid against her partner's protests and the company's orders → `obsessive`. |
| `overreach` | `measured` · `overreaching` | Does the person reach for a power the story treats as beyond human limits (to create or redesign life, to defeat death, to master nature or another's mind; or, in the study of nature, to keep or tame an animal the story shows as beyond control), or brush aside warnings that the work can get out of control? The power must be sought through the work of the field; warnings about danger to others count, spoken or as a broken safety rule; danger to oneself, moral protest and overconfidence do not [R 2026-12-22]. `measured`: they work within limits they recognise, or heed the warnings. In ordinary care, stating a risk, referring a patient on or following a protocol is `not_shown`; a warning that the act may kill the patient or subject counts. *Jurassic Park*: Hammond dismisses Malcolm's warnings and "spared no expense" → `overreaching`. |
| `attitude_to_own_work` | `committed` · `doubting` · `regretful` | How does the person regard their own work of the field (the work they do, order or take part in, forced or not; for a parent, the act they chose; hiding the work is not `committed` [R 2026-12-22])? `doubting`: misgivings, but goes on; `regretful`: repents of it, whether or not they act on it, including a hesitant "maybe it was a mistake" once the work is done. A line of regret about the work is this trait; it is also `remorse` only when it is regret for the people it harmed. Hammond ends wishing the park undone: `committed`, with a change to `regretful`. |
| `warmth` | `warm` · `cold` | How does the person relate to people emotionally? `cold`: detached, treats people (subjects, patients, family) as objects or means. A cold manner with a warm deed (rescuing a subject) is judged from the whole. Hatred or contempt for an enemy alone is not `cold`: judge how they treat people in general, those close to them included. |
| `mental_state` | `sound` · `unstable` | Is the person's mind sound? `unstable`: deranged, paranoid, breaking down, hallucinating, shown in scenes of delusion, breakdown or uncontrolled outbursts; a sourced "mad" label against calculated conduct is not enough (P5) [R 2026-12-22]. `sound` only when the story raises the question (someone calls the person mad, or they break down later) and their conduct shows a sound mind: a scientist locked up as paranoid whose report calls him "incurably sane". Calm, lucid or calculated conduct alone is `not_shown`. *The Fly*: Brundle goes from `sound` to `unstable` as the fusion advances. |
| `manner` | `conventional` · `eccentric` | Does the person keep to social conventions? `eccentric`: odd, out of step with norms (*Ball of Fire*'s professors). |
| `practical_sense` | `practical` · `unworldly` | Can the person cope with ordinary life? `unworldly`: brilliant in the field, inept or absent-minded outside it. |
| `life_outside_work` | `balanced` · `sacrificed` · `work_only` | `sacrificed`: loses relationships to the work; `work_only`: has no life shown outside it, and the story makes a point of it. A person simply never seen at home is `not_shown`, not `work_only`. |
| `method` | `rigorous` · `intuitive` | How does the person do science, as the plot shows it? `rigorous`: patient, methodical, no claim before the evidence; `intuitive`: leaps ahead, believes before the evidence. *Life Story*: Franklin `rigorous`, Watson `intuitive`. |
| `works_with` | `alone` · `team` | Does the person do the work of the field alone (a lone researcher, a private lab, a country doctor) or as part of a group of colleagues (a lab team, a programme, a ward)? Taken from what the story shows of the work, not from the employer. `team` needs fellow scientists or clinicians (a clinical team included); assistants or controlled helpers alone mean `alone` [R 2026-12-22]. |
| `organisation` | `independent` · `heads` · `aligned` · `against` · `coerced` | Does the person do the work of the field for an organisation (a company, a hospital, a museum, an army, a state, a university, a cult) or for another person's project (a patron who hires them), and how do they stand to its goals? `independent`: on their own account, for no organisation or patron; `heads`: owns or leads the organisation the work is done for, so that its goals are theirs to set (the owner of the company, the leader of the cult), not a manager or officer who answers to someone above them; `aligned`: shares the goals of an organisation or patron they serve; `against`: works inside it but against its goals (resists, sabotages, exposes, defects); `coerced`: works for it under force or threat (a captive scientist). A scientist who turns on their employer is `aligned` with a change to `against`. `heads` includes leading one's own group or lab with nobody above; serving an organisation outwardly for a private aim of one's own is `independent`; `coerced` includes mind control or conditioning, while obeying orders with no threat is `aligned` (curator, 2026-12-22). Being employed is not by itself `aligned` (P3); a practice of one's own is `independent`. Which organisation it is comes from the fact coding. |

## 4. How it ends for them

The story's ending for the person, as the work frames it. Each also takes `not_shown`, and
`changes` does not apply to these: they describe the end.

| Trait | Values | What it asks |
|---|---|---|
| `fate` | `downfall` · `success` · `unchanged` · `mixed` | Where does the story leave the person? `downfall`: death, ruin, capture, disgrace, loss of what they made or loved; `success`: they get what they sought, or are honoured, freed or saved; `unchanged`: the story ends with nothing coming of it for them, good or bad (the scientist who simply goes on); `mixed`: a real gain and a real loss. Judge the end of their story, not of the work: a scientist killed halfway through has `downfall`. A patient's recovery or death is the doctor's fate only when the story follows what it means for the doctor; a doctor last seen at work, with no closing scene, is `not_shown`. A fate the story only reports (a scandal decades before) counts when the story tells it. A foiled plan is a `downfall` (they lose what they sought) even if they escape. The fate is where the storyline leaves them; when the sources stop before their end, `not_shown` (curator, 2026-12-22). |
| `fate_as` | `punishment` · `reward` · `neither` | Does the work present that fate as following from what they did? `punishment`: their downfall comes as the consequence of their work of the field or their wrongs (the creation kills its maker, the experiment destroys the experimenter, the law catches up); `reward`: the story presents their success as earned by their own choices or efforts (a happy ending that simply happens to them is `neither`); `neither`: the fate is chance, someone else's doing, or unrelated to their deeds; for `unchanged`, `neither`. A villain whose plan is foiled and who escapes is `downfall` · `punishment` when the work presents the defeat as following from their deeds. For a `mixed` fate: `punishment` if the loss is presented as following from their deeds, `reward` if the gain is, else `neither` (curator, 2026-12-22). |
| `remorse` | `shown` · `none` | Only harm that comes from the person's work of the field counts here and in `redemption` (its victims, its subjects, what it unleashes), including harm done on their orders; other harm they do is not coded, nor a death that proper care could not prevent [shared §5]; a breach of consent and a medical error are harm, even if put right. Does the person show remorse for that harm: guilt, apology, regret for its victims? `none`: they did harm and the story shows them unrepentant to the end: shown after the harm defending, continuing or hiding it; when the sources say nothing of them after the harm, `not_shown`, and `redemption` `not_shown` too (curator, 2026-12-22). A person who did no harm is `not_shown`. Different from `attitude_to_own_work: regretful`, which is about the work: a scientist can be sorry for a death and still proud of the science. |
| `redemption` | `redeemed` · `not_redeemed` | For a person who did harm: does the work let them make amends and accept them (a sacrifice to stop their creation, undoing the harm, saving those they wronged)? `not_redeemed`: no amends, or amends the work rejects or that come too late; the person must be shown after the harm (silence is `not_shown`). A person who did no harm is `not_shown`. *The Fly*: Brundle's end is `downfall` and `punishment`: the experiment destroys him. |

Not coded here, because other steps already record them: the motives and aims of each act (facts),
whether the person weighs people first and the act of repentance (judgements), the event that ends
their story and their narrative role (facts), which organisation they act for, and their
expertise (facts).

## 5. Order of work

1. Read the work's enrichment file, its section on how each person doing the work
   is presented first, then the dossier; for a series, the episode dossiers the enrichment lists
   (`episodes/<id>.md`, beside the dossier).
2. For each person on the list, and each unit they appear in, set each trait (§3) and each ending
   (§4) with its evidence, or `not_shown`.
3. Write the file, check that it parses, and that every person on the list has a record.
