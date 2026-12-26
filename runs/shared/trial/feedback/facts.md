# Facts and tags: what the trial's coders found unclear

**Basis.** 65 feedback files: 34 facts, 27 tags, 4 tag adjudication; 56 works, 36 of them coded twice. "Coders" are the feedback files raising a point. **(A)** = the curator decides; **(B)** = clarification of wording. "Pairs" are actions of two codings matched automatically (442): approximate. Every point still holds in the sheets.

## Problems, most important first

**1. Treating and research are not kept apart**, though decision 8 judges them apart. (A) `facts.md` §2.1 `medical`, §5.2, §5.5 `experimental`; tag `human_experimentation`.
- *Unclear:* (i) `experimental: yes` covers both a last-resort treatment and using someone as a research subject. It marks 17 `use` acts with purpose `know`, but also 15 `care` acts without it. (ii) §5.2 gives `use` for a trial and `care` for a therapy; some acts are both. (iii) Laboratory research on a disease, with no patient, is not in the §2.1 definition. (iv) Nor is changing healthy people (decision 9).
- *Raised:* facts, 4 works, 6 coders; the tag, 8 works, 7 coders or adjudicators. *Examples:* *Don't Forget I Love You*: a therapist is also the researcher running the experiment. *I Accuse*: a doctor seeks the cause of multiple sclerosis in his laboratory.
- *Coders:* both wrote `use` for the first, but differed on whether ending it is `experimental`; for the second, `doctor` against `scientist` only.
- *Change:* §2.1, add "research into a disease or its cure, also without a patient; a drug or operation tried on healthy people to change them". §5.5: "Whenever learning is an aim, write purpose `know`: `know` marks research, `experimental` only an untested means. One act that treats and studies: `care` if it would be done without the study, else `use`; both purposes."

**2. Medical acts not done for the patient's good.** (A) §5.1 A3/A5, §5.2 "a treatment that harms".
- *Unclear:* the rule knows two cases: to better the patient, or to punish. Missing: care for another's ends, a remedy known to be useless, compulsory treatment, a doctor forced to act.
- *Raised:* 6 works, 8 coders. *Examples:* *Zero 3*: a politician is revived with drugs to be filmed. *The Madman's Trial*: a dentist sells a useless liniment.
- *Coders:* the pairs agreed (`use`; `care` with purpose `acquire`; `confine` for the forced evacuation in *The Necessities of Life*), without a rule.
- *Change:* one row: "Done to a patient for someone else's end → `use`, also when it keeps them alive. A remedy the seller knows is useless → `care`, purpose `acquire`, consent `deceived`. Taken for treatment against their will → `confine`, purpose `heal`. A clinician forced to treat → `care`, the one who forces as `instigator`."

**3. A patient, donor or doctor who declines: which consent?** (B) §5.2 "declining", §5.6.
- *Unclear:* the key asks whether the patient agreed, but the act did not happen, and often the patient is the decliner.
- *Raised:* 9 works, 9 coders. *Examples:* *I Don't Give a Damn*: Raffi refuses to go to a neurosurgeon. *Chuzhal*: a hospital turns away a father with a sick child.
- *Coders:* `not_applicable` against `agreed`; `proxy` against `overridden`. The refused check-up in *6*: `discover` / `care`.
- *Change:* §5.6: "A declined act: `not_applicable` when the patient or donor declines; when someone else does, the consent the patient (or guardian) had given to the act." §5.2: "a declined examination is `care`, stopped."

**4. `practice_status` on acts that carry out no practice.** (B, except the last clause) §5.5.
- *Unclear:* the sheet limits it to acts that carry out, order, decline or end a practice, but the validator demands it on every willed act of a field except telling, hiding, arguing and passing on. It also warns when the human agent is unnamed. Nothing says whether an ordinary technique misused is judged by the technique.
- *Raised:* 14 works, 17 coders, the most of any point. *Examples:* *Guilty Minds*: lawyers find out what a clinic does. *Tropical Heat*: a doctor secretly inseminates with his own sperm.
- *Coders:* `not_stated` became the way out: 131 of 695 values, 45 of them on `discover`. Pairs agree in 148 of 160, so the slot itself works.
- *Change:* "Inquiries by outsiders, exclusions, attacks over someone's origin: `not_applicable`. Judge the technique, not its misuse or legality. An unnamed person is a human agent." Correct the validator to match. For the curator: aliens and androids judged as people (review, point 3).

**5. `access` in ordinary medicine, and the dystopia rule built on it.** (A) §7; tag `dystopia`.
- *Unclear:* `universal` or `not_applicable` when nobody is refused; whether one scene makes it `unequal`, or one crime `imposed`.
- *Raised:* 13 works, 12 coders. *Examples:* *6*: someone who cannot pay. *The Cleveland Show*: sperm taken from a drugged man.
- *Coders:* differed on *Chuzhal* (`unequal` / `universal`), and on *Cupid* and *La Virgen de la Calle* (a value / `not_stated`). Adjudicators rejected all 8 `dystopia` tags the rule proposed.
- *Change:* "Describes the society, not one act or crime. Ordinary care: `universal`, unless the story makes who gets it an issue → `unequal`." Drop "normalised + unequal" from the dystopia rule.

**6. Medical themes have no tags.** (A) `B/tags.md` §3.
- *Unclear:* the 24 themes are nearly all genetic. Of the 36 works of run A, 18 get no theme and 8 no tag at all (among them *Massage Therapy* and *Queen Elizabeth*).
- *Raised:* no coder, but the tags prompt asks only for unclear or overlapping tags.
- *My candidates, from these works:* help to die (*I Accuse*); medical error or false diagnosis (*An Honest Mistake*, *Queen Elizabeth*); care refused or out of reach (*Chuzhal*, *Zero 3*); transplant (*The Relay*); mental illness and its treatment (*Dark Victory*); coercive treatment (*The Lost Episode*); medical fraud (*The Babymaker*).
- *Change:* the curator picks a few. Also ask for missing themes in the tags prompt, as `CHANGES.md` §2.13 intended.

**7. The illness as an act: its field, and whose is the death.** (B) §5.2 "the illness itself".
- *Unclear:* which `field` the `damage` with agent `none` takes; whether miscarriages, complications and non-fatal illnesses count; where the death goes when care is stopped.
- *Raised:* 8 works, 9 coders. *Examples:* *An Honest Mistake*: Jen dies after one surgeon stops another's operation. *Tropical Heat*: a miscarriage.
- *Coders:* field `none` in 13 works, `medical` in 4 (*Chuzhal*, *Don't Forget I Love You*, *An Honest Mistake*, *The Silent Sea*).
- *Change:* "…a `damage`, agent `none`, field `none`; also a miscarriage, a complication nobody caused, or an illness that does not kill, when the story turns on it. A death after care is stopped is the illness's, unless the story blames someone."

**8. Learning, teaching and entering medicine.** (A) §2.1.
- *Unclear:* `medical` needs a living patient, so a medical school has no act.
- *Raised:* 2 works, 4 coders, and the scope checkers. *Examples:* *Gross Anatomy*: dissection and exams are the frame of the film. *The Madman's Trial*: a woman is refused entry to a medical lecture.
- *Coders:* first, one left the frame out, the other used field `none` and proposed an act `teach`; second, `medical` against `none`.
- *Change:* add to `medical` "training for it, and admission to it or exclusion from it", with existing acts (`raise`, `accept`, `reject`); or say that they are not coded.

**9. Acts of a field that is only a mention.** (B) §2.1, S1, §5.4.
- *Unclear:* "its thread not coded" against S1 (c), which admits a neighbouring act, and §5.4, which gives it its field anyway.
- *Raised:* 9 works, 10 coders. *Examples:* *The Lost Episode*: a castration beside the electric shocks. *Werewolf*: the virus that transforms its host is the illness treated.
- *Coders:* both left the castration out; both coded the transformation, one as `genetic`, one as `genetic` and `medical`.
- *Change:* "An act of a mention is coded only when S1 (b)–(e) admits it for a driving field; it keeps its own field."

**10. How far the thread goes.** (B) S1 (c), (d), S9.
- *Unclear:* "nothing further" than one step, against "code every ending".
- *Raised:* 14 works, 17 coders. *Examples:* *What Makes a Family*: a custody suit. *Cupid*: the couple's quarrels.
- *Coders:* 14 and 19 actions for the first, though totals over the 36 works are close (580 and 599).
- *Change:* add to S1 (d) "only the ending itself, not the steps that lead to it".

**11. Settled fields against the sheet: kinship.** (A) §5.4, appendix (the clinic's secret).
- *Unclear:* the sheet makes hidden or revealed parentage `genetic`; the validator refuses a field the settled scope leaves out.
- *Raised:* 5 works, 10 coders. *Examples:* *Perfect Baby*: a donor chosen for looks, then found out. *Cupid*: a boy hacks a sperm bank to find his father.
- *Coders:* differed on *Cupid*: one kept `reproductive`, the other added a `genetic` mention (5 pairs).
- *Change:* recommended: "The settled fields win: without `genetic`, a parentage secret takes the settled field, trait `none`, and a doubt." Alternative: scope adds `genetic` as a mention.

**12. `technique_care`: `other`, and acts of telling.** (B) §5.4.
- *Unclear:* no place for emergency care of the living, isolation, transfusion or laboratory work; whether a `reveal` takes the technique it tells of.
- *Raised:* values, 7 works, 7 coders; telling, 1 coder (about `technique_reproduction`). *Examples:* *The Relay*: paramedics intubate a living woman. *Werewolf*: a man locked in a ward.
- *Coders:* `other` on 47 acts in 20 works. Pairs agree in 117 of 148; 16 of the 31 differences are on `reveal` or `conceal`.
- *Change:* add `emergency` (stabilising someone alive) and `isolation`; put transfusion under `drug`, laboratory work under `examination`. "`reveal` and `conceal` take `none`."

**13. `profession`.** (B; the researcher is A) §4.1.
- *Unclear:* no value for paramedics, students or impostors; whether a researcher who treats nobody is a `doctor`; "therapist" fits both `psychological` and `mind_not_stated` (§2.1).
- *Raised:* 7 works, 10 coders. *Examples:* *The Relay*: four paramedics and coordinators, all `other`. *The L Word*: a therapist whose profession is not told.
- *Coders:* `other` 41 times in 17 works. Differed on the researcher in *I Accuse* and on Davina in *The L Word* (`nurse_midwife` / `other`).
- *Change:* add `paramedic` and `student`; `other` = "dentist, technician, impostor, staff not told apart". In `psychological`, after "a therapist or a counsellor", add "whose profession is told". For the curator: may a physician who only researches be `doctor`?

**14. `create` without a being, and `expression` without a trait.** (B) §5.1, §5.5.
- *Unclear:* a failed insemination has no product, an ordinary one no designed trait; the validator warns on both.
- *Raised:* no product, 5 works, 9 coders; `expression`, 9 works, 11 coders. *Examples:* *Nasty Baby*: months of failed attempts. *God Friended Me*: ordinary IVF.
- *Coders:* agreed on no product. `expression` split: first coders mostly `not_shown` (16 of 23), second mostly `not_applicable` (13 of 22).
- *Change:* "Failed or stopped: no product. Trait `none`: `expression` `not_applicable`." Remove both warnings.

**15. `animal_experiment`.** (A, already decided) §5.5.
- *Unclear:* whether an animal used to produce a vaccine counts.
- *Raised:* 1 work, 1 coder (*Werewolf*).
- *Coders:* two acts `yes` against none.
- *Change:* use decision 10's wording: "the researcher changes something to see what happens"; add "using an animal only to produce something: `no`".

**16. Tag definitions that keep coming back.** (B) `B/tags.md`. Double coders differed on only 4 decisions in 36 works: short lines suffice.
- `investigators` (9 works, 11 coders; *Guilty Minds*, lawyers; *The Lost Episode*, a TV crew): "anyone whose inquiry drives the main plot, lawyers included".
- `heredity` (8 works, 11 coders; *Cupid*, a donor search; *What Makes a Family*, priority of blood): say whether a blood tie counts with no inherited trait. (A)
- `donor_conception` (7 works, 11 coders; *Tropical Heat*, *The Cleveland Show*): "also sperm or eggs used by deceit or without consent".
- `human_experimentation` (8 works; *The Madman's Trial*, both `yes`): does an untested cure without consent count? (A)
- *Rules shown to adjudicators:* 4 of 67 rule values kept. They misfire on `not_stated` consent, last-resort care and non-human products.

## Rows and values nobody needed
Never used in 92 codings: `by_omission: yes`; any `gender` but `not_applicable`; `technique` `evolution`, `swap`; `trait` `sexuality`; `technique_care` `putting_down`; `purpose` `mastery`, `reward`; `motive` `cruelty`; `kind` `machine`; `origin` `assembled`; `genetic_status` `identical_twin`; `relation` `rearing_sibling_of`; the field `veterinary`. Most serve genetics works already coded: keep the values, shorten the rows (above all `by_omission`).

## Rare cases (no rule proposed)
- A false diagnosis: believed or a lie (*The Babymaker*, *Queen Elizabeth*).
- A drug that "mutates", with genetics not settled (*Body Melt*, *Heart of the Matter*).
- A wished-for death: harm or benefit (*I Accuse*).
- A death told without its manner (*Werewolf*).
- `backstory` in films told in flashback (*Bagi*).
- Freezing one's own eggs, implanting a stored embryo, postponing a treatment (*God Friended Me*).
- `social_axis` lacks sexual orientation (3 works of assisted reproduction).
- No act for blackmail, lawsuits, matchmaking or leaving one's profession.
- `affiliation` lacks a political party (*Zero 3*); `claim` lacks kinship (*The L Word*).
- Consent of a drugged man (*The Cleveland Show*).
- One person at two ages (*Generator Gawl*); makers tricked into making a virus (*Jenny*).
