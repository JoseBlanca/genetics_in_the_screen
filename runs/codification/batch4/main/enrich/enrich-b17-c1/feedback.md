# enrich-b17-c1: feedback

## Minutes per title

About 17 minutes for the three together, about 6 each (measured for the batch, not per title).

## Sources too thin

- **tt31173249 Z-Mom: act on this.** The dossier and `wikipedia_en.txt` rest on a Wikipedia article deleted on 2026-12-20 as presumed LLM-generated (`works/sources/tt31173249/enrich_4.txt`, the deletion log). The producer's synopsis, TMDB and juksun mention no scientists, experiment, immunity or deliberate release. All the dossier's genetic elements come only from the deleted article. Any scope, facts or tags derived from it need checking. No dialogue file.
- tt24786094: reviews agree the plot is hard to follow; the dialogue is the only firm evidence for the gene editing.

## Brief: unclear or did not fit

- The brief has no rule for a cached source found to be withdrawn or deleted at its origin. I kept the label, marked it deleted and listed what no other source supports.
- Other cached Wikipedia pages may have been deleted in the same clean-up of LLM-generated articles. A check of all `wikipedia_en` URLs against the deletion log may be worth doing (not done here).
- OPUS dialogue for tt26756685 is only in `cache/opus/texts/`, not under `works/sources/`; I named the cache path in the check line. For tt24786094 both exist.

## Questions for the curator

- **tt31173249 Z-Mom**: does it belong? Plot in the surviving sources: a mother's family visits a private corporation's island, zombies (a "zombie virus outbreak") overrun it, her family and infant turn, she chooses to turn and then decides to save them and others. No genetic element is stated.
