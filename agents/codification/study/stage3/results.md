# Stage 3, the check run: results (2026-12-12)

This run checked the documents revised after stage 2 before they are used on the rest of the
corpus. It coded 23 works, all coded before in stage 2, and used 8 agents:

- three coders (A1–A3) coded every work once;
- two second coders (B1, B2) coded 10 of the works again, to measure agreement;
- two tension analysts (T1, T2) read all 23 works;
- one adjudicator (J) settled the analysts' disagreements.

The works are in four groups (`plan.md`):

| Group | Works | What it checks |
|---|---|---|
| target | 13 | stage 2 went wrong in a way a revision addresses |
| units | 3 | series coded in units |
| compliance | 3 | works the documents now cite as worked readings |
| control | 4 | everything agreed in stage 2, so nothing should change |

The documents did not change during the run.

The underlying tables are:
- `check_tables.md`: each work, stage 2 against stage 3;
- `comparison_tables.md`: the usual measures.

Problems raised during the run are in `run_problems.md`, and the launch log is in `launch.md`.

## 1. Conduct

- **All 8 agents finished.**
  - No agent hit a usage limit or a safety cut-off.
  - Every file parses, has no nulls and covers its works.
  - Action numbers are unique within each work.
  - Every series coded in units pools as `1_foundations.md` says.
- **Blindness:** none of the 405 tool calls touched `data/titles/`, `source_data/`, the stage 2 codings, another agent's folder or a forbidden document. No temporary file was left outside the agents' own scratch folders.
- **Compliance works are coded non-blind.** A1 says it coded *Hobbs & Shaw* knowing the answer, because a ruling names the film and gives the expected judgement. From the dossier alone A1 would have judged the making of the virus `contested`, not `condemned`. These works test whether coders follow the documents, not whether a rule generalises.
- **Small format points:**
  - The validator flags `kind: arc` and `kind: episode` as unknown terms. They are written in quotes in `format.md`, not as backticked terms, so the validator misses them; the values themselves are right.
  - A2 added a `central_conflict_by_unit` field that the format does not have.
  - Three minimum-set gaps (A2: *Bigfoot vs Krampus*, *TMNT*).

## 2. The derived portrayal: stage 2 against stage 3 on the same works

Counted per coding (`check_tables.md` §2):

| | Stage 2 | Stage 3 |
|---|---|---|
| derived value = the coder's own reading | 14 of 26 | **25 of 33** |
| derived value = the site's value (works the site has evaluated) | 7 of 17 | **12 of 19** |
| control works unchanged | – | **4 of 4** |
| target works whose derived value changed (A coder) | – | 6 of 13 |

### Each revision

- **Directions by purpose.** It worked.
  - *Dual*: mixed → **negative**. The villain's evasion now points 0.
  - *The Witch: Part 2*: stays negative.
  - *Limitless*: the endorsed investigative steps that piled up −1 in stage 2 (4) now point 0 (0 at −1). Still negative, now for the right reason.
- **Practitioners judged by their genetic work.** Mixed result.
  - *Hobbs & Shaw*: positive → **negative**, your value. This is non-blind (§1).
  - *Children of Auron* went the wrong way: mixed → negative, while A2 reads mixed. Three condemned villain acts that seize the cloning point +1 and outweigh the endorsed rescue of Auron's cloning, which sits in a lower tier.
  - Egghead in *One Piece*: still negative, and A1 now reads negative too.
- **Biological agents against drugs.**
  - *NightMan*: positive from both coders, and both now read it positive (stage 2 read neutral).
  - *Warning Sign*: **mixed** from both coders independently, which is the site's value. But both coders read it negative. They say `mixed` comes from splitting the cure into four acts that balance the weapon and the cover-up.
- **MacGuffin counts, register does not weigh.**
  - *Bigfoot vs Krampus*: negative → **neutral**; both coders read neutral.
  - *Island Claws* stays negative. A1 reads negative and B1 reads neutral: the film never settles whether the crabs come from a nuclear spill or from genetic tinkering.
- ***Rightful Heir*:** negative → **mixed**, the site's value. A1 reads mixed too. But the margin is two elements against one, exactly on the one-third threshold. And two worked readings fit the same act: keeping the clone as a figurehead can count as using a made person as a means (+1) or as an act on him as a person (0).
- ***The Escape*:** the coders split, A2 negative and B2 neutral (stage 2: positive). They read the recapture of the clone differently:
  - "ends a threat from its making", which points −1;
  - "done for another end", which points 0.
- ***In the Flesh*:** A3 derives positive and B1 mixed; their readings are neutral and positive. It stays unsettled.
- **Units.**
  - *Stargate SG-1*: both coders made 9 units, though with different arc and episode splits (4 arcs and 5 episodes against 5 arcs and 4 episodes). Both pool to negative. The 8 matched units agree on the portrayal in 6.
  - *Stargate Atlantis*: the reading now matches the derived value.
  - *One Piece*: two arcs, as in stage 2.
  - Pooling is defined only for the portrayal. *One Piece*'s arcs give opposite heredity stances, and no rule pools them.

### The coding agreement (10 works coded twice; different works from stage 2's 10)

| Measure | Stage 2 | Stage 3 |
|---|---|---|
| judgement α | 0.76 | **0.86** |
| direction α | 0.75 | **0.90** (94% identical) |
| `overall_portrayal`, coder A = coder B | 9 of 10 | 8 of 10 (*The Escape*, *In the Flesh*) |
| `act` α | 0.82 | 0.91 |
| `agents` α | 0.60 | 0.77 |

**Direction agreement rose with the purpose question.** The worry was that turning the fixed rules into a judgement would cost reliability; it did not. This set is small, though, and differs from stage 2's.

## 3. Tensions

| Measure (same 23 works) | Stage 2 | Stage 3 |
|---|---|---|
| tensions kept by the adjudicator | 65 | 56 |
| central | 36 | 34 |
| adjudications | 27 | **30** |
| by issue: presence | 12 | 10 |
| by issue: number | 3 | **7** |
| by issue: answer | 7 | 8 |
| by issue: centrality | 2 | 3 |
| by issue: mode | 3 | 2 |

| Analyst against analyst | Stage 2 (all 119 works) | Stage 3 |
|---|---|---|
| presence α | 0.87 | 0.83 |
| centrality α | 0.68 | **0.79** |
| mode α | 0.74 | 0.74 |
| answer α | 0.87 | 0.78 |

- **The revised sheet did not reduce adjudications.** Disagreements over the number doubled (3 → 7). The new precedence list leaves gaps (J, T1, T2):
  - **2.4 against 2.1.1** when the creature's claim is carried by an outsider rather than owed by the maker (*Okja*, *The Escape*);
  - **who counts as "owner"** when someone commissions or delivers a being;
  - **1.4 against 2.1.1** when the "bettering" is done to unwilling victims;
  - **1.1 against 5.6** when zealots call clones abominations;
  - **2.1 against 2.1.1** for a villain who kills to remove an obstacle.
- **Centrality agreement rose** (α 0.68 → 0.79), the effect the centrality test was meant to have.
- **Second numbers for the same good persist.** Analysts give one when they recognise a named case, even though the sheet now says to map each bearer's good first. Presence α is 0.86 for T2 against J and 0.97 for T1 against J: T2 records more extra tensions.
- **`no_ending`** was used once.
- **Class 6 (us against them) still lacks `no_ending`.** Both analysts raised it, after I missed it in the revision.
- **No new tension** was recorded. Both analysts saw a "noble lie" in *Rightful Heir* and filed it under 2.5.

## 4. Problems the coders raised (ranked; details in `run_problems.md`)

1. **How finely actions are split decides the result** (A3, B1). The tiers add up actions, so a cure split into four steps balances a whole weapon-and-cover-up chain (*Warning Sign*). The analyst's free choice of what to judge beyond the minimum set does the same.
2. **Worked readings that fit the same act** (A1, A2, B2):
   - recapturing a made being: −1 or 0 (*The Escape*, *Lilo & Stitch*);
   - a figurehead clone: +1 or 0 (*Rightful Heir*);
   - undoing a genetic harm with genetics: −1 as reversing an alteration, +1 as biotechnology the rescuer (*TMNT*);
   - a rescue from a programme: −1 or 0.
3. **The tiers cannot tell admiring a practice from condemning its misuse** (A2: *Children of Auron*). Condemned villain acts that advance the practice outweigh the endorsed practice itself, which sits in a lower tier.
4. **Accidental creation points 0** (B2). So superhero-origin works are decided by the villain institutions alone (*TMNT* derives negative; B2 reads mixed).
5. **What the work criticises** (A3). The rules ask how a work judges genetics, not whether genetics is its target: *Okja* (the meat industry), *Warning Sign* (government secrecy), *In the Flesh* (the Cold War). A3 proposes a work-level field for the target of the critique.
6. **A cause the work leaves open** (A1, B1: *Island Claws*). An undecided cause, nuclear or genetic, decides the portrayal.
7. **Series:**
   - two rules both apply to a long series with a thin dossier: "several stories → units" and "many episodes, one paragraph → one arc";
   - pooling exists only for the portrayal;
   - there is no per-unit context or `coding_basis`;
   - S8's length target is too low for multi-season arcs.
8. **Smaller rule conflicts:**
   - declining an act against "plans not carried out are not coded";
   - C9 against S5 for a later accidental effect;
   - whether to code someone who carries out an act on orders;
   - whether a dossier's labels count when its sources are only in the header (the qwen dossiers);
   - `argue` with no knowledge, idea or practice as its topic.
9. **Missing terms:**
   - purpose `eliminate`;
   - trait `memory`;
   - affiliation `activist`;
   - origin `built`;
   - consent `conditioned`;
   - defies `design`;
   - relation `maker_of`;
   - a motive for posterity;
   - an act for selling a being;
   - an act for a gift.

## 5. For the curator's decision

1. **Use the documents on the rest of the corpus now, or after one more revision?**
   - For going ahead now:
     - reading against derived rose from 14 of 26 to 25 of 33;
     - site agreement rose from 7 of 17 to 12 of 19;
     - the controls held;
     - direction and judgement agreement rose.
   - Against: the tension sheet did not reduce disagreements, and points 2–4 below are known sources of error.
2. **Worked readings that fit the same act** (§4 point 2). Should the purpose question decide these cases with one more line each, and if so, which way?
3. **Misuse against the practice** (§4 point 3, *Children of Auron*). Should a condemned seizure of an endorsed practice by villains count against the practice, as now, or against the villains only?
4. **Segmentation** (§4 point 1). Two options:
   - a rule that a practice's steps toward one result are one action;
   - weighing each genetic act by the work's own emphasis.
5. **The target of the critique** (§4 point 5). Should a work-level field record it, outside the derivation?
6. **The tension sheet:**
   - close the precedence gaps (§3);
   - add `no_ending` to class 6;
   - make the instruction to map each bearer's good first more prominent, or drop the named cases from the second-number list.
7. **Series** (§4 point 7) and the missing terms (§4 point 9). These are mechanical; I can decide them as before.
