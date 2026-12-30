# Sheet: how a work portrays each thing that psychology does

Psychology here is what psychologists, psychoanalysts, counsellors and therapists do to people for their mind or to learn about it, or what is done in its name (by an impostor or a student, for instance). Psychiatry is not judged here. "Patient" below means whoever is treated, advised, assessed or studied: a client, a couple, a pupil, a volunteer. For each work, sort its psychological acts into four kinds, and judge each kind that is there **on its own**.

The question for each: **how does the work, from its makers' point of view and for the audience of its time, portray this activity?**

| Value | When |
|---|---|
| `positive` | the good clearly outweighs the bad |
| `negative` | the bad clearly outweighs the good |
| `mixed` | both have real weight, the smaller at least about a third |
| `neutral` | the activity is shown, with no notable good or harm and no view of it |
| `not_shown` | the work does not have this activity |
| `cannot_tell` | it has it, but the files do not show how it is presented |

`neutral` is never for missing evidence, and `cannot_tell` never for a hard choice: choose, and write the alternative in `doubts`.

## Step 1. Sort the acts

`acts.json` lists in `activity_acts` the psychological acts found by an earlier coder. Sort all of them. The other acts tell the story around them, but **the list can miss some**: when another act of `acts.json` is something one of these professions does to a patient as such, or by using a patient's trust or their power over one, sort it too, and name it in `doubts`. Give each psychological act its kind by **what it is done for** and by **whether the patient goes along with it**:

| Kind | What it is |
|---|---|
| `care` | assessing, treating, advising or looking after a patient for the patient's own good, and nothing in the files shows that it is against their will, by deceit or without their knowledge |
| `imposed_care` | the same, for the patient's own good, but against their will, by deceit, under threat or without their knowledge |
| `experiment` | trying something on people in order to learn, to prove an idea or to develop a method |
| `other_ends` | using psychology for an end that is neither the patient's good nor knowledge: to silence, punish, reform, control or get rid of somebody, to protect others from them, to get money, sex or information, to serve a court, a family or a state |
| `not_sorted` | an act that is none of these, such as gossip about a patient, whose end the files do not tell, or that is done by somebody of another profession and not in the name of psychology |

- **The end is that of whoever does or orders the act**, as the work shows it. When they say one thing and the work shows another, what the work shows decides. A relative who wants somebody out of the way and a doctor who honestly believes them ill: the doctor's act is care, imposed or not; if the doctor knows, `other_ends`.
- **When one orders and another does it,** the end of whoever does it decides, if they act in good faith; the orderer's own end is added only when the act really serves it.
- **Impostors** who treat in the name of psychology are judged. Their acts are `other_ends` when the story gives reason to doubt that they mean to help, also when their real end is never told; if they do mean to help, they are `imposed_care`, because the patient is deceived about who treats them.
- **Judge the end, not the result.** A treatment that harms is still care if it is given to help.
- **Will.** A patient who does not object, or of whom the files say nothing, is `care`. Being in a locked ward is not enough: the files must show that they refuse, resist, are forced, tricked or not told. A patient who agrees at first and is then held or treated against their will has acts of both kinds.
- **Deceived within a treatment they accepted:** when whoever treats them hides or falsifies something that matters to the treatment, the acts are `imposed_care` for as long as the deceit lasts, and `care` once the patient knows the truth and goes on.
- **Grudging patients:** complaint, mockery or pressure from friends and family is not enough: a patient who goes is `care`. It is `imposed_care` when somebody with power over them (a court, an employer, a school, a parent of a minor, an institution) makes them go against their will, or when they refuse and are treated all the same.
- **Agreement given for somebody** (a parent, a spouse, a judge) is not the patient's own: if the patient objects, it is `imposed_care`.
- **An assessment** takes the kind of what it serves: for treatment, care; for a court or an employer, `other_ends`. When it serves both, it has both kinds.
- **Ordered by a court:** finding something out for the court is `other_ends`; treating somebody to cure them, because a court orders it, is `imposed_care`.
- **An opinion or a plan about a patient given behind their back** (to a relative, for instance), for the patient's good, is `imposed_care`. So is a treatment that the patient rejects on hearing of it, even afterwards.
- **When one person is treated to cure another**, the act is care of the one to be cured. If the one treated is unwilling, it is `imposed_care`.
- **An untested treatment** given to help the patient is care, imposed or not. It is **also** an experiment when whoever gives it wants to learn, prove or develop something by it.
- **Keeping a dangerous patient locked up** for the safety of others is `other_ends`; when it is also for the patient's good, it has both kinds.
- **Abuse by staff** (cruelty, sexual abuse, theft) that uses their power over patients is `other_ends`. So is a therapist's use of a patient's trust for a crime or a plan of their own. What a psychologist does as a private person, to somebody who is not a patient, is no psychological act. Rough or careless treatment while caring is part of the care.
- **A study with volunteers** is an `experiment`, whether they agree, are deceived about it or are not told: say which in the reason. It is also `care` only when it is meant to help those who take part.
- **Tests:** a test to understand or help the one tested is care; to choose, rank or reject people for a school, a job, an army or a mission it is `other_ends`; to learn about minds in general it is an `experiment`.
- **Helping the police or a court:** questioning, testing or hypnotising somebody for them is `other_ends`. Describing an unknown criminal, or giving an opinion on somebody never met, is no act on a patient: `not_sorted` if it is listed.
- **Love or sex between a therapist and a patient** is `other_ends` when it uses the patient's trust or the therapist's power. The kind does not say that the work condemns it. A love that uses neither is no psychological act.
- **Several patients at once** (a couple, a family, a group): the act is `imposed_care` when one of them is there against their will, and also `care` for those who are willing.
- **Telling, hiding, stopping, freeing:** the act takes the kind of what it is about, also when whoever hides or tells does it to protect themselves. Those by somebody who fights psychology from outside are `not_sorted`, but they show what the work thinks of it.
- **Two ends at once:** an act may have two kinds. Do it only when the files show both ends.
- **Taking a patient out of treatment** for gain or spite is no use of psychology: it takes the kind of the treatment it stops, and its harm is not harm of that treatment.
- **What is said within a session** (advice, the patient's own answers) belongs to the session and takes its kind.
- **Mental care by somebody whose profession the files do not tell**, in a hospital or a psychiatric place, is left out when it is not in `activity_acts`.
- A mere mention is not enough. An act missing from `acts.json` but told in the summary still counts: judge it, and describe it in `doubts`.

## Step 2. Judge each kind that is there

- **On its own evidence.** The four values may be equal or different; none is expected. Each reason cites what belongs to its own kind.
- **Harm** counts against the activity when it comes from it, whether meant, foreseen, an honest error or an accident, and whether or not anybody is blamed. It counts whoever suffers it: patients, staff, relatives, bystanders. It weighs as much as the work makes of it. *Not* harm of the activity: the illness or the suicide it could not stop, unless the work blames the way it was done; or what others do for reasons of their own.
- **Benefit** counts for it when it comes from it: somebody cured, relieved, understood, kept safe, something of value learned. It counts whether or not anybody praises it. Undoing a harm that the same activity caused is not a benefit of its own.
- **Being against somebody's will, an experiment, or for other ends decides nothing by itself.** Ask what the work makes of it: it may present it as right, as wrong, or as ordinary.
- **Ridicule** is a view of the activity. When a work mocks it steadily, that is `negative`, even if nobody is hurt; a passing joke is `neutral`. Affectionate mockery of something that does people good is weighed against that good.
- **Little told is not nothing told.** One small act with no notable good or harm and no view of it is `neutral`. As soon as it does somebody a real good or harm, or the work takes a view of it, it is not.
- **Scenes that may be imagined** by a character count for what they say of the activity, but weigh less than what surely happens.
- **A character's opinion** counts as the work's view only as far as the story backs it.
- **A kindly or clever practitioner is not a benefit.** Without any good done to somebody or a view of the activity, it is `neutral`.
- **What the work says of it** counts too: how it is framed, what those the story backs say of it, how the story ends for it.
- **The activity, not the people.** A kind doctor can do what the work condemns. How they behave counts when it is in doing the activity.
- **Harm of one kind does not count against another**, unless the work ties them together. An act of two kinds can weigh on both; say which side of it weighs on which.
- When the ending reverses the rest of the story, the ending prevails, unless the work still values what came before; then `mixed`.
- When what happens and what the work says of it point different ways, what the work says prevails if it is clear.
- Never correct the work by today's view, nor by whether its psychology is right.
- A series gets one answer for the part of it that the files tell.

## What to write

One `<imdb_id>.json` per work:

```
{
  "imdb_id": "tt…",
  "acts": {"care": [orders], "imposed_care": [orders], "experiment": [orders], "other_ends": [orders], "not_sorted": [orders]},
  "care":         {"value": "…", "reason": "one to three sentences"},
  "imposed_care": {"value": "…", "reason": "…"},
  "experiment":   {"value": "…", "reason": "…"},
  "other_ends":   {"value": "…", "reason": "…"},
  "doubts": ["one line each"]
}
```

- Orders are the `order` numbers of `acts.json`. Every order in `activity_acts` is in at least one list. Other orders are there only when the list missed a psychological act; each is named in `doubts`. An act in `not_sorted` is in no other list.
- A kind with acts is never `not_shown`. A kind without acts is `not_shown`, unless the summary tells of one that `acts.json` misses (say so in `doubts`).
- The reason says what decides the value and cites scenes or lines. With `not_shown`, write what comes nearest, or "nothing near it".
- No null; empty lists are `[]`.
