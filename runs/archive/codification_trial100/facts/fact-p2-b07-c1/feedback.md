# Feedback, fact-p2-b07-c1

## (a) Rules that were unclear

- **A set-on creature as agent** (Hammerhead, tt0459392). §5.3 says a subordinate that only executes (a set-on dog) is not coded. Dossier: "King releases Paul ('Hammerhead') to eat the doctors ... The creature kills most of the guests." Paul is King's engineered son, his mind is contested, and he later turns on King of his own accord. I made King the agent of the killings (damage), with Paul's release as a liberty outcome. The sheet's set-on-dog rule and the Jurassic Park `free` + creature `damage` pattern point in different directions here.
- **Self-test of a treatment vs modify** (Brilliant, tt0396514). "To recover her memories Elizabeth has Ricki inject the experimental treatment into her brain." §5.2 says a self-test is `use`, `experimental`. But her aim is to get her memory back, and the change in the patient is a gene therapy (`modify`). I chose `use`, purpose heal + know.
- **Clone's genetic parents** (No Ordinary Baby, tt0289658). Amy is a clone of the Hytners' dead IVF daughter. Are the Hytners `genetic_parent_of` the clone, or is only Katy `genetic_source_of`/`shares_genome_with`? I coded both. Virginia carries a clone of her own daughter, so her role is neither `carrier` (the clone is partly hers genetically) nor `source`. I chose `carrier`.
- **expression for a nonvolitional agent** (Painkiller Jane, tt0466391). A virus altered in Jane's body changes her. "As the agent designed or predicted" cannot apply, so I used `not_applicable` on a `modify`/`create`. The validator accepted it.
- **Cast-member status** (Brilliant). The dossier's synopsis contradicts the enrichment on who was hypnotised into the false Adam memory, and on who injected the treatment. I followed the enrichment and wrote an amendment.

## (b) Values needed that the lists lacked

- `purpose` for protesters and campaigners who urge a ban or a stop (No Ordinary Baby, opponents of cloning): nothing fits. I used `not_stated`. A value such as `stop` or `prohibit` would have helped.
- `expertise` for a journalist: I used `investigator`. A note in the sheet would settle it.
- `role` for a gestating mother who is genetically related to the clone she carries: none fits.

## (c) Where the sheet did not decide, ranked

1. Who is the agent when a made creature is unleashed by its maker and kills (Hammerhead).
2. A self-administered experimental gene therapy whose aim is a cure (Brilliant): `use` or `modify`.
3. Disputed authorship of a genetic act, where the dossier states one version and the enrichment says the film gives only mutual accusations (Painkiller Jane: `contested` agents).
4. Whether an implied act counts as a stated one (Painkiller Jane: Erfan "implied" to have taken the serum; coded, with a doubt).
5. How far S1 (c) reaches in a thriller: Adam's suicide (Brilliant) and Shinzon's thalaron attack (Nemesis). I left the first out and coded the second.

## (d) Series units too thin to code

None. All five works are films, and Painkiller Jane here is the 2005 TV film, not the series. No work was coded in units.

## (e) Minutes per work

- tt0289658 No Ordinary Baby: 5
- tt0253754 Star Trek: Nemesis: 3
- tt0396514 Brilliant: 3
- tt0459392 Hammerhead: Shark Frenzy: 3
- tt0466391 Painkiller Jane: 3

## Note on procedure

To learn its usage, I opened the first lines of `code/validate_coding.py` (the docstring and vocabulary) before running it. That file is not on my reading list. It did not change any coding choice.
