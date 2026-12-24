# Feedback, judgements-b33-adj (tt12809988, Sweet Tooth)

36 records: judgements 11 (minimum set 5, value 4, presence 2), directions 6, fates 5, changes 5,
scientists 9 (description 7, `weighs_people_first` 2). The two analysts agree on the portrayal, on
`intervention_outcome` and on most of about 90 judged elements.

## What recurs, its cause, and the change that would prevent it

1. **`minimum_set` on elements judged for a clash (§6; 4 records, plus action 10).** One analyst marked
   `yes` on supporting and minor participants (BI, FS, GI, TH), perhaps because §6 closes with "Judged
   from the facts as well: every clashing element". *Change:* in §6, "`minimum_set: yes` depends only on
   the three bullets (story end, harm by a protagonist or antagonist, narrative role), never on a clash."
   The check script could compute this field: it needs only the fact coding.
2. **A story end of a thing (§6, first bullet).** Action 11 ends the story of a laboratory and its samples;
   one analyst left it out. *Change:* "a participant's story, things and places included".
3. **`because_of` with acts later than `after` (§8; 5 records).** One analyst added later acts that
   confirm the change. *Change:* "`because_of` holds acts up to `after` in story time; later acts that
   confirm the change are left out."
4. **A natural or legendary substance as the first form of the meddling (§9, practitioner definition; TH,
   action 1; 3 records).** The conflict entry joins Thacker's taking and the laboratory in one MT-A1,
   while the fact coding gives his act no genetic technique. *Change:* say whether an act cited in the
   same entry as the genetic work takes its direction, or only the fact coding's technique counts. I
   followed the fact coding.
5. **Who counts as a practitioner when the facts give them no genetic act (§9; SC, 3 records).** The staff
   culture the eggs in the episode dossier but are agents only of a warning in the facts. *Change:*
   "a practitioner shown at the genetic work in the dossier counts, with a doubt".
6. **An `argue` whose topic is identity but which refuses the practice (D3; action 23).** D3 gives `0` for
   the topic and `-1` for the refusal. *Change:* "when the settled entry shows the speech as a refusal to
   go on with the practice, `-1`".
7. **An attack whose aim is to shape who is born, by a means that is not genetic (D5, D7; action 52).** *Change:*
   say that a coded purpose `shape_heredity` gives `1` whatever the means, or that the means must be
   genetic. I followed the purpose, with a doubt.
8. **Overriding `contested` on a losing pole (§5; actions 18, 31).** "Clearly departs" is read more or less
   strictly. *Change:* add two examples: an act wider than the pole's narrow point (a whole upbringing cited
   for its fence) → by the whole act; an act on a captive who asks to stop → `condemned`.
9. **Acts of a pathogen with good and bad results (§6; action 14).** *Change:* extend "an antagonist with no
   will is `unmarked`" to its acts.
10. **Entries named in a fate (§7; 4 records).** "Bears on this ending" is open. *Change:* "an entry whose
    acts cause the ending, or for which the ending is payment or reward".
11. **Descriptions (7 records)** always differ in wording. They are choices of text and not disagreements;
    the adjudicator could be told to list them only when the content conflicts.

## Notes

- The fact coding leaves empty the `story_end` of TC and CD, who die, and gives Ven's killing no action.
- "Minutes per work": I did not time the reading. By the file times, about 2 minutes passed between the
  first helper script and the clean check.
- `code/codify.py check`: 0 files with problems.
