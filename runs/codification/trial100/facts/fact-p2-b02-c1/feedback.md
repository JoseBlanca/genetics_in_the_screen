# Feedback, fact-p2-b02-c1

## (a) Rules that were unclear

- **S1 and murders that test an idea** (tt0063729 *Twisted Nerve*). The dossier says the film used Down syndrome "as a catalyst for Martin's actions", and a lecture asks whether "some error in the chromosome structure" makes the psychopath. Martin has no stated genetic status, so under S1 (b) his murders are off the thread, but S8 says never to drop "acts testing an idea the work is built to test". I coded them, with coding_basis `complete`. The sheet should say whether S8's "never drop" can bring an action onto the thread that S1 leaves out.
- **`create` with no agent** (tt0056931 *Children of the Damned*, "born without fathers"). `expression` asks whether the trait shows "as the agent designed or predicted". With agent `not_stated` there is nothing to compare against. I left it `not_applicable`, and the validator warns.
- **Agency of an accidental act within a planned one** (tt0056931: "the commander cancels the attack, but a dropped screwdriver triggers the bombardment"). The "accident" case covers an intentional act with an unforeseen outcome. Here, though, the act itself was not willed at that moment. I chose `nonvolitional`.
- **Blackmail** (tt0065761 *The Cat o' Nine Tails*, "he tries blackmail"). No act fits well: `use`? `damage` (wealth)? `argue`? I chose `damage`.
- **A warning that is both a fact and an urging** (tt0063729: "the mother was warned to have no more"). It could be `reveal` or `argue`. I chose `reveal`.

## (b) Values needed and missing

- An expertise value for a **historian / non-science officer** (McGivers, tt0708447). I used `operative`.
- No `kind` for a character whose species the dossier does not state (Spock). I used `not_stated` to keep to G4.

## (c) Where the sheet did not decide, ranked

1. Whether a work built on a nature-or-nurture question brings the protagonist's non-genetic crimes onto the thread (*Twisted Nerve*). This decides between `complete` and `minor`.
2. How strict "genetic" is when the dossier's only genetic words come from Wikipedia ("genetically perfect", "eugenics") and the film shows only grafting and shrinking (tt0059914 *Wild, Wild Planet*).
3. `borne_out` when a carrier of the "criminal" variant kills, but for a non-hereditary reason: to hide the label (*Cat o' Nine Tails*). I chose `mixed`, decided by `circumstances`.
4. `kind` and `origin` for beings whose nature the characters dispute but the ending settles (the children in *Children of the Damned*: "another species" or "man advanced a million years").
5. `variant_origin` for products of selective breeding (Khan): `inherited` or `induced`.

## (d) Units of series too thin to code

None: "Space Seed" is a single episode, coded as a whole work.

## (e) Minutes per work

- tt0056931 *Children of the Damned*: about 14 (includes reading the sheet)
- tt0059914 *Wild, Wild Planet*: about 6
- tt0708447 *Space Seed*: about 7
- tt0063729 *Twisted Nerve*: about 7
- tt0065761 *The Cat o' Nine Tails*: about 6
