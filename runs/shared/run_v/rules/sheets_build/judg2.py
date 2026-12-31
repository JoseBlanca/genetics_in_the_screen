from lib import edit
U='"unit": "not_applicable", "direction"'
pairs=[
("| directions toward genetics, with reason | analyst |", "| directions toward each field that drives the story, with reason | analyst |"),
("| scientists' inputs: `expertise`,", "| scientists' inputs: `expertise`, `fields`,"),
("| `intervention_outcome`, with reason | analyst |", "| `intervention_outcome`, per field, with reason | analyst |"),
("| `portrayal` (`science_valence` = `overall_portrayal`), with reason | analyst |", "| `portrayal`, per field (that of `genetic` = `science_valence` = `overall_portrayal`), with reason | analyst |"),
('  "intervention_outcome": {"value": "positive"|"negative"|"mixed"|"neutral"|"not_applicable", "reason": "one line"},\n', '  "intervention_outcome": [ {"field": <field>, "value": "positive"|"negative"|"mixed"|"neutral"|"not_applicable", "reason": "one line"} ],   // one per driving field\n'),
('"portrayal": [ {"unit": "not_applicable"|<label>, "value":', '"portrayal": [ {"unit": "not_applicable"|<label>, "field": <field>, "value":'),
('  "proposals": [ {"slot": …, "term": …, "definition": …, "why": …} ]\n}\n```\n', '  "proposals": [ {"slot": …, "term": …, "definition": …, "why": …} ]\n}\n```\n\n`<field>`: a field the fact coding\'s `fields` says drives the story (in units, the unit): `genetic` ·\n`reproductive` · `medical` · `medical_research` · `psychiatric` · `psychological` · `mind_not_stated` · `veterinary` · `nature_study` · `nature_practice`; `none`\nonly where no field drives it (then `not_applicable`).\n'),
('`<direction>`: `{"element": "action"|"participant", "ref", "unit", "direction": 1|0|-1, "reason": "one line"}`.\nOne per judged action, judged abstract participant, and judged practitioner (sheet §9 defines it);\n', '`<direction>`: `{"element": "action"|"participant", "ref", "unit", "field": <field>, "direction": 1|0|-1, "reason": "one line"}`.\nOne per judged action, judged abstract participant, and judged practitioner (sheet §9 defines it), for\neach field that drives the story (`0` toward a field it says nothing about);\n'),
('`{"participant", "unit", "weighs_people_first":', '`{"participant", "unit", "fields": [the driving fields they are a practitioner of, or "none"; two records, one with `medical` and one with `medical_research`, for a person who does both, each with "presented": "endorsed"|"condemned"|"contested"|"unmarked"], "weighs_people_first":'),
("has a\ndirection;", "has a\ndirection toward each driving field;"),
('  "count_check": "positive"|"negative"|"mixed"|"neutral",   // the count (D1–D4), a check\n', '  "by_field": [ {"field", "count_check", "portrayal", "intervention_outcome", "working"} ],   // one per driving field\n  "count_check": "positive"|"negative"|"mixed"|"neutral",   // of `genetic`: the count (D1–D4), a check\n'),
("// = the analyst's portrayal\n", "// = the analyst's portrayal of `genetic`; not_applicable when it does not drive the story\n"),
('"practitioners": [ {"participant", "central"', '"practitioners": [ {"participant", "field": <field>, "central"'),
("### Derivation rules\n", "### Derivation rules\n\nD1–D5, D9–D17 and D20–D21 are run once for each field that drives the story, on that field's directions\nand actions (facts `field`); where a rule says \"genetic\", it is the field's. The values without a field at\nthe top of the file are those of `genetic`, so that they mean what they always did [shared §1, §5].\n"),
("(genetic as computed by [2 §2.4])", "(genetic as computed by [2 §2.4]; in the other fields, by `field`)"),
("| D8 | `scientist_ethics` | for each scientist or clinician who does genetic work", "| D8 | `scientist_ethics` | (for a person with two records, treating and research, each counts the entries whose acts are of its field) for each scientist or clinician who does the work of a driving field"),
("or with technique `biologic` → `deployer`;", "or with technique `biologic` → `deployer`; in the other fields, agent of a `care`, `modify`, `use`, `confine`, `damage`, `prevent` or `discover` of the field → `deployer`, of a `create` → `creator`;"),
("`not_applicable` | [3 §15.4] |\n| D15 |", "`not_applicable`; for a person with two records, treating and research, its `presented` | [3 §15.4] |\n| D15 |"),
("MA `not_applicable` (no genetic work)", "MA `not_applicable` (no work of the field)"),
('"reason": "the cloning advances genetic intervention"','"reason": "the cloning advances genetic intervention"') if False else ('"intervention_outcome": {"value": "negative", "reason": "the cloned dinosaurs kill and the park fails"},', '"intervention_outcome": [{"field": "genetic", "value": "negative", "reason": "the cloned dinosaurs kill and the park fails"}],'),
('"portrayal": [{"unit": "not_applicable", "value": "negative",', '"portrayal": [{"unit": "not_applicable", "field": "genetic", "value": "negative",'),
('{"participant": "WU", "unit": "not_applicable", "weighs', '{"participant": "WU", "unit": "not_applicable", "fields": ["genetic"], "weighs'),
('{"participant": "MA", "unit": "not_applicable", "weighs', '{"participant": "MA", "unit": "not_applicable", "fields": ["none"], "weighs'),
]
for el,ref in [("action",n) for n in (1,2,3,4,6,7)]+[("participant",'"WU"')]:
    pairs.append((f'{{"element": "{el}", "ref": {ref}, {U}', f'{{"element": "{el}", "ref": {ref}, "unit": "not_applicable", "field": "genetic", "direction"'))
edit("B/judgements_format.md", pairs)

edit("B/judgements_appendix_directions.md", [
("core sheet.\n\n## A.", "core sheet. Directions are given toward each field that drives the story; section C1 reads those of\ngenetics, C2 those of the other fields, and A, B and D hold for all.\n\n## A."),
("| genetic acts | by the §9 question |", "| acts of the field | by the §9 question |"),
("also by a method that is not genetic (the Baron", "also by a method that is not of the field (toward `medical_research`: the Baron"),
("| a genetic element that is only a plot device:", "| an element of the field that is only a plot device:"),
("| a genetic MacGuffin that has a maker or is acted on as a product of science | like any genetic element;", "| a MacGuffin of the field that has a maker or is acted on as a product of science | like any element of the field;"),
("judged by how the work presents their genetic work,", "judged by how the work presents their work in the field,"),
("| a well-meaning scientist whose work brings disaster |", "| a well-meaning practitioner whose work brings disaster (not one whose proper care fails against the illness, or harms with nobody at fault [shared §5]) |"),
("(a sympathetic geneticist whose work others misuse) | gets a direction when the work endorses or condemns their genetic work |", "(a sympathetic geneticist or doctor whose work others misuse) | gets a direction when the work endorses or condemns their work in the field |"),
("## C. Worked readings [3 §14.4]\n", "## C1. Worked readings: toward `genetic` [3 §14.4]\n"),
("## D. Readings that set the judgement, for the portrayal [3 §14.4]\n", """## C2. Worked readings: toward the other fields [shared §5]

| Situation | Direction / judgement | Example |
|---|---|---|
| treating, operating, diagnosing, nursing, therapy, conceiving a child by technical means | `1`, whether it helps or harms; the judgement says how the work sees it | *Contagion*'s vaccine, `endorsed`; the lobotomy in *One Flew Over the Cuckoo's Nest*, `condemned` |
| a new treatment tried on patients who gain by it and lose it again | `1`; the judgement by how the work presents the attempt | the drug in *Awakenings* |
| confining or drugging someone to be rid of them, by or through the field's people | `1`, `condemned` when the work condemns it | a wife signed into an asylum by her husband |
| a treatment for the mind that lets someone leave the hospital and live as they wish | `1`, `endorsed` | a psychiatrist's drug gives a man his work back |
| talk that helps someone live with others again | `1`, `endorsed` | the therapist of *Good Will Hunting* |
| proper care that fails against the illness | `1`; not `condemned` for the death | |
| the illness, the injury, the childlessness; the patient as such | `0` | |
| a patient refuses a treatment | `-1` when the work faults the treatment or those who press it; else `0` | a dying man who goes home to his family: `0` |
| a doctor helps someone to die | `1`; when the work gives no clear view, `endorsed` if the person asked for it, `condemned` if it was against their wishes | |
| treating or confining someone against their wishes but for their own good | `1`; not `condemned` for that alone: weigh whom it serves and how the work presents it | |
| looking for the cause of a disease, a trial, an experiment, on patients, volunteers, oneself or animals | toward `medical_research`, `1`; toward `medical`, `1` only when it also treats the patient, else `0` | |
| ordinary care in a story that also has research | toward `medical` `1`, toward `medical_research` `0` | |
| the practice's own people refuse, stop or put off care, as a decision of their work | `1` | |
| an outsider (a relative, a politician, a captor) keeps care from a patient | `-1` | |
| a patient or relative postpones a treatment; a doctor leaves a post without rejecting the practice | `0` | |
| surrogacy, medical or not | no direction toward `reproductive` because of it: `0`; the IVF that comes with it `1` | |
| exposing a harmful practice, closing an institution, escaping from it, for that aim | `-1` | patients fleeing an asylum |
| exposing or stopping a quack or a criminal practitioner, so that good practice goes on | the practice in good hands is endorsed: as in C1, the acts of whoever corrupts it `-1`; stopping them `1` | |
| an insurer, a law or a war that keeps care from a patient | the refusal is the act declined (facts §5.2): `-1`, and condemning it counts for the field | |
| fertility treatment and the struggle over embryos | toward `reproductive`, `1` for the treatment, by the purpose for the struggle; toward `genetic`, `0` unless genes are chosen or changed | |
| a donor and the child who look for each other | `0`, unless the work makes the practice of donation the issue | |
| a vet treating an animal, or putting it down to end its pain | `1` | |
| the doctor's, therapist's or vet's private life | `0` | |
| watching, following, collecting, classifying, testing or digging up living nature or its remains | toward `nature_study`, `1`, whatever it costs the animal; the judgement says how the work sees it | |
| those who study a species, a place or an animal defend it, or it is defended because of what they found | `1` | |
| animals given or shown only to please somebody | `0` | |
| someone who studies nature does wrong in it (hunts for fame what the others would study) | `1`, and the judgement condemns it: a bad practitioner is still one | |
| an attack by the animal studied or explained, and killing or driving it off to be safe | `0`; the act of the study that brought, provoked or freed the animal is judged by itself (`1`) | |
| somebody destroys, hunts or sells what is studied, for another end | `0`; `-1` when the aim is to stop the study or its people | |
| freeing an animal from those who study it, ending an expedition, refusing to go on with it | `-1` when that is the aim | |
| controlling a pest, growing by a method, releasing, managing, protecting or restoring living nature with knowledge of it | toward `nature_practice`, `1`, whatever comes of it; the judgement says how the work sees it | |
| someone does that work for a bad end (grows flowers on the bodies of those they kill) | `1`, and the judgement condemns it | |
| the harm done by the plague, or by what was grown or released | `0`; the act that released or made it grow is judged by itself (`1`) | |
| somebody stops, sabotages or forbids the work on nature | `-1` when that is the aim | |
| a dispute over who may use the land or the water | `0` toward `nature_practice`: the field is only its topic | |
| arguing for one way of working nature against another (with or without chemicals) | `1` toward `nature_practice` | |
| an act the facts give only to `nature_study`, or only to `nature_practice` | `0` toward the other | |

## D. Readings that set the judgement, for the portrayal of any field [3 §14.4]
"""),
("| **what the genetics leads to**: genetic work sets off the harm,", "| **what the practice leads to**: the field's work sets off the harm,"),
("| **the main topic**: legitimate genetics and a temptation or misuse of it in one story | the portrayal follows the one the story is about: a routine genetic act in the background", "| **the main topic**: a legitimate practice and a temptation or misuse of it in one story | the portrayal follows the one the story is about: a routine act in the background"),
("| **good genetics against bad**: a central heroic practitioner whose genetics does real good,", "| **good practice against bad**: a central heroic practitioner whose work does real good,"),
("| **good people tempted**: genetics as a dark temptation a good character must renounce | genetic acts `condemned`,", "| **good people tempted**: the practice as a dark temptation a good character must renounce | its acts `condemned`,"),
])
