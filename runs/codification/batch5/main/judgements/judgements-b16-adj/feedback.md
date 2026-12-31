# Feedback, judgements-b16-adj

Works: tt27331322, tt11539996, tt1341338. The analysts agree on every value both record except one
(`fate_earned`), and on all directions, `intervention_outcome` and `portrayal`. 14 disagreements:
3 of presence, 1 of `fate_earned`, 2 of evidence, 8 of `description` wording.

## Disagreements and their cause in the sheet

1. **A loss caused by another person whose motive is not stated** (Marc, tt27331322; §7). One
   analyst wrote `fate_earned: no` (misfortune), the other `unmarked`. §7 lists misfortune under
   `no`, but does not say what to do when the facts leave the cause open.
   *Change:* "when the facts do not state why it happens (`motive: not_stated`) and the work does
   not show it, `unmarked`".
2. **A company exposed at the end, with no `story_end` in the facts** (Optimo, tt11539996; §7). The
   exception for a missing ending gives only a killing as its example, so analysts differ on
   exposure or ruin.
   *Change:* say whether the public exposure of an organisation is an ending. I read it as no,
   unless the work also shows its ruin, closure or punishment.
3. **Clients of a condemned practice in a satire** (Claire's parents, tt1341338; §6 "Also judged").
   Both analysts condemn the act because the satire mocks it; only one condemns the people.
   *Change:* "when the work ridicules an act through the people who do it, judge them too; when
   it ridicules only the service, leave them out".
4. **A critic's phrase used as evidence** (Susan, tt1341338; §0). The rule is clear; the slip comes
   from the enrichment mixing reviews with dialogue.
   *Change:* a check in `code/codify.py` that warns when an `evidence.dossier` quote sits on a line
   whose label is marked "(a review)".
5. **`because_of` with both an order and `development`** (Sarah, tt11539996; §8). *Change:* use
   `development` only when no coded act explains the change, or when it adds something named.
6. **Descriptions** (§10). They always differ in wording and rarely in content. The differences
   that mattered were interpretive sentences ("the satire shows…") and unlabelled dialogue lines
   given to a character as certain.
   *Change:* "no sentence on the film's aim without a source label; keep the enrichment's
   'unlabelled'". Adjudicating wording alone could be dropped: take one analyst's text unless it
   says something the evidence does not.

## Doubts both analysts raised, which the sheet could settle

- **A maker who turns whistleblower** (Sarah; §9 D7): direction `1` as a maker, although all her
  acts on the thread point `-1`. Both chose `1`; no rule says so.
- **Knowledge that counts against a product** (KN, tt11539996; §9 D7): "the knowledge so gained" is
  usually `1`. Both chose `-1`; an example would fix it.
- **A client who is also the victim** (Susan; §6, §9): the practitioner rule bars `endorsed`, so
  both chose `contested` for a character the film sides with.
- **An antagonist whose will is in doubt and whose maker is unknown** (the boy, tt1341338; §6): the
  rule sends the judgement to the maker, but none is named.

## Time

About two minutes by the clock for the three works together, reading included; not measured per work.
