# Feedback, agent A2 (stage 2)

## 1. Per work

- **Where Are My Children? (tt0007558).** The stage 1 abortion ruling takes the whole main plot off the thread: Edith's abortions, Lillian's death, Richard's discovery and the childless ending. What is left is didactic eugenics (an `argue` by `the_work`) and Homer's case for birth control. Whether birth control counts as eugenic at all rests on a critic's reading, and the dossier never states heredity as Homer's reason. I coded it as `mention` / `minor`.
- **The Wild, Wild Planet (tt0059914).** The dossier is thin: Nurmi's fate is not given, and the grafting of bodies "for a genetic master race" is not explained. Deciding whether the abductions are genetic `use`s was guesswork.
- **Sapphire & Steel 5.3 (tt0694233).** Part 3 of a serial, and no dossier exists for the later parts. The ends (McDee's death and the fire) are backstory of the 1980 frame, with no agent named. The agent "time itself" does not fit the agency key.
- **Lorenzo's Oil (tt0104756).** Every judged action has direction 0 because the therapy is not genetic, so the derived value is neutral. The film's strong view of medical science (a cautious establishment against lay perseverance) has no slot.
- **GATTACA (tt0119177).** No act fits the swimming contests, which test the idea the film is built to test. I used `discover` with purpose `prove`. The work needs 18 actions.
- **28 Days Later (tt0289043).** The dossier says the virus may or may not be engineered, so C1 ("code the making") has no making to code. Condemning the activists who free a laboratory animal counts in favour of the science. The derived value is `mixed`; my own reading is negative.
- **Ice Spiders (tt0840304).** Two makers (Sommers's breed, Marks's acceleration): I had to decide whether Marks's work was a `create` or a `modify`. `practice_at_end` after a government cover-up is unclear.
- **Rise of the Planet of the Apes (tt1318514).** It needs 24 actions. Caesar's captivity is not strictly on the thread, because S1(b) needs his genetic status named as the reason. I had to choose between `modify`, `create` and `use` for the drug tests. Inheritance through exposure in the womb is coded as a `transmit`.
- **Containment (tt4421578).** A 13-episode series coded from a 16-line dossier. I had to choose between `create` and `modify` for "mutated a virus", and between `damage` and `conceal` for the scapegoating.
- **Avatar: The Way of Water (tt1630029).** Most of the antagonist's harms (the Tulkun slaughter, the burning villages) are off the genetic thread, so they fall outside the minimum set. Kiri's making is sourced only to the fan wiki.

## 2. Unclear or contradictory rules

- **S1(b)/(c) and products who are protagonists** (§3). A made being's life (Caesar's captivity, Quaritch's hunt) is coded only if the dossier names its genetic status as the reason. Strict S1(c) cuts the middle out of the film. I need a rule like: "acts on or by a genetic product that is central to the thread are on the thread".
- **The abortion ruling (C14) together with S1** empties *Where Are My Children?*. If that is intended, say so; otherwise allow S1(c) for acts the work sets against a genetic argument.
- **`by_heredity` on genetic tests** (§2.4). "To test ... what it inherits" makes every DNA test `yes`. I used `yes` only for acts that are genetic solely because of heredity.
- **Direction of acts against a product's release** (§4). "Resisting the practice" makes condemned animal-rights activists, or a villain attacking escaped apes, count *for* genetics. This is direction × judgement applied to acts whose resistance is incidental.
- **C1 when the making is not stated** (28 Days Later). Should the lab use stand in for the making? I did that, and it decided the result.
- **The `create`/`modify` boundary for pathogens** ("mutated a virus", "a virus made in a lab").
- **`expression` for a nonvolitional `transmit`**: there is no agent's prediction to compare with. I followed the Rhoda example (`as_predicted`).
- **Agency of supernatural forces and unnamed agents.** For `not_stated` agents, the key presupposes a named agent.
- **`fate_just` for a death presented as necessary but not deserved** (McDee). Neither `yes` nor `no` fits.

## 3. Vocabularies

- **Missing:** an act or purpose for a contest or competition (GATTACA's swims); a purpose for liberating animals or protest (I used `protect`); `trait` "virulence" or pathogen origin (I used `disease`); a purpose for a moral rebuke.
- **Hard to tell apart:** `substitute` vs `conceal` vs `use` for passing with a donor's samples; `care` vs `use`/`know` for an untested treatment given to one's own child.
- **`decided_by`** does not fit `natural_order` ideas.
- **Never used:** `gender`, `swap`, `recombination`, `selected` other than in GATTACA, `prevented`.
- **`practice_at_end`** needs a value for works with no practice. I wrote `{"of": "none", "value": "not_addressed"}`.

## 4. What the coding misses or records uselessly

- **Misses:** a work's view of medical or scientific institutions when the science is not genetic (Lorenzo's Oil). The main moral plot when it falls off the thread (Where Are My Children?, Avatar). The tone of a schlock B-movie.
- **Useless or costly here:** per-patient consent on `argue`/`reveal`; repeated `not_applicable` sentinels on abstract participants; the portrayal traits, which are almost never fillable because dossier labels are rarely source-tagged.

## 5. central_conflict

Easy to write on first reading. The coding never made me want to change one. In Where Are My Children? the sentence names the abortions, which the coding then cannot see. That is a finding about the thread, not about the sentence.

## 6. Changes I would make, ranked

1. Put acts on and by a central genetic product on the thread (S1).
2. Restrict direction −1 for "resisting" to acts that target the genetic practice itself, not a product's release or a fight; or let the analyst set direction 0 with a reason, explicitly.
3. Settle `by_heredity` for genetic tests.
4. Add a contest act or purpose, and a "liberate" purpose.
5. Rule on C1 when the dossier leaves the making open.
6. Allow `practice_at_end: []` when there is no practice.

## 7. Time and effort

Most of the effort went into segmentation (what is on the thread) and the action slots of large films (GATTACA, Rise). Next came the directions in §4, where each worked reading had to be weighed against the general question. Thin dossiers (Wild Wild Planet, Containment, Sapphire & Steel) were quick to code but uncertain. I used a helper script that fills rule defaults; every slot it left at a default was reviewed afterwards and is listed in each work's `doubts`.
