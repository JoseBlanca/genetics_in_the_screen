# Feedback, agent A1 (study stage 1)

Works: tt0007558 *Where Are My Children?*, tt0160056 *The Black Stork*, tt0077269 *The Boys from
Brazil*, tt0091064 *The Fly*, tt0096320 *Twins*, tt0104756 *Lorenzo's Oil*, tt0708767 TNG "Rightful
Heir", tt2234222 *Orphan Black*.

## 1. Per work: what was hard

- **Where Are My Children?** Abortion is `prevent` by §2.3, so every abortion becomes a genetic
  action, although the film's genetics is only its didactic eugenics. Who the agent is (Edith, who
  orders and pays, or Malfit, who performs) is undecided. The fetuses need a `mind` value and a
  `life` outcome, and the non-identity rule does not cover them. The eugenic "examples of good and
  bad breeding" have no stated speaker, so I used agent `the_work`.
- **The Black Stork.** The central act, refusing life-saving care, falls between three rules: "a
  killing is always damage", "leaving someone in peril is the help declined (`care`, `stopped`)"
  and §2.4's example "the doctor who withholds treatment" as `by_omission`. I coded `damage` with
  `by_omission: yes`. The mother's vision has no agent and no agency value. The dossier mixes the
  real Bollinger case with the film's plot, and the two had to be separated.
- **The Boys from Brazil.** Mengele's idea combines heredity *and* upbringing, so it does not fit
  the "one idea in its asserting form" rule. Bennett's call to kill the clones is both an argument
  for a heredity idea (+1) and a call to destroy a product (−1). Burning the list could be `conceal`
  or `halt`; the decision key says conceal. The target of 15 actions was hard to meet.
- **The Fly.** The fly fusion has no technique (`engineering` implies design). Whether the
  conception came before or after the fusion is left open, so the transmit shares an order number
  with the modify, and judgement references become ambiguous. The motive of the fatal act
  (jealousy) is missing from the list. Several of Seth's coercions of others (teleporting Ronnie or
  Tawny) are not genetic in themselves.
- **Twins.** The mother's role is unclear: she may be the egg source or only the carrier. "Identical
  twins" have different genomes by the film's logic. The antagonist (Webster) and the whole
  fuel-injector plot fall outside S1. As a result the minimum set holds no antagonist, and the
  happy ending's reward to Vincent rests on non-genetic acts.
- **Lorenzo's Oil.** By §2.7, parents who give their own child a treatment are its agents and so
  cannot be its proxy: consent becomes `no_one`, the same as for a stranger. All therapy is
  direction 0, so the portrayal comes out `neutral` for a film entirely about medical research on a
  genetic disease.
- **Rightful Heir.** Memory programming has no act or technique of its own; I used `raise` with
  `upbringing`. The idea ("whoever has Kahless's genome is Kahless") is an identity idea, and §4
  counts any "argue against" as −1. The result is that arguing a clone is not the man he copies
  counts as resisting genetics, and the portrayal comes out negative.
- **Orphan Black.** This is a five-season serial with dozens of genetic acts and no selection rule.
  I coded 19 actions and left out Abel, the Helsinki killings, Parsons and Bowles. Two creates
  (Leda, Castor) share order 1. Many fates are "not stated" in the dossier. The Proletheans and
  Neolution hold the same natural_order question with opposite polarity, and the series judges
  both sides negatively.

## 2. Rules unclear, contradictory or interpreted

1. **Withholding care** (§2.3 "leaving in peril" against §2.4's `by_omission` example "the doctor who
   withholds treatment", and the ruling "a killing is always damage"). This decides *The Black
   Stork*, the key test case for "facts against judgement".
2. **The agent is never the proxy** (§2.7). Parents who treat, abort or raise their own child get
   `no_one`. This erases the difference between a parent's informed decision and a stranger's act
   (Lorenzo's Oil, the abortions, Werner raising Julius).
3. **Shared order numbers** (§2.1) make action references in the judgements ambiguous (The Fly,
   Orphan Black). Actions need a unique id beside `order`.
4. **The direction rule** (`3_judgements.md` §4): (a) "argue with stance against" is −1 whatever
   the idea, which is wrong for identity ideas (Rightful Heir); (b) "a damage to a product to end
   the threat" times `condemned` gives +1 for a religious sect killing clones (Orphan Black);
   (c) "both signs in the top tier → mixed" ignores a sum of −7 against +3; (d) nothing covers
   abortion or contraception, nor concealments and abandonments done by a programme against its
   products.
5. **`fate_earned`: "own acts or nature".** Counting nature makes a malformed newborn "earn" its
   death (*The Black Stork*). Nature should probably count only when the story treats it as the
   participant's own doing or character.
6. **Abortion as `prevent`** makes every abortion a genetic action and pulls non-genetic works into
   the thread (*Where Are My Children?*).
7. **One idea in asserting form** (§1.2) does not say what to do when the asserting side relies on
   nurture (Mengele), or when two groups hold opposite forms of a natural_order claim (Orphan Black).
8. **`decided_by`** has no values for natural_order or identity ideas.
9. **Portrayal traits taken from dossier labels.** "Brilliant but eccentric scientist" sits in the
   synopsis of The Fly. Is it a plot fact or the summary writer's label? I treated it as a label.
10. **Agency of visions and divine acts**: no value fits (*The Black Stork*), so I used `not_stated`.

## 3. Vocabularies

- **Missing:**
  - technique `fusion` (The Fly);
  - motive `jealousy` (The Fly);
  - purpose `limit_family` (abortion and contraception for convenience);
  - purpose `unite` (Koroth, Worf);
  - purpose `eradicate` (the Proletheans; `contain` is meant for biocontainment);
  - affiliation `civil_society` (vigilantes, the ALD parents' group);
  - an act or technique for memory programming;
  - a value for an ordered or attempted reveal whose effect on the addressee is unknown.
- **Unused in my works:** `swap`, `evolution`, `recombination`, `spontaneous`; purposes
  `spare_parts`, `food`, `labour`; consent `proxy_deceived` (used once); `rival_of` (used once).
- **Hard to tell apart:**
  - `reform` against `control` against `bond`, for purposes about other people's faith or unity;
  - `preserve` against `evade`;
  - `conceal` against `halt` for destroyed records;
  - `rule` against `accept` when a ruler honours someone;
  - `damage` against `discover` for a duel that tests identity.

## 4. What the coding misses, and what seems useless

- **Missed:**
  - The pro-medicine, anti-establishment stance of *Lorenzo's Oil*: therapy is direction 0, and
    there is no slot for "lay against expert", which drives the story.
  - The *ending image* that reverses a resolution (Bobby with the photographs): it fits no action,
    and only the doubts and the contested judgements carry it.
  - For serials, the coding cannot express that the work's view is spread over many arcs.
  - Whether a work's "science" is eugenic propaganda: science_valence `positive` for *The Black
    Stork* and *Where Are My Children?* is technically right and misleading on its own.
- **Of little use here:**
  - The five portrayal traits are almost always `not_stated`; I filled about five values in eight
    works.
  - `realism` is not used by the judgements, by design.
  - `known_at_start` for long-dead sources (Hitler, Kahless).

## 5. central_conflict

Writing it first was easy and quick. The coding did not make me want to change any sentence. Two
sentences now seem slightly off:
- For *Twins* I wrote about the brothers' bond and their mother. The codebook pushed me to see the
  nature/nurture test (genetic failure against choice), which the sentence mentions only in passing.
- For *Orphan Black* I named the Proletheans as a secondary threat. The coding showed the series'
  core to be control over reproduction and the parent-child bond, which my sentence only partly
  captures.

The free sentence did catch what the codebook misses in *Lorenzo's Oil* (lay persistence against
expert caution) and in *Rightful Heir* (faith against fact).

## 6. Changes I would make, ranked

1. Settle withholding of care and mercy (one rule: deliberate withholding that kills is `damage`,
   `by_omission: yes`; delete the conflicting example or the peril rule's scope).
2. Allow a parent or guardian who is also the agent to be coded as an informed proxy (a new consent
   value `own_guardian`, or drop the "agent is never proxy" rule for parents).
3. Give every action a unique id; keep `order` for chronology only.
4. Revise the direction rule: no direction for argue on identity ideas; direction 0 for
   anti-product violence by antagonists, or direction taken from the agent's stated aim; replace
   "both signs → mixed" by a margin (for example mixed only if the minority sign is at least a third).
5. Add a medicine/therapy valence (or a lay-versus-expert slot) so that disease-treatment works are
   not all `neutral`.
6. Decide whether abortion and contraception enter the genetic thread only when done by heredity.
7. A selection rule for serials (per season arc, or per central participant's fate).
8. Narrow "nature" in `fate_earned`.
9. Add the missing terms in §3.

## 7. Time and effort

Most of the effort went into four things:
- segmenting the serial (Orphan Black) and keeping the films near 15 actions;
- the consent and agent decisions for abortions and treatments;
- the direction of each judged action for the portrayal, where the rule often contradicted my
  reading and I had to show both;
- separating plot facts from the dossiers' framing labels (The Black Stork's real-life material,
  "eccentric", "erratic", "sinister").

The central conflicts took about 5% of the time, the facts about 60%, the judgements about 35%.
