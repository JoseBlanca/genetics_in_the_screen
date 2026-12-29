# Warnings sheet (draft 3, 2026-12-21; draft 2 after the 12-work test, draft 3 after the 98-work trial; rules confirmed by the curator)

You record **the dangers the work attaches to the fields that drive its story** (genetics, assisted
reproduction, medicine, medical research, psychiatry, psychology, the care of animals, the study of nature, applied knowledge of nature: the fact coding's `fields`): the
harms its story traces to what people do with a field, learn from it or believe about it or about
heredity, and the harm people do to others because of their genes, their making or their treatment. Each danger is a case of one general warning of the list in §4. You
write `<imdb_id>.warnings.json` as `warnings_format.md` says.

## 1. What counts

| # | Rule |
|---|---|
| W1 | **Any serious harm the story traces to a field that drives it**, whether or not the work makes a point of it. Only a field that is `central` or `relevant` drives the story: one that is a `mention` takes no entry. A harm that would be there without the field's element (a robbery, an unrelated murder) does not count. |
| W2 | **Genetics is wide:** making, changing, cloning, breeding or selecting living things; laboratory-made, altered or weaponised microbes; tests and other knowledge of genes; beliefs about what is inherited; laws and programmes built on them. Biotechnology the work never puts in genetic terms (a serum, a graft, a germ weapon whose making is not described) counts too: `framing` records that it is not named as genetics. |
| W2b | **The other fields** are as wide as the facts sheet makes them: treatments, operations, tests, drugs, confinement for the mind, therapy, conception by technical means, the care of animals, research on any of them, the study of nature (an animal provoked, brought home or kept; a wild place disturbed, or opened to exploitation by its discovery; an attack by a wild animal only when the story traces it to the study; not the harm that comes because somebody ignores what a scientist warns of [curator 2026-12-27]), applied knowledge of nature (a remedy that harms more than the pest, a species released where it does harm, a land spoilt by how it is worked; not the harm of the pest or the drought itself [curator 2026-12-29]), and the institutions that do them [shared §2]. |
| W3 | **An illness is not in itself a harm done by the field that treats it**, nor is a death that proper care could not prevent, or the harm of an insurer, a law, a war or a prejudice, unless the work makes the practice part of it; but care kept from a patient counts, whoever keeps it (E2). A treatment, an error, neglect or arrogance that harms a patient counts; a side effect or an accident of proper care with nobody at fault does not, unless the work blames the practice or asks whether the treatment is worth its cost (E5) [shared §5]. Likewise **an inherited illness, condition or tendency is not in itself a harm done by genetics**, and is not entered; if anything it is something for geneticists to treat. What people do to others because of it, or because they believe in it, counts, and so does the fear a genetic label or test puts in people. A new kind of being that arises by mutation, or the fear of it, counts even if nobody made it. |
| W4 | **Not when the field is only a prize:** leave out harms where it is something valuable that people steal, sell or fight over, and any other trade secret or fortune would do as well, and disputes over the price of a drug or access to it. |
| W5 | **Not fear of contagion:** people shunned or abandoned because they may carry an infection are not a reaction to genes or to treatment (a germ's making and escape may still count). |
| W6 | **A harmful plan counts** even when the character who proposes it calls it a benefit (`how: voiced` if it never happens). |
| W6b | **Not a harm the work presents as a rescue:** genetics or medicine the heroes use against the threat (a bacterium released against invaders, a virus made to wipe out the Daleks), shown as the solution and not as a danger, is not entered (curator, 2026-12-22). |
| W7 | **One entry per warning of the list**, per unit in a series coded in units. Several chains in the same work that are cases of the same warning are one entry; give the main one in `sentence` and all their acts. Chains that are cases of different warnings are separate entries, even when one leads to the other. **Each different kind of harm is its own entry, even when the sufferers are the same:** a project that makes children into soldiers, leaves them flawed and treats them as property gives B3, A6 and B4. **One harm, one entry:** a single harm that fits two warnings only by its means goes under the warning of the harm (blood taken to make soldiers is B3, not also B6). A film usually gives none to four entries; a long series coded as one storyline may give more [R 2026-12-22]. **None is a valid answer**: do not stretch a story to find one, or add an idea known from the genre that the files do not show. |
| W8 | **Evidence.** Each entry has one or two short facts or quotations from the files, with their source label; a fact found only in the fact coding is cited `[facts, action N]`. |
| W9 | **Blind.** Read only the files your prompt names. |
| W10 | **Doubts.** Where two warnings or two values are close, choose and write one line in `doubts`. |

## 2. Fields of an entry

| Field | Values |
|---|---|
| `warning` | a code of §4, or `other` |
| `other_warning` | for `other`: the general warning in one sentence that would fit many stories ("Genetics will...", "Doctors will...", "People will..."); else `not_applicable` |
| `field` (several) | the driving field or fields the danger is attached to, with the facts sheet's ids: `genetic` · `reproductive` · `medical` · `medical_research` · `psychiatric` · `psychological` · `mind_not_stated` · `veterinary` · `nature_study` · `nature_practice` [shared §5] |
| `sentence` | the story's chain in one plain sentence: what the field does or finds -> what goes wrong -> who suffers, understandable to someone who has not seen the work |
| `sufferers` | who suffers, the largest that fits: `humanity` (all or most people) · `population` (a city, a people, an ethnic or social group, the poor) · `made_beings` (the beings made or altered, clones included, and new kinds of being that arose by mutation; a person whose genes or biology were changed is here even when the change was an experiment on them) · `subjects` (people tested, treated, experimented on or used without being changed; women made to bear children) · `animals` (animals not made or altered: those studied, tested, kept or treated) · `family` (parents, children, partners) · `individuals` (other particular people). Who suffers the harm the warning names: for A5 the people changed; for A1, A7, A9 and B3 those attacked [R 2026-12-22] |
| `weight` | `central`: the main story, or a whole arc, depends on it. `passing`: a side story, a scene or a remark. In a series coded in units, judge against the unit, not the whole series |
| `how` | `shown`: the harm happens in the story, a harm told as the story's past included. `voiced`: a character only says it, fears it or plans it, and it does not happen; an attempt stopped before it harms its targets is `voiced`, or `both` if someone is hurt. `both` [R 2026-12-22] |
| `stance` | does the work endorse the warning, as the general warning of §4 states it? `endorsed`: the work treats the danger as real (it happens and the work does not excuse it, or a warning is borne out); a real danger that is stopped in time, or hostility that ends in acceptance after doing harm, is still `endorsed`. `rejected`: only when the work shows the danger unfounded, mistaken or overstated (the feared children turn out harmless; the made being proves good). `open`: the work leaves it unsettled. Judge the warning, not a belief a character holds: when a false belief in a "killer gene" does harm, the warning "people will be labelled as born bad, to their harm" is `endorsed`, though the gene is not real |
| `framing` | for a danger attached to `genetic` (else `not_applicable`). `genetic`: the work puts this danger in genetic terms (genes, DNA, heredity, mutation, cloning, breeding, engineered organisms or germs). `not_genetic`: it does not (a serum, graft, drug or germ weapon with no genetic words). Judge the danger as the work tells it (its scenes and dialogue), not as its makers describe it off screen; a germ the work calls engineered, developed or lab-made is `genetic`; one stray word naming something else is not enough [R 2026-12-22] |
| `acts` | the `order` of the fact coding's actions that make the chain (the making, the release, the harm); `[]` if none fits |
| `agents` | the participant ids who drive the danger (makers, sponsors, rulers, persecutors); `[]` for a danger only voiced about no one |
| `evidence` | one or two lines (W8) |

## 3. Telling warnings apart

- **A1, A5, A7.** A1 is for animals, hybrids and other creatures; A5 for people, made or altered,
  who become monsters, violent or no longer human; A7 only when the story makes the being turn on
  its makers (whoever made, owns, keeps or controls it [R 2026-12-22]) or escape their control. A made being that kills its makers is A7, with A1 or A5 as a
  second entry only if it also kills others.
- **A2, A3.** A germ that escapes by accident or carelessness is A2, and so is one released on purpose
  for another aim (a cure, profit) or of unstated origin; one released to harm people or their food, by an
  army or a lone person, is A3 [R 2026-12-22]. A weapon that then gets out is both.
- **A3 or A4.** A germ or weapon aimed at the carriers of a gene, or at people of a lineage, is A4
  only, not also A3: the more specific warning.
- **A8, B1, B2.** A8 when the warning is a new kind displacing ordinary people; B2 when it is
  getting rid of the unfit; B1 when the powerful breed or remake people to rule a society.
- **B1, B9.** B9 is forced childbearing: a woman made to bear a child for someone else's plan,
  whoever's plan it is; B1 is about the power over a society. A woman who agrees to carry a child for others is not B9.
- **B4, B5.** B4 when a being is treated as property, whatever it was made for, also when it is claimed later or by
  somebody who did not make it; B5 when existing people are taken and tested [curator 2026-12-28].
- **B3, B4.** Independent; enter both when the evidence supports both. B3: the being is made or changed as a weapon or
  soldier. B4: it is treated as property, as a disposable resource, or as something whose existence is entirely at
  somebody else's disposal (owned, sold, claimed, kept as stock, ordered destroyed when no longer wanted). Being commanded as
  a soldier is not enough for B4, nor is the purpose it was made for; do not leave B4 out because B3 is entered [curator 2026-12-28].
- **B4, B6: two warnings for one being need two distinct violations**, not one harm seen twice. B4: somebody claims to
  possess, transfer, exploit or dispose of it. B6: something that belongs to it (its body, organs, genes, capacities) is taken
  or used without its authorisation. A body taken over is B6; B4 too only when a claim of possession or disposal is
  shown. Its will overridden or restricted is neither [curator 2026-12-28].
- **C1** covers labels of badness, criminality or madness, and the fear a genetic warning puts in a
  family; not the inherited condition itself (W3).
- **B or D: decide by the motive, not by who acts.** D is hostility to people or beings because of
  their genes or their making, by anyone, rulers and armies included (a government that bombs the
  feared children: D1). B is a plan that uses genetics: a law, test, breeding or programme.
- **C1 or D2.** When a genetic label or test drives a family against a child, C1; when the child's
  made or different nature does, D2.
- **D1 or D2: decide by who rejects.** D2 is rejection by the family or relatives only. Rejection by
  neighbours, strangers, a crowd or a state, from shunning to killing, is D1.
- **D2 or B10.** A relative who rejects the child for what it is: D2. One who loves the child and
  wants it "fixed", its difference removed by genetics: B10.
- **B10.** A "cure" pressed or forced on a difference that is not an illness (powers, a mutant or
  made nature; in the other fields, a way of being or loving), to make people normal. A cure of a real illness is not B10.
- **C4: a serious harm.** It counts when the act of the field, or a test, leaves a family tie broken or
  confused in a way the story follows: someone disowned or leaving home, kept from knowing their
  kin, or not knowing what they are to each other. A quarrel that blows over in the scene does not.
  This is your judgement in each case; when unsure, choose and write a doubt (W10).
- **C2 or C5.** A copy made to replace a lost person is C2; C5 is for abolishing death, or bringing
  back the dead as such (a cloned tyrant).
- **Frequent pairs** (curator, 2026-12-22, from batch 2):
  - a creature made as a weapon and set on people is B3, plus A1 only if it escapes the weapon's purpose;
  - a germ that turns people into monsters is A5, plus A2 or A3 for its spread;
  - A5 when the person is no longer themselves, A9 when they stay themselves and harm others with
    their powers; never both for the same person;
  - experiments without consent are B5, taking genes or bodies B6; both when both happen;
  - a cover-up is B8 only when someone suffers from the hiding.
- **A6, E1.** Harm from an untested treatment or a trial is A6; from accepted care, by error, haste or
  neglect, E1.
- **B5, E3, E4.** Tested or experimented on without consent: B5, also when they were lied to. Treated or
  confined, not to learn from them: E3 when it is forced on them, E4 when they are deceived about what is
  done or why (a doctor who secretly uses his own sperm: E4, B9 only when the aim is that she bear the child).
  Consent never stated: none of the three. A trial without consent that also injures: B5 and A6.
- **E2** needs someone who suffers for want of care that was refused, withheld, sold to others or out of
  reach; a dispute over prices with no patient harmed is still W4.
- **Sufferers in medicine:** a patient, or a person kept from care, is `subjects`; `made_beings` only when
  the change makes them a different being.
- **F1, A1.** F1 for a living thing that nobody made: it was there, and the study wakes, provokes, keeps or brings it home;
  A1 when genetics made or changed it.
- **F2, B5, B4.** F2 for animals, whatever the field that tests or studies them; B5 for people, and for beings the work treats
  as people; B4 for made beings treated as property. F2 needs a harm the work dwells on, regrets or argues over: insects
  collected or rats tested with nobody minding are none.
- **F3, F1, A1.** F3 for the danger of acting on nature (`nature_practice`): what is released, raised, grown or disturbed by the work; F1 when it is the
  study that wakes it or brings it home; A1 when genetics made or changed it.
- **F4** for the danger that comes from how land, water or crops are worked or treated, and from what is used against pests: whoever or whatever
  lives there suffers, wild animals included.
- **Other dangers of applied knowledge of nature** go under `other`. When it fits, use this sentence word for word, else your own: "Those who control the
  land or the water will work them for their own gain and leave others without what they need".
- **A8 also covers** the powerful remaking their own kind with human genes into a master species.

## 4. The warnings

Those that name genetics are for the `genetic` field; those that do not hold for every field, with the
same code. E is for the fields other than genetics, F1 for the study of nature, F2 for every field, F3 and F4 for applied knowledge of nature. A danger of another field that no general warning
states goes under `other`, in your own sentence: do not stretch a genetic warning to it [shared §5].

**A. What is made or done will harm us**

| Code | Warning |
|---|---|
| A1 | Genetics will create dangerous creatures that escape control and kill |
| A2 | Genetics will create deadly germs that escape and spread |
| A3 | Germs will be made into weapons and used against people |
| A4 | Weapons or diseases will pick their victims by their genes |
| A5 | Changing people's genes will turn them into monsters or something no longer human |
| A6 | Made or altered beings, and patients of untested treatments, will be flawed, sicken or die early |
| A7 | The beings genetics makes will turn on their makers |
| A8 | Genetics, or mutation, will bring forth a superior kind that rules or replaces ordinary humanity |
| A9 | Genetics will give people powers too dangerous for others |
| A10 | Genetics will put altered food on people's plates with unknown or hidden harm |

**B. The powerful will use it against people**

| Code | Warning |
|---|---|
| B1 | Genetics will be used to breed or remake people to serve the powerful and control society |
| B2 | Genetics will let some decide who is fit to be born, to have children or to live |
| B3 | Genetics will make people or beings into weapons and soldiers |
| B4 | Genetics will make people as property, tools, spare parts or raw material |
| B5 | People will be experimented on without their consent |
| B6 | People's genes, cells or bodies will be taken from them and used or copied |
| B7 | Genetic tests and data will be used to identify, sort, track or detain people |
| B8 | Those responsible will hide what was done or its dangers, and silence those who know |
| B9 | Women will be made to bear children for someone else's plan |
| B10 | People will be made normal by removing what makes them who they are |

**C. It will change how we see people**

| Code | Warning |
|---|---|
| C1 | Genetics will label people as born bad, and the label or the fear will harm them |
| C2 | Copies of people will have no self of their own, or take a person's place |
| C3 | Genetics will turn children into products and take love out of making them (choosing a partner by breeding included) |
| C4 | How people are conceived, or what a test finds, will confuse or break family ties |
| C5 | People will defy death: abolish it, or bring back the dead |

**D. People's reaction**

| Code | Warning |
|---|---|
| D1 | People will hate, hunt, lock up or kill those whose genes are made, altered or different |
| D2 | People will reject a child, a relative or a family for how they were made or what they carry |
| D3 | People will turn on scientists and science (laws that punish the scientists included) |

**E. Care will fail or be turned against those it is for** (curator, 2026-12-26)

| Code | Warning |
|---|---|
| E1 | Those who treat will harm their patients by error, carelessness or neglect |
| E2 | Care will be denied to those who need it, or sacrificed to what others want |
| E3 | Treatment or confinement will be forced on people, to control or change them |
| E4 | Those who treat will deceive their patients or abuse their trust |
| E5 | Treatment will cost the patient too much, or will not know when to stop |

**F. Nature and animals** (curator, 2026-12-27; F3 and F4, 2026-12-29)

| Code | Warning |
|---|---|
| F1 | Those who study nature will disturb, wake or bring home a dangerous living thing, and it will harm or kill |
| F2 | Research will make animals suffer or die |
| F3 | What people release, grow or disturb in nature will get out of hand, and it will harm or kill |
| F4 | The way the land is worked, or the remedy against pests, will poison or exhaust the land and harm those who live from it |

`other`: a danger that fits none of these, with `other_warning` (§2).
