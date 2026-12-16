# Feedback, agent B3 (stage 1)

Works: tt1078588 My Sister's Keeper, tt1318514 Rise of the Planet of the Apes, tt1334260 Never
Let Me Go, tt2331143 Like Father, Like Son, tt3316960 Still Alice, tt3967856 Okja, tt8589698 TMNT:
Mutant Mayhem.

## 1. Per work

- **My Sister's Keeper.** The genetic act (PGD selection) is uncontroversial in the story; the
  conflict is about using a child's body. Because the use is `by_heredity: yes`, Anna's refusal of a
  kidney donation becomes a "declined use" with Anna as both agent and source, and gets direction −1.
  The derived portrayal comes out negative for a film that never condemns IVF. Tissue matching has
  no `trait`; an attorney has no `expertise`.
- **Rise of the Planet of the Apes.** 28 actions against a target of 15. The S8 never-drop list
  alone (six deaths, the maker against product acts, the product's acts) goes past 15. It was hard
  to decide whether Caesar's prenatal exposure is `transmit` or `modify`: the dossier says
  "inherited", but the variant was induced in the womb. Directions are unclear for the killing of test
  animals by their owner (is that "a damage to a product to end the threat"?) and for genetic acts
  done *by* a product (Caesar enhancing the apes). The result was `mixed`, and the score depended on
  those two choices.
- **Never Let Me Go.** No antagonist: the opposing force is a whole society. So the minimum set
  holds only the three protagonists and two actions. The donors' consent fits none of the values:
  they know, are not asked and do not refuse (`overridden`? `coerced`?). The deferral request
  cannot be refused because deferrals do not exist, so the maker-against-product `reject` rule did
  not apply. The Gallery is a test "by heredity" that aims to *defeat* the classification, and the
  direction rule gives it both +1 and −1.
- **Like Father, Like Son.** The core act, the baby switch, is `substitute`, which is not in the
  §2.4 definition of a genetic action. The switched boys have no `genetic_status`. Ryōta's belief
  can be coded as a `mind` idea ("affinities will emerge") or as an `identity` idea ("blood makes the
  son"). The choice decides whether `heredity_stance` is `anti_determinist` or `unmarked`.
- **Still Alice.** It was easy to code. The structural minimum set catches Alice's nonvolitional
  transmission to Anna, because a protagonist's act harms another. Dementia has no value in
  `mental_state` (`unstable` means deranged). `practice_at_end` has no form for "nothing to report".
- **Okja.** The dossier contradicts itself. The genetic-elements section says the rescued piglet
  comes from Okja's forced breeding, but the synopsis gives it to another pair. The activists'
  affiliation has no value. Consent fails when the guardian's refusal was misreported, because there
  is no `proxy_deceived` for a refusal turned into an agreement. The rule cannot separate the work's
  target (industrial meat) from genetic engineering.
- **TMNT: Mutant Mayhem.** Coding the four brothers as one group prevents sibling relations and
  Splinter's love for one gang member. Superfly turns into "a collection of normal animals", which
  traits cannot describe. The portrayal comes out negative, although the film's view is that
  villains misuse mutation and its products are heroes.

## 2. Unclear or contradictory rules

1. **§4 directions.** (a) A "damage to a product to end the threat" is −1. Killings of products for
   other reasons (euthanasia of test animals, slaughter for food) are not covered. (b) It is unclear
   whether genetic acts done *by* a product (Caesar, Superfly) count with direction 0 ("acts of a
   pathogen or product") or as ordinary acts. (c) `argue` with stance against an *identity* idea is
   listed as −1, while identity ideas are "reported apart". (d) A test by heredity that aims to
   defeat a classification (the Gallery) gets two directions.
2. **§2.3 Declining.** It names the decliner as agent of the act declined, but does not say whose
   purpose to code: the declined act's, or the decliner's (Lydia: `identify` or `evade`?). When the
   patient declines a use of her own body, she becomes agent and source at once.
3. **§2.4 genetic action.** `substitute` (switched babies, passing) is not in the list, although
   §2.3 names switched babies as its example.
4. **§3.1 minimum set.** It catches nonvolitional inheritance (Still Alice action 2) and agentless
   deaths. The scale has no value for "accepted" (Kate's death), so those become `unmarked`.
5. **§3.4 and format.** `judgements` holds one value per element, and `judgement_changes` holds the
   later values. The starting value has no place. I put the final value in `judgements` and the
   start in a `note`.
6. **`backstory`.** When the dossier does not say where the film opens (My Sister's Keeper), the
   value is a guess.
7. **`identity_stance`.** With no identity idea coded, it can only be inferred from the judgements
   on the made beings (Rise, Okja). The doc allows this but gives no rule for it. Kinship ideas
   (Like Father) fit neither stance well.
8. **Evidence.** The dossiers' "Fate" and "Aims" lines sometimes add plot facts missing from the
   synopsis or contradicting it (Charles refusing ALZ-113; the Like Father ending). The rules do not
   say which wins.

## 3. Vocabularies

- **Missing (proposed in the files):** `trait` `tissue_match` (savior siblings) and `yield`
  (farmed products); `expertise` `legal`; `affiliation` `activist`; `genetic_status` `switched`;
  `decided_by` `bonds` (love and friendship refute an origin claim: Never Let Me Go, My Sister's
  Keeper); `consent` `resigned`; patient role `vector` (an infected carrier: Hunsiker); `purpose`
  for envy or malice (the nurse; `punish` was coded).
- **Never used in my works:** `prevent`, `transmit` with intentional agency, `relieve` outside
  suicide, `mastery`, `labour`, `regime` `exceptional` used only once.
- **Hard to tell apart:** `raise` and `confine` (Hailsham, Splinter hiding his sons); `accept` and
  `free` (Will letting Caesar go); `care` and `free` for rescues; `use` and `modify` when a test
  alters the genome (the key resolves it, but `use` with purpose `know` is the documented example);
  `overridden` and `coerced` for systemic impositions.

## 4. What the coding misses, and what seems useless

- **Misses:** what the work is *about*. Three of my seven works (bodily autonomy, industrial meat,
  teenage acceptance) get a negative `science_valence` because the genetic product sits at the centre
  of a conflict whose target is something else. A slot for the work's target (`genetics`,
  `institution`, `industry`, `family`, ...), or a direction 0 for acts whose purpose is not genetic,
  would help.
- **Misses:** systemic antagonists (a society, an industry) have no place in the minimum set unless
  coded as an antagonist participant.
- **Misses:** the story's reframing of a product's existence (Anna: "not born merely to save her
  sister, but because she had a sister") only fits an identity idea, by stretching it.
- **Seems useless here:** `realism` and `audience` were guesses without data. `practice_at_end` for
  non-practices (one family's donations) was forced.

## 5. central_conflict

It was easy to write it first, in about a minute per work. The coding did not make me want to
change any. For Never Let Me Go I wrote that they "never try to escape", and the coding later
recorded the deferral plea. Still, that plea is a request within the system, not an escape, so the
sentence holds.

## 6. Changes I would make, ranked

1. Revise §4 so that acts whose purpose is not genetic (food, bodily donation, a villain's
   weapon) do not carry the work's whole portrayal, or add a context slot for the work's target.
2. Settle the direction of product killings for reasons other than a threat, of genetic acts by
   products, and of tests that aim to defeat a classification.
3. Clarify declining: whose purpose is coded, and how a patient who declines a use of her own body is
   coded.
4. Add `substitute` to the genetic actions when its trait is not `none`, and add `switched` to
   `genetic_status`.
5. Exclude nonvolitional and agentless acts from the minimum set. Allow a starting value in
   `judgements` when `judgement_changes` exists.
6. Add the missing terms in §3.
7. Give a sentinel form for an empty `practice_at_end` and a way to code relations inside a group
   participant.

## 7. Time and effort

The longest work was Rise of the Planet of the Apes (28 actions, 21 participants), then Okja and
TMNT. In every work the participant boilerplate (about 20 slots each) and the ordering of
`caused_by` took more time than deciding values. In the judgements, computing directions took most
of the time, because each act needed an interpretation the rule did not give.
