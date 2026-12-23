# Feedback: enrich-b22-c1

Title: tt0374454, The SoulTaker (2001), series, 13 episodes. Written: the series file and 11 episode dossiers.

## The brief: unclear or did not fit

- `enrich_context.py` prints "dialogue: none" for the series even though all 13 episodes are in the OPUS corpus; only `--episodes` shows it.
- The rule for series with a genetic premise ("a genetic act or claim drives at least one scene") is hard to apply when the engineered beings (the Flickers) are described as fragments of a soul in most episodes and as made from cells in one. I counted the study, making or judging of an engineered being as a genetic act.
- The brief asks to search the dialogue rather than read it whole. Here I read all 13 files: they are short, and no episode synopsis could be fetched.

## Thin sources

- No synopsis of single episodes: IMDb, TV Tropes, THEM Anime, DVD Talk (403) and Star Crossed Anime (406) refused. The episode dossiers rest on the dialogue and the character list of the Japanese Wikipedia, so action without dialogue may be missing.
- The subtitle files have no speaker labels.

## Checks

- Every quotation labelled as dialogue was compared with its subtitle file by `scratch/check_quotes.py`. It listed two wrong ones (episode 1), since corrected; the rest of what it lists are titles, quotations from web pages or the dossier's own sentences.
- Speaker attributions were made from the scene by one reader and not checked independently.

## Time

About 7 minutes for the title (15:53 to 15:59, by the clock).

## Questions for the curator

Do these episodes belong among the genetic ones? The first three have a dossier; the last two do not.
- Episode 2 (`tt0920307`): a Kirihara scientist experiments on Maya, a copy of the hero's sister, and dissects her. Nothing is said of genes or cells.
- Episode 8 (`tt0920300`): Kirihara completes an artificial mutant made from the copies' nervous systems; the alien recalls the contract to capture "the ultimate mutant". Nothing is said of genes.
- Episode 10 (`tt0920304`): the hero's father, dying of the gene-altering virus, tells him what it does to its victims, and they fight. The virus is discussed without genetic terms.
- Episode 3 (`tt0918053`): Asuka, a copy, claims to be her own being while Kirihara hunts her. Mostly a chase.
- Episode 4 (`tt0918054`): a Hospital mutant preys on girls at a school, among them a copy, Sayaka. No genetic claim.
