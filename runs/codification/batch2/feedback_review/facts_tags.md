# Batch 2 feedback review: facts, tags, tag adjudication, revision

Read: 33 facts coders (27 single, 6 second coders `d*-c2`) and 25 taggers in the main run; 4 facts coders and 4 taggers in the fresh check; 9 tag adjudicators; 1 reviser. "Agents" counts the feedback files that raise a point.

## 1. Summary

| Problem | Stage | Agents | Example works | Status |
|---|---|---|---|---|
| F1 Is a germ "made" (so genetic) when only called developed or a weapon? | facts | 8 | *Pandemic* tt0826593 (coders disagree), *Agent Red* tt0218080 | new |
| F2 Cure or vaccine against a made germ, or from a made being's blood | facts | 8 | *The Quickening* tt0708634, *Cordon* tt3560430 | new |
| F3 How far the thread follows a being with bred or inborn powers | facts | 11 | *Dune: Part Two* tt15239678, *The Moon Child* tt1798194 | new |
| F4 Target of ~15 actions for a multi-season storyline | facts | 10 | *The Rain* tt6656238 (58 actions) | new |
| F5 Experiment that changes people's genes: `use` or `modify` | facts | 2 | *Ten Zan* tt0254814, *CRISPR SISTR* tt11580602 | new |
| F6 Release (`free`) of a made germ or creature: genetic? | facts | 5 | *Cagaster* tt9288892 (coders differ) | new |
| F7 `expression` when nobody designed or predicted | facts | 6 | *Speed Grapher* tt0805960 | new |
| F8 A plan stopped once begun | facts | 4 | *Yor* tt0084935 | new |
| F9 An accident that changes a genome or lets something out | facts | 4 | *District 9* tt1136608 | new |
| F10 Origin of an engineered being's natural child | facts | 4 | *First Born* tt0096584 | new |
| F11 Technique of telling a genetic fact with no test | facts | 10 | *First Born*, *The Rain* | new (wording) |
| F12 Smaller gaps | facts | 2–5 each | §2 | new |
| No trait value for a lab-made origin | facts | 3 | *Cordon*, *The Blob* tt0094761 | decided (`origin`) |
| T1 Tag rules misfire (rule kept 25 times, tagger 153) | tags_adj | 9 | §2 | known (trial item 16) |
| T2 `genetic_engineering` for a made germ with no method | tags, adj | 9 | *Body Armor* tt0119961, *Cordon* | new |
| T3 `mutants` vs `genetic_engineering` | tags, adj | 10 | *Piranha* tt0078087, *Cordon* | new |
| T4 `escape`: captives, people, rescues | tags | 14 | *The Fugitives* tt0457239 | new |
| T5 `human_experimentation`: what is research | tags, adj | 12 | *Tekken* tt0272880, *First Born* | new |
| T6 `human_enhancement` for people made lesser | tags, adj | 5 | *The Crystal Cube* tt0393183 | new |
| T7 `military`, `investigators` reach | tags | 10 | *District 9*, *Pandemic* | new (minor) |
| R1 Minimum set through a changed role | revise | 1 | *Alien: Romulus* tt18412256 | new |

Field names: `act` is the kind of action (`create` makes a being, `modify` changes a genome, `use` exploits, `free` releases); `technique` marks an action as genetic (`not_applicable` = not genetic); `origin` is how a being came to be (`natural`, `engineered`, `altered` …); `expression` is whether a made or inherited trait shows as designed.

## 2. New problems, by effect

**F1 Made germ not called genetic.** `facts.md` §5.4 ("biological agent") says a biologic counts "only when the story makes it genetic" and also "harming with a made pathogen stays genetic", without saying what "made" needs. In *Pandemic* ("a biological weapon. And a perfect one") coder b09 coded the releases and the infection as genetic; d02 coded the same 14 actions not genetic. **Recommend** adding to that row: "A pathogen is made when the story says people made, developed or engineered it; harming with it is then genetic and its making a `create` (technique `not_stated` if no method). A germ only called a weapon is not made." The curator picks the line; it must be stated.

**F2 Cures against made germs.** A cure for a made virus was coded not genetic (b01), a vaccine against an engineered one genetic (b04); both *Cordon* coders made a vaccine from a natural variant genetic. The rule covers only a vaccine against a natural virus and a survivor's serum. **Recommend** (same row): "A cure, vaccine or antibody is judged by itself, not by its target: genetic only when the story presents its making or action through genes. A made being's blood is like a survivor's unless the story says its made genes are why it cures."

**F3 Reach of the thread.** S1 (b) ends "you judge"; coders stopped at different points (Paul's war, a cloned Moriarty's crimes, escapes after a DNA arrest; both *Moon Child* coders doubted). **Recommend** in S1 (b): "An act of a made or gifted being is on the thread when it uses that nature or power, or is done to it because of it; its other acts are off, except the end of its story (S9)."

**F4 Action target.** S8: 15 per serial or unit. Now that a whole multi-season series can be one storyline, protected actions alone exceed it (*A Discovery of Witches* tt2177461 40, *Speed Grapher* 39). **Recommend** in S8: "a storyline over more than one season: about 15 per season."

**F5 `use` or `modify`.** Key A2 gives `modify` for a genome change; the hard case gives `use` for "an experiment on people". b05 followed one, b13 the other. `altered` origins rest on a `modify`, so **recommend** in the hard case: "an experiment that changes the subjects' genes is `modify` (purpose `know`, `experimental: yes`)."

**F6 Releases.** §5.4's list of genetic acts omits `free`. Releases of made germs were coded genetic (b07, b24); of made monsters, not genetic (b21) or genetic (d06, *Cagaster*, against b25). **Recommend** adding: "a `free` of a made pathogen is genetic (`biologic`); of a made creature, not (*Jurassic Park*)."

**F7 `expression`.** Defined by what the agent designed; with no agent or a nonvolitional inheritance six coders used four values. **Recommend**: "agent `none` or an accident: `not_applicable`; a nonvolitional `transmit`: as the parent's trait (Rhoda: `as_predicted`)."

**F8 Stopped plans.** "Plans never carried out: not coded" against `success: stopped`; it decides whether *Yor*'s central act exists. **Recommend**: "begun in part (subjects taken, an attempt made): code it `stopped`, the intended being as `product`", and let the validator accept that product.

**F9 Accidents.** The rule puts an accident on the intentional act, so Wikus's DNA change in *District 9* sits on "inspecting a container". **Recommend**: "an accident that changes a genome or lets something out is its own `modify` or `free`, outcomes `unforeseen`."

**F10 Children of engineered beings.** §4.1 covers only children inheriting an alteration; all four coders gave `altered`. **Recommend**: "inherits an engineered or altered parent's made traits, and shows them → `altered`."

**F11 Telling.** The `none` wording fits, but coders also used `not_stated` or the method of the fact told. **Recommend** the example "telling or hiding a genetic fact: `none`" in the technique row.

**F12 Smaller points** (`facts.md`):
- Time travel (5 agents, all used causal order): G6, "order by causes, as the characters live them".
- A distant forebear (3, three relations): add `genetic_ancestor_of`.
- A patient who declines for themselves (3): consent `not_applicable`.
- Serial parts (3): say whether Part 1 codes the next part's resolution as actions.
- A brainwashed person (4): controller is agent, the controlled an `affected` patient.
- Killing a project's last products (3): `damage`; `halt` only if lab, samples or records end.
- A status only a regime presumes hereditary (*Charité* tt5337806, both coders): `disease_variant` "or treated as hereditary", as `lineage` already says.
- One-offs: purpose "to frame" and `story_end` coma (tt15662488, both coders), `kind` fungus, a hybrid `genetic_status`.

**T2.** Adjudicators said no each time; taggers split. **Recommend** in `genetic_engineering`'s Not column: "a pathogen made with no genetic method told → `engineered_pathogens` only".

**T3.** `mutants`' Not column sends *Piranha*'s radiation-and-breeding strain to `genetic_engineering`. **Recommend**: "deliberate mutagenesis and breeding → `mutants` + `engineered_creatures`; a mutating virus alone → no."

**T4.** **Recommend** for `escape`: "a creature or person held by makers or researchers gets out against their will, alone or freed by others → yes; released by the holders → no."

**T5.** **Recommend** for `human_experimentation`: "subjects tested, changed or watched to learn something (a weapon tried on unwitting people counts); captives held with no study → no."

**T6.** **Recommend** for `human_enhancement`: "engineered or augmented beyond the normal, or shaped to a purpose (servile workers)", since `engineered_creatures` sends engineered people here.

**T7.** Private armies, alien fleets, intelligence staff, amateur sleuths: one example each, or no change.

**T1 (known).** Same misfires as the trial: `eugenics` with no group marked worse, `hereditary_disease` and `predictive_testing` on infections, `gene_therapy` on vaccines, `human_enhancement` on animals, `evolution` blind to talk, no centrality test. Excluding infections from the first two would remove the commonest cases.

**R1.** `B/judgements.md` §6: say that a `narrative_role` reached through `changes` puts a participant in the minimum set (the check already counts it).

### Settled by the rules already
Gene therapy given: `modify` (A2). Altered before the story: `altered` (§4.1). Water of Life memories (*Dune*): not genetic (`by_heredity`, "ancestral memories"). Surgery or transfusion countering an inherited trait: `by_heredity: yes`, technique `none`. A project lapsing at its owner's death: `halt`, agent `not_stated`. A natural plague that transforms: `modify` {`contagion`}. Captives: `access` `imposed`. A made creature used as a weapon though not made for it: not `bioweapon`. Breeding that also marks a group worse: both eugenics tags. Anthology film: the whole work.

### Second coders
Disagree: *Pandemic* (F1), *Cagaster* (F6; also who ends Tania's reign), *The Middleman* tt1234462 (who halts). Agree: *First Born*, *Charité*, *The Quickening*, *Tekken*, tt12837488's time-travel order, *Cordon* apart from the now-decided trait.

## 3. Operational
- The validator warns on a product's `harm` outcome though §5.7 allows it "shown suffered" (9 coders left it); and on a stopped `create` with no product (F8). Drop or reword both.
- An `order` gap (tt1220634 has no 13) passes without a message.
- Several coders wrote their own quote checkers; one in `code/` would save time.
- Time: facts 1–7 min a work, *Cordon* 25–30 (20 episode dossiers); tags 0.5–6 min; mostly estimates.
