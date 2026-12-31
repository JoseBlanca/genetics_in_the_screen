# Feedback, facts-b12-c1

## (a) Unclear rules

1. **`regime` when the makers are not human** (Oblivion, Pacific Rim). "None by humans → `natural_only`" is the first key, so stories that turn on alien cloning are coded like stories of natural variation, and the validator then forces `access: not_applicable`. Oblivion: "The Tet creates thousands of clones of astronaut Jack Harper and his co-pilot Victoria Olsen"; the clones are made to serve without a say, which `access: imposed` would record.
2. **`create` or `modify` for embryos that are changed** (Hanna). "They took fertilized embryos and made small changes to them": A2 and `altered` fit the words, but the sheet names Hanna as engineered under `expression`. Coded `create`, `engineered`.
3. **`expression` with several traits** (Hanna). One value covers strength (as designed) and lack of pity (contrary). The sheet's example gives `contrary`, which I followed; `partly` describes the whole better.
4. **`halt` beside the act that destroys the maker** (Oblivion, Pacific Rim). One explosion ends the maker, the project and a hero's life. Oblivion has a `damage` and a `halt`; Pacific Rim only a `halt`, as no harm to the makers is stated.
5. **The drift with a Kaiju brain** (Pacific Rim: "Newton drifts with a Kaiju brain and learns that the Kaiju are bioweapons"). Learning by an untested procedure on oneself is both a `discover` and a `use` of oneself. Coded `discover`, `experimental: yes`.
6. **A made population whose member is born** (Pacific Rim, the infant of the pregnant Kaiju). The rule gives it the population's origin (`cloned`), against what is shown.
7. **A plan known from a file** (Lockdown: "Project Quietude. / Destroy files."). Not clear whether this is a `halt` or a plan never carried out. Coded `halt`, `failed`.

## (b) Values missing

- `affiliation`: nothing for a being that serves an alien power (the clones of the Tet). Coded `unknown`; proposal `alien_power` in Oblivion.

## (c) Where the sheet did not decide, ranked

1. `regime` and `access` with non-human makers (a1).
2. `create`/`engineered` against `modify`/`altered` for changed embryos (a2).
3. Hanna's tested idea: `borne_out` `no` (upbringing) or `mixed`; she is good-natured but kills readily.
4. Oblivion's idea "a clone carries the self of its original": whether the work is built to test it is my reading of Malcolm's and Sally's lines.
5. Lockdown's virus: "human engineered" is asked, never settled; `technique` `not_stated`.
6. Attack of Mark's Clone: whether scrapping the clone for parts is `by_heredity` (clones are said to be made for body parts, but no line ties this scrapping to it).
7. `time` for 2077 in a film of 2013: near or far future has no stated limit.

## (d) Units too thin to code

None: no work was coded in units.

## (e) Minutes per work

By the clock at the validator runs, about 6 minutes for the five, reading included. The works overlapped, so these are approximate:

| Work | Minutes |
|---|---|
| Hanna | 2 |
| Attack of Mark's Clone | 1 |
| Lockdown | 1 |
| Oblivion | 1 |
| Pacific Rim | 1 |

Each work's `central_conflict` was written after reading its files and before its coding, and not changed. The JSON files are written by the small builders in `scratch/`. `scratch/quotes.py` checks that every quote is in the dossier or enrichment; the only additions are the notes "(secret to ...)" that `known_at_start` asks for.
