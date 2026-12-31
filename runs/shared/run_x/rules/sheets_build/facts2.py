from lib import edit
new_slots_action = '`technique` (list), `technique_reproduction` (list), `technique_care` (list), `technique_mind` (list), `trait` (list)'
edit("facts_format.md", [
("| `units` | `[]`, or one", "| `fields` | one `{\"field\", \"unit\", \"relevance\": \"central\"·\"relevant\"·\"mention\", \"identification\": \"yes\"·\"no\"}` per field with an act in the story (per unit, in units; `facts.md` §2.1); `identification` is `no` except on `genetic` |\n| `defends_nature` | `yes` · `no`; `not_applicable` when `nature_study` is not among the `fields` (`facts.md` §2.1) |\n| `units` | `[]`, or one"),
("`gender`, `expertise` (list), `affiliation`,", "`gender`, `expertise` (list), `profession` (list), `affiliation`,"),
("(`kind`, `genetic_status`, `expertise`)", "(`kind`, `genetic_status`, `expertise`, `profession`)"),
("`id`, `name`, `units`, `abstract` (`knowledge` · `idea` · `practice`); ideas add `claim`,", "`id`, `name`, `units`, `field` (list: the fields it is about, or `[\"none\"]`), `abstract` (`knowledge` · `idea` · `practice`); ideas add `claim`,"),
("`order`, `unit`, `caused_by` (list), `backstory`, `agents` (list), `agency`, `act`, `stance`,\n`technique` (list), `trait` (list),", "`order`, `unit`, `caused_by` (list), `backstory`, `agents` (list), `agency`, `act`, `field` (list),\n`stance`, "+new_slots_action+",\n`practice_status`, `animal_experiment`, `plant_experiment`, `cost_to_animal`,\n`practice_kind` (list),"),
("`based_on_real_events`, `time`, `regime`, `access` (a value, or per society a list\nof `{\"society\": \"<id>\", \"value\"}`), `realism`,", "`based_on_real_events`, `time`, `regime`, `access` (a value, or per society a list\nof `{\"society\": \"<id>\", \"value\"}`), `realism`; when several fields drive the story, `regime`, `access`\nand `realism` are lists of `{\"field\", \"value\"}` (with `\"society\"` too where societies differ);"),
("`order`, `act`, `agents`, `patients`, `evidence`, `central_conflict`.", "`order`, `act`, `field`, `agents`, `patients`, `evidence`, `central_conflict`, `fields`, nor\n`practice_status`, `cost_to_animal`, `practice_kind` and `defends_nature` where they apply."),
("| `stance`, `expression` where they do not apply | `not_applicable` |", "| `stance`, `expression`, `practice_status`, `cost_to_animal`, `defends_nature` where they do not apply | `not_applicable` |\n| `practice_kind` of an act that is not of `nature_practice` | `[\"not_applicable\"]` |\n| `technique`, `technique_reproduction`, `technique_care`, `technique_mind` of a field the act does not belong to | `[\"not_applicable\"]` |\n| `profession` of anyone who neither is a clinician nor studies nature nor applies knowledge of it | `[\"not_applicable\"]` |"),
("| `by_heredity`, `by_omission`, `experimental`, `backstory`, `revealed_late` | `no` |", "| `by_heredity`, `by_omission`, `experimental`, `animal_experiment`, `plant_experiment`, `backstory`, `revealed_late` | `no` |"),
("as a scientist warned it would.\",\n  \"units\": [],", "as a scientist warned it would.\",\n  \"fields\": [{\"field\": \"genetic\", \"unit\": \"not_applicable\", \"relevance\": \"central\", \"identification\": \"no\"}],\n  \"defends_nature\": \"not_applicable\",\n  \"units\": [],"),
("\"expertise\": [\"scientist\"],\n     \"affiliation\": \"corporation\", \"narrative_role\": \"supporting\",", "\"expertise\": [\"scientist\"],\n     \"profession\": [\"not_applicable\"], \"affiliation\": \"corporation\", \"narrative_role\": \"supporting\","),
("\"expertise\": [\"engineer\"],\n     \"affiliation\"", "\"expertise\": [\"engineer\"],\n     \"profession\": [\"not_applicable\"], \"affiliation\""),
("\"expertise\": [\"not_applicable\"],\n     \"affiliation\"", "\"expertise\": [\"not_applicable\"],\n     \"profession\": [\"not_applicable\"], \"affiliation\""),
("\"expertise\": [\"authority\", \"scientist\"], \"affiliation\": \"corporation\",", "\"expertise\": [\"authority\", \"scientist\"], \"profession\": [\"not_applicable\"], \"affiliation\": \"corporation\","),
("\"units\": [\"not_applicable\"], \"abstract\": \"idea\",", "\"units\": [\"not_applicable\"], \"field\": [\"genetic\"], \"abstract\": \"idea\","),
("\"act\": \"create\", \"stance\": \"not_applicable\",\n     \"technique\": [\"cloning\", \"engineering\"], \"trait\"", "\"act\": \"create\", \"field\": [\"genetic\"], \"stance\": \"not_applicable\",\n     \"technique\": [\"cloning\", \"engineering\"], \"technique_reproduction\": [\"not_applicable\"],\n     \"technique_care\": [\"not_applicable\"], \"technique_mind\": [\"not_applicable\"],\n     \"practice_status\": \"unheard_of\", \"animal_experiment\": \"no\", \"trait\""),
("\"act\": \"free\", \"stance\"", "\"act\": \"free\", \"field\": [\"none\"], \"stance\""),
("\"act\": \"damage\", \"stance\"", "\"act\": \"damage\", \"field\": [\"none\"], \"stance\""),
("```\n\nIn a work coded in units:", "```\n\nIn actions 2 and 3 the slots at their default (`technique_reproduction`, `technique_care`,\n`technique_mind`, `practice_status`, `animal_experiment`, `plant_experiment`, `cost_to_animal`) are left out.\n\nIn a work coded in units:"),
])
edit("facts_appendix_examples.md", [
("`experimental` is `no` unless shown. [2 §7]", "`experimental` is `no` unless shown. The two worked films leave out\n`field`: `genetic` for their genetic actions (`facts.md` §5.4), `none` for the rest. [2 §7]"),
("## Near misses (one per hard boundary)\n", """## Acts of the other fields (one line each, invented cases)

| Case | Code |
|---|---|
| a surgeon removes a tumour with an operation done every day; the patient recovers | `care`, `medical`, {surgery}, `heal`, `achieved`, `practice_status: established` |
| the same operation is done well and the patient dies of the tumour | `care` `failed`; the death is the illness's `damage`, agent `none` |
| a surgeon operates drunk and the patient dies | `care`, outcome `life:harm`; not a `damage` (the aim was to heal) |
| a doctor gives a dying woman a drug tried on nobody; she wakes, then relapses | `care`, {drug}, `experimental: yes`, `practice_status: new`, `partly` |
| a couple have a child by IVF at an ordinary clinic | `create`, `reproductive`, {ivf}, technique `not_applicable`, `established`; the child `origin: assisted` |
| the clinic uses the doctor's own sperm and tells nobody | the `create` {insemination, donation}, the mother `source`, `deceived`; a `conceal`, `reproductive` and `genetic` (`trait: kinship`) |
| a scientist inseminates a woman to see what kind of child is born | `create`, `reproductive`, {insemination}, `know`, `experimental: yes`; `genetic` too when it is done to test heredity (`by_heredity: yes`) |
| children are grown in a hatchery, with no cloning | `create`, `reproductive`, {artificial_womb}; `genetic` too when they are selected or designed |
| a clone is grown in a woman or in an artificial womb | `create`, `genetic`, {cloning}; never `reproductive`, technique_reproduction `not_applicable` |
| an alien makes a woman pregnant | field `none`; a human laboratory that fertilises her with alien sperm: `create`, `reproductive` {insemination} |
| a sister offers an egg to a couple, and they call it off | `use` of the donor, `reproductive`, {donation}, `stopped`, when the plot turns on it |
| a grown child looks for the sperm donor and finds him | `discover`, `reproductive`, technique_reproduction {none}; the insemination, before the story, a `create` {insemination, donation}, `backstory: yes` |
| a scientist makes human embryos to study them | `create`, `reproductive` and `medical_research`, {ivf}, `know`, `experimental: yes` |
| a couple pick the embryo without the family's disease | `create`, `reproductive` and `genetic`: {ivf, embryo_choice} and {assisted_reproduction, selection; disease} |
| a psychiatrist signs a sane woman into an asylum at her husband's request | `discover` {assessment} `failed`; `confine` {confinement}, `psychiatric`, instigator the husband, `overridden` |
| a psychiatrist's drug lets a man leave the hospital and go back to work | `care`, `psychiatric`, {drug}, `achieved` |
| a therapist, profession not told, listens to a widower for months; he goes on as before | `care`, `mind_not_stated`, {talking_therapy}, `failed` or `unresolved` |
| a psychologist helps a boy who will not speak to say what he saw | `care`, `psychological`, {talking_therapy}, `achieved`; the telling a `reveal` by the boy |
| a psychologist frightens volunteers to see how long they obey | `use`, `psychological`, {experiment}, `know`, `experimental: yes` |
| a vet saves a farmer's cow, and puts down another | `care` {surgery}; `damage` {putting_down}, `relieve`, the owner `proxy`; both `veterinary` |
| a laboratory gives monkeys a new vaccine to see if it works | `use`, `medical_research`, {vaccine}, `know`, `experimental: yes`, `animal_experiment: yes` |
| a doctor looks in a laboratory for the cause of a disease, with no patient | `discover`, `medical_research`, {examination}, `know` |
| a doctor treats a sick man with a drug under trial, to cure him and to see if it works | `care`, `medical` and `medical_research`, {drug}, `heal` and `know`, `experimental: yes` |
| an army doctor injects healthy soldiers to make them stronger | `use`, `medical_research`, {drug}, `enhance` and `know`, `experimental: yes` |
| a doctor starts the heart of a patient who has just died on the table | `care`, `medical`, {reanimation}, `heal` |
| a scientist puts a being together from corpses and brings it to life | `create`, `medical_research`, technique `not_applicable`; `genetic` only if the story puts it in genetic terms; not `medical`, and the scientist no `profession: doctor` because of it |
| a scientist raises a dead man to prove that it can be done | `care`, field `none` (`genetic` when the story puts it in genetic terms) |
| a woman agrees to carry a couple's child | `use`, field `none`, technique_reproduction {surrogacy}, consent coded; the IVF before it, if it drives the story, is a `create`, `reproductive`, {ivf} |
| a zoologist follows gorillas for years, counting and drawing them | `discover`, `nature_study`, `know`, the gorillas `source`, `animal_experiment: no`, `cost_to_animal: none` |
| she imitates their sounds to see whether they let her near | `use`, `nature_study`, `know`, `experimental: yes`, `animal_experiment: yes`, `none` |
| a collector shoots rare birds for a museum | `damage`, `nature_study`, `know` or `acquire`, `animal_experiment: no`, `injury_or_death` |
| a botanist waters seedlings with sea water to see which live | `use`, `nature_study`, `plant_experiment: yes`, `cost_to_animal: not_applicable` |
| a shark kills a bather; the expert opens a caught shark and says that it is not the one | `damage`, agent the shark, `instinctive`, field `none`; `discover`, `nature_study`, `not_applicable` (found dead); `reveal`, `nature_study` |
| growers have a plague in the vineyards sprayed by a hired crew | `damage`, `nature_practice`, `pest_control`, purpose `protect` or `preserve`, `injury_or_death` |
| a girl teaches orphaned geese their migration with an aircraft | `care`, `nature_practice`, `one_animal`, `disturbance` or `none` as the story shows |
| a doctor helps a dying man to die, as he has asked | `damage`, `medical`, purpose `relieve`, consent `agreed` |
| a police doctor opens a corpse; a profiler describes the killer | `discover`, field `none` |

## Near misses (one per hard boundary)
"""),
])
