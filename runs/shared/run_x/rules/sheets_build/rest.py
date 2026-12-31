import json

from lib import O, S, edit

# The curator, 2026-12-26 (runs/medical/decisions.md, 13)
THEMES_OF_MEDICINE = {
    "help_to_die": ("someone asks for help to die, or is helped to; a mercy killing; the right to end or refuse treatment at the end of life, as an issue", "a murder → `no`; a patient who dies of the illness → `no`"),
    "medical_error": ("a wrong diagnosis, a mistake or neglect by those who treat harms a patient or moves the plot", "a side effect or a death that proper care could not prevent → `no`; harm done knowingly → `medical_fraud` or `forced_treatment`"),
    "care_refused": ("someone with power over the care (a doctor, an official, a relative, a captor) refuses, withholds or blocks it for a person who needs it", "the patient declines it → `no`; money, insurance, waiting lists or shortage → `health_system`"),
    "health_system": ("someone is not treated, or is treated late or badly, because of how health care is organised or paid for: no money or insurance, waiting lists, no hospital or medicine within reach, rules of who is entitled", "one person's decision against this patient → `care_refused` (both when that person applies the system's rule)"),
    "transplant": ("an organ or tissue transplant, or the search for a donor", "a transfusion → `no`"),
    "mental_illness": ("a mental illness, or its treatment, drives the plot or is its subject", "a villain merely called mad → `no`"),
    "forced_treatment": ("treatment or confinement for a condition imposed on someone against their will, for their good or to control them", "an experiment on unwilling people → `human_experimentation`; a captivity with no treatment → `no`"),
    "medical_fraud": ("those who treat, or pass for it, deceive for gain or advantage: false cures, invented illnesses, false credentials, secret use of a patient's body", "an honest mistake → `medical_error`"),
}
MEDICAL_THEMES = "".join(f"| `{name}` | | {yes} | {no} | [curator 2026-12-26] |\n"
                         for name, (yes, no) in THEMES_OF_MEDICINE.items())
edit("practitioners/practitioners.md", [
("You describe **how the work presents each person who does genetic work**:", "You describe **how the work presents each person who does the work of a field that drives the story**\n(genetics, assisted reproduction, medicine, medical research, psychiatry, psychology, the care of animals,\nthe study of nature, applied knowledge of nature: the field or fields are given with each person) [shared §5]:"),
("every individual who carries out, orders, pays for or argues for a\ngenetic intervention, whatever their profession.", "every individual who carries out, orders, pays for or argues for an\nintervention of genetics or assisted reproduction, whatever their profession; in the other fields lay people\nare not on the list (curator, 2026-12-26), but in the study of nature whoever studies is, amateurs included\n(curator, 2026-12-25), and in applied knowledge of nature whoever does the work with that knowledge, farmers and amateurs included (curator, 2026-12-29)."),
("a geneticist is not `rigorous` because scientists are.", "a geneticist is not `rigorous` because scientists are, nor a nurse `warm`, nor a psychiatrist `cold`."),
("except that for a person with `capacity` `other` (who does no genetic\nwork)", "except that for a person with `capacity` `other` (who does no work\nof the field)"),
("In what capacity does the person do or order the genetic work? `scientist`: does research or makes beings; `clinician`: treats or tests patients;", "In what capacity does the person do or order the work of the field? `scientist`: does research or makes beings; `clinician`: treats, nurses, assesses or tests patients, minds and animals included;"),
("the one that matters most for their genetic work in it:", "the one that matters most for their work of the field in it:"),
("What decides is what the person does with genetics in the storyline, not their profession: a scientist or doctor who neither does nor orders genetic work there is `other`,", "What decides is what the person does with the field in the storyline, not their profession: a scientist or doctor who neither does nor orders the work of the field there is `other`,"),
("explaining it or witnessing it. A person", "explaining it or witnessing it; in the other fields, treating a patient is the work itself, and one who treats and also orders is `clinician`; who does research (`medical_research`) or studies nature (`nature_study`, an amateur too) is `scientist`, also when they are a doctor; who applies knowledge of nature (`nature_practice`) is `scientist` when they do it as a scientist and `other` when they do it as a farmer, an exterminator, a ranger, a seller of what it needs or an amateur, `authority` when they only command it (no line in `doubts` needed); one who both treats and does research has the value of the activity the story gives more weight, with a line in `doubts` on the other (their two activities are judged apart in the judgements; the traits here are of the person as a whole); giving a gene therapy to a patient is `clinician`. A person"),
("The goal is the genetic work or what it serves (a cure for a child,", "The goal is the work of the field or what it serves (a cure for a child,"),
("(to create or redesign life, to defeat death, to master nature)", "(to create or redesign life, to defeat death, to master nature or another's mind; or, in the study of nature or its applied knowledge, to keep or tame an animal the story shows as beyond control)"),
("The power must be sought through the genetic work;", "The power must be sought through the work of the field;"),
("How does the person regard their own genetic work (the genetic work they do, order or take part in, forced or not; for a parent, the genetic act; hiding", "How does the person regard their own work of the field (the work they do, order or take part in, forced or not; for a parent, the act they chose; hiding"),
("Does the person do the genetic work alone", "Does the person do the work of the field alone"),
("(a lone researcher, a private lab) or as part of a group of scientists (a lab team, a programme)?", "(a lone researcher, a private lab, a country doctor) or as part of a group of colleagues (a lab team, a programme, a ward)?"),
("Does the person do the genetic work for an organisation (a company, an army, a state, a university, a cult)", "Does the person do the work of the field for an organisation (a company, a hospital, a museum, an army, a state, a university, a cult)"),
("as the consequence of their genetic work or their wrongs", "as the consequence of their work of the field or their wrongs"),
("Only harm that comes from the person's genetic work counts here", "Only harm that comes from the person's work of the field counts here"),
("other harm they do is not coded.", "other harm they do is not coded, nor a death that proper care could not prevent [shared §5]; a breach of consent and a medical error are harm, even if put right."),
("danger to oneself, moral protest and overconfidence do not [R 2026-12-22]. `measured`: they work within limits they recognise, or heed the warnings.", "danger to oneself, moral protest and overconfidence do not [R 2026-12-22]. `measured`: they work within limits they recognise, or heed the warnings. In ordinary care, stating a risk, referring a patient on or following a protocol is `not_shown`; a warning that the act may kill the patient or subject counts."),
("a scientist killed halfway through has `downfall`.", "a scientist killed halfway through has `downfall`. A patient's recovery or death is the doctor's fate only when the story follows what it means for the doctor; a doctor last seen at work, with no closing scene, is `not_shown`."),
("while obeying orders with no threat is `aligned` (curator, 2026-12-22).", "while obeying orders with no threat is `aligned` (curator, 2026-12-22). Being employed is not by itself `aligned` (P3); a practice of one's own is `independent`."),
("1. Read the work's enrichment file, its section \"How each person doing genetic or scientific work\n   is presented\" first,", "1. Read the work's enrichment file, its section on how each person doing the work\n   is presented first,"),
])
edit("warnings/warnings.md", [
("You record **the dangers the work attaches to genetics**: the harms its story traces to what people\ndo with genetics, learn from it or believe about heredity, and the harm people do to others because\nof their genes or their making.", "You record **the dangers the work attaches to the fields that drive its story** (genetics, assisted\nreproduction, medicine, medical research, psychiatry, psychology, the care of animals, the study of nature, applied knowledge of nature: the fact coding's `fields`): the\nharms its story traces to what people do with a field, learn from it or believe about it or about\nheredity, and the harm people do to others because of their genes, their making or their treatment."),
("| W1 | **Any serious harm the story traces to genetics**, whether or not the work makes a point of it. A harm that would be there without the genetic element", "| W1 | **Any serious harm the story traces to a field that drives it**, whether or not the work makes a point of it. Only a field that is `central` or `relevant` drives the story: one that is a `mention` takes no entry. A harm that would be there without the field's element"),
("| W3 | **An inherited illness,", "| W2b | **The other fields** are as wide as the facts sheet makes them: treatments, operations, tests, drugs, confinement for the mind, therapy, conception by technical means, the care of animals, research on any of them, the study of nature (an animal provoked, brought home or kept; a wild place disturbed, or opened to exploitation by its discovery; an attack by a wild animal only when the story traces it to the study; not the harm that comes because somebody ignores what a scientist warns of [curator 2026-12-27]), applied knowledge of nature (a remedy that harms more than the pest, a species released where it does harm, a land spoilt by how it is worked; not the harm of the pest or the drought itself [curator 2026-12-29]), and the institutions that do them [shared §2]. |\n| W3 | **An illness is not in itself a harm done by the field that treats it**, nor is a death that proper care could not prevent, or the harm of an insurer, a law, a war or a prejudice, unless the work makes the practice part of it; but care kept from a patient counts, whoever keeps it (E2). A treatment, an error, neglect or arrogance that harms a patient counts; a side effect or an accident of proper care with nobody at fault does not, unless the work blames the practice or asks whether the treatment is worth its cost (E5) [shared §5]. Likewise **an inherited illness,"),
("**Not when genetics is only a prize:** leave out harms where genetics is something valuable", "**Not when the field is only a prize:** leave out harms where it is something valuable"),
("are not a reaction to genes (the germ's making and escape may still count).", "are not a reaction to genes or to treatment (a germ's making and escape may still count)."),
("- **B4, B5.** B4 when the beings were made in order to be used; B5 when existing people are taken\n  and tested.", """- **B4, B5.** B4 when a being is treated as property, whatever it was made for, also when it is claimed later or by
  somebody who did not make it; B5 when existing people are taken and tested [curator 2026-12-28].
- **B3, B4.** Independent; enter both when the evidence supports both. B3: the being is made or changed as a weapon or
  soldier. B4: it is treated as property, as a disposable resource, or as something whose existence is entirely at
  somebody else's disposal (owned, sold, claimed, kept as stock, ordered destroyed when no longer wanted). Being commanded as
  a soldier is not enough for B4, nor is the purpose it was made for; do not leave B4 out because B3 is entered [curator 2026-12-28].
- **B4, B6: two warnings for one being need two distinct violations**, not one harm seen twice. B4: somebody claims to
  possess, transfer, exploit or dispose of it. B6: something that belongs to it (its body, organs, genes, capacities) is taken
  or used without its authorisation. A body taken over is B6; B4 too only when a claim of possession or disposal is
  shown. Its will overridden or restricted is neither [curator 2026-12-28]."""),
("**Not a harm the work presents as a rescue:** genetics the heroes use against the threat", "**Not a harm the work presents as a rescue:** genetics or medicine the heroes use against the threat"),
("(\"Genetics will...\" or \"People will...\"); else `not_applicable` |", "(\"Genetics will...\", \"Doctors will...\", \"People will...\"); else `not_applicable` |\n| `field` (several) | the driving field or fields the danger is attached to, with the facts sheet's ids: `genetic` · `reproductive` · `medical` · `medical_research` · `psychiatric` · `psychological` · `mind_not_stated` · `veterinary` · `nature_study` · `nature_practice` [shared §5] |"),
("`family` (parents, children, partners)", "`animals` (animals not made or altered: those studied, tested, kept or treated) · `family` (parents, children, partners)"),
("what genetics does or finds -> what goes wrong", "what the field does or finds -> what goes wrong"),
("| `framing` | `genetic`:", "| `framing` | for a danger attached to `genetic` (else `not_applicable`). `genetic`:"),
("whoever's plan it is; B1 is about the power over a society.", "whoever's plan it is; B1 is about the power over a society. A woman who agrees to carry a child for others is not B9."),
("made nature), to make people normal. A cure of a real illness is not B10.", "made nature; in the other fields, a way of being or loving), to make people normal. A cure of a real illness is not B10."),
("It counts when the genetic act or test leaves", "It counts when the act of the field, or a test, leaves"),
("## 4. The warnings\n", "## 4. The warnings\n\nThose that name genetics are for the `genetic` field; those that do not hold for every field, with the\nsame code. E is for the fields other than genetics, F1 for the study of nature, F2 for every field, F3 and F4 for applied knowledge of nature. A danger of another field that no general warning\nstates goes under `other`, in your own sentence: do not stretch a genetic warning to it [shared §5].\n"),
("- **A8 also covers**", """- **A6, E1.** Harm from an untested treatment or a trial is A6; from accepted care, by error, haste or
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
- **A8 also covers**"""),
("| D3 | People will turn on scientists and science (laws that punish the scientists included) |", """| D3 | People will turn on scientists and science (laws that punish the scientists included) |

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
| F4 | The way the land is worked, or the remedy against pests, will poison or exhaust the land and harm those who live from it |"""),
("**A. What genetics makes will harm us**", "**A. What is made or done will harm us**"),
("**B. The powerful will use genetics against people**", "**B. The powerful will use it against people**"),
("**C. Genetics will change how we see people**", "**C. It will change how we see people**"),
("| B5 | Genetics will experiment on people without their consent |", "| B5 | People will be experimented on without their consent |"),
("| B8 | Those responsible will hide what genetics did or its dangers, and silence those who know |", "| B8 | Those responsible will hide what was done or its dangers, and silence those who know |"),
("| B9 | Women will be made to bear children for someone else's genetic plan |", "| B9 | Women will be made to bear children for someone else's plan |"),
("| B10 | Genetics will be used to make people normal by removing what makes them who they are |", "| B10 | People will be made normal by removing what makes them who they are |"),
("| C4 | Genetics will confuse or break family ties |", "| C4 | How people are conceived, or what a test finds, will confuse or break family ties |"),
("| C5 | Genetics will defy death: abolish it, or bring back the dead |", "| C5 | People will defy death: abolish it, or bring back the dead |"),
])
edit("warnings/warnings_format.md", [
('      "other_warning": "not_applicable",\n', '      "other_warning": "not_applicable",\n      "field": ["genetic"],              // the driving field or fields it is attached to\n'),
('      "framing": "genetic",\n', '      "framing": "genetic",              // not_applicable unless `field` has "genetic"\n'),
])
edit("B/tags.md", [
("The definitions and examples below are guidance,", "The same list is used for every work, whichever fields drive its story (genetics, assisted reproduction,\nmedicine, psychiatry, psychology, the care of animals, the study of nature, applied knowledge of nature): a tag is about what the story contains, and\nmany works will have few tags [shared §1].\n\nThe definitions and examples below are guidance,"),
("## 3. Genetics themes (24)", "## 3. Themes (32)"),
("\n## 4. Content (22)", MEDICAL_THEMES + "\n## 4. Content (22)"),
("| `twins` / `cloning` |", "| `medical_error` / `medical_fraud` | a surgeon misreads a test and operates for nothing → `medical_error` | he knew it was needless and wanted the fee → `medical_fraud`: he deceives |\n| `care_refused` / `health_system` | a doctor or an official turns a dying child away → `care_refused` | the child is not treated because the parents cannot pay or the list is too long → `health_system` |\n| `twins` / `cloning` |"),
("captives held with no study → `no` (curator, 2026-12-22) | a scientist", "captives held with no study → `no` (curator, 2026-12-22); in any field: a drug, an operation or a psychological test tried on people who did not agree to it counts, when it is done to learn or to test it; an untested cure tried only to save the patient does not | a scientist"),
("| `real_science` | | a biography, documentary or dramatisation of real research or real scientists", "| `real_science` | | a biography, documentary or dramatisation of real research or real scientists, doctors included when it is about their science"),
])
tag_list = json.loads((O / "B/tag_list.json").read_text())
for name in THEMES_OF_MEDICINE:
    tag_list["group_of"][name] = "theme"
    tag_list["obtained"][name] = "coded"
    tag_list["hand_coded_in_trial"].append(name)
(S / "B/tag_list.json").write_text(json.dumps(tag_list, ensure_ascii=False, indent=1) + "\n")
print("B/tag_list.json", len(tag_list["hand_coded_in_trial"]), "tags coded by hand")
