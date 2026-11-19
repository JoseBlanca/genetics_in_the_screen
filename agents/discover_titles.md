# Brief: find more films, series and episodes about genetics

You are expanding a database of films and TV shows that deal with genetics or feature geneticists. The project owner, a geneticist, curates it. Read `data/README.md` first. The current entries are in `data/titles/*.json`: list them (IMDb ID, title, year, type) before you start, so you know what is already there.

## What qualifies

The owner's criterion is broad: titles that **talk about genetics** or **in which geneticists appear**.

**Include**, among others:
- genetic engineering, gene editing, GMOs, hybrids and chimeras;
- cloning, eugenics, selective breeding of humans, "designer babies", genetic determinism;
- heredity and nature versus nurture; genetic diseases and genetic testing when they are central;
- DNA forensics or paternity when central to the plot;
- biographies and documentaries about genetics and geneticists;
- mutants when the story frames them in genetic terms;
- a character who is a geneticist, even when the profession plays a minor role (the owner includes *The Hand That Rocks the Cradle* for this reason).

**Exclude:**
- purely supernatural or magical transformations;
- radiation monsters with no genetic framing;
- titles where "DNA" is a single throwaway line.

All countries, eras and formats count: films, TV films, series, single TV episodes, anime and documentaries. For a series where only one episode is relevant, add the **episode**, not the series. Add a whole series only when genetics runs through it.

## Where to look

The first pass already used Wikipedia's "List of films about genetic engineering", "cloning in fiction" and "eugenics in fiction", and IMDb keyword pages. Go beyond those:
- **TV Tropes:** pages such as Designer Babies, Cloning Blues, Super Breeding Program, Mad Scientist, Genetic Engineering Is the New Nuke, Uplifted Animal and Mutants.
- **Wikipedia categories** and their Spanish equivalents: "Films about genetic engineering", "Films about cloning", "Films about eugenics", "Television episodes about cloning", "Films about genetics" and so on.
- **Wikidata:** works whose main subject (P921) is genetic engineering, cloning, eugenics, DNA or genetics, and works with a fictional character whose occupation (P106) is geneticist.
- **Lists:** Letterboxd lists, fan wikis (Star Trek Memory Alpha, the X-Files wiki, Doctor Who and so on) and episode guides of science-fiction series (The Outer Limits, Fringe, Stargate, Doctor Who, Black Mirror, Orphan Black and others).
- **Academic and teaching sources:** filmographies in books and papers on genetics in film (for example David A. Kirby's *Lab Coats in Hollywood*; articles in Nature Genetics, Genetics or PLoS on genetics in cinema), university course lists, and Spanish blogs and teaching resources on "genética y cine".

IMDb and FilmAffinity block automated fetches. Verify IMDb IDs through Wikidata (P345) or search results instead, and do the same for FilmAffinity IDs (P480).

## Adding entries

- **Check for duplicates** against the existing entries, by IMDb ID and by title. Watch for an episode of a series that is already in the list, and for remakes or sequels that may or may not be distinct entries (they usually are).
- **Add only titles you are confident about.** Genetics must be clearly part of the story, according to a source you actually read, and the IMDb ID must be verified. Put borderline cases in your report instead of adding them.
- **Create entries only with** `uv run scripts/add_entry.py NEW.json` (run `--help` for the format; use `--dry-run` first). Never write files in `data/titles/` directly; other agents are working in parallel.
- **Fields:** the year of first release. `title.es` is the release title in Spain, or the original if there is none. `title.en` is the English release title. `documentary` is yes or no. For episodes, include the series IMDb ID, the series title, the season and the episode number. Include `filmaffinity` only if verified.
- **Do not write** descriptions, classifications or images; other steps handle those.
- Keep scratch files in your scratchpad. Do not commit.

## Report

Report back concisely:
- the titles added: IMDb ID, title, year, type, and one line on why each qualifies, with the source;
- the borderline candidates you did not add, each with the reason for your doubt;
- the sources you searched, so a later pass does not repeat them;
- any errors or duplicates you noticed in the existing entries.

## Fetching pages

Fetch web pages with `uv run scripts/webget.py URL` (run from the repo root; add `--max-chars N` to limit output) instead of your own fetch tool. It caches every page, so nothing is downloaded twice, and it identifies the project politely. Searching the web with your search tool is fine.
