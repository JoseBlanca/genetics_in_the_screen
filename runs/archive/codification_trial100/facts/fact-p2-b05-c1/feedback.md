# Feedback, fact-p2-b05-c1

## (a) Rules that were unclear

- **A1 `prevent` for a mutation kept from happening** (tt0101962). "They propose traveling back to 1944 to remove the Godzillasaurus from Lagos Island before the nuclear tests, thereby preventing its mutation." The key has `prevent` only for conception, birth or reproduction. Nothing covers keeping an existing being from being genetically changed. I coded `prevent` with `by_heredity: yes` and wrote a doubt.
- **G6 story-world order under time travel** (tt0101962). The 1992 discovery, the 1944 trip, the 1970s submarine leak and the 1992 return can be ordered by absolute time or by the order the characters live them. I used the order the characters live them.
- **Who counts as "instigator" when a child is told to make pets** (tt1147511). "Doraemon: ... 'Then, we make pets' ... 'Minister of Pets, okay?'" The rule fits a funder or a boss, not a game of ministries among friends. I coded Doraemon as instigator.
- **Story_end when the transformation comes before an exile** (tt0610945). The appendix covers transformation followed by death, but not transformation followed by self-exile. I coded `loss` on the exile.
- **The sheet's "Read only" list vs the validator** (process). I glanced at the top of `code/validate_coding.py` (docstring and vocab) before running it. That file is not on the reading list. Say whether this is allowed.

## (b) Values needed and missing

- `relation`: an ancestor relation, `genetic_ancestor_of` (tt0101962: Emmy is Terasawa's descendant). I proposed it.
- `purpose`: "pet" (tt1147511, tt0101962 "perfect pets"). I used `bond`.
- `trait`: growth or maturation, or milk yield (tt0110093, LDF makes a calf a milk cow in nine months). I used `ability`.
- `genetic_status`: a value for a made hybrid or a designed being with no single designed trait (the Doraemon creatures, the Dorats). I used `trait_variant`.

## (c) Places where the sheet did not decide, ranked

1. Acts done to prevent a genetic change rather than a birth (tt0101962, action 3).
2. Whether to code a reanimated fossil as `cloned` or `assembled` (tt0118912). The plot says "reanimate"; the log says "cloned the DNA".
3. Whether a story whose genetics is a label on a product (LDF, "genetically engineered hormone") is `complete` or `minor` (tt0110093). The hidden cancer finding drives the whole plot, so I chose `complete`.
4. Cyborgs rebuilt from a genetic product's remains (tt0101962, Mecha-King Ghidorah): whether they are on the thread, and which act and origin they take.
5. Whether a reveal of a fact about a genetic product's effect (LDF causes cancer) is a genetic fact. I coded `trait: disease`, technique `none`.

## (d) Units of series too thin to code

None. tt0610945 is a single episode, coded as a whole work.

## (e) Minutes per work (estimates)

- tt1147511 Doraemon: 12
- tt0101962 Godzilla vs. King Ghidorah: 20
- tt0110093 I Love Trouble: 14
- tt0610945 The Incredible Hulk "Man to Man, Beast to Beast": 12
- tt0118912 DNA: 15
