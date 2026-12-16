# Brief: find more films, series and episodes about genetics

You are expanding a database of films and TV shows that deal with genetics or feature geneticists. The project owner, a geneticist, curates it. Read `works/README.md` first. The current entries are in `works/entries/*.json`: list them (IMDb ID, title, year, type) before you start, so you know what is already there.

## What qualifies

The owner's criterion is broad: titles that **talk about genetics** or **in which geneticists appear**.

The site has three groups; read "Scope: groups and prominence" in `docs/agent_docs/evaluate_titles.md`, and "What counts as genetic" there for the curator's rulings.

**Search actively for:**
- **genetics**, both as a plot theme and as a mention: genetic engineering, gene editing, GMOs, hybrids and chimeras; cloning, eugenics, selective breeding of humans, "designer babies", genetic determinism; genetic diseases and testing; lab-held or weaponised pathogens; mutants framed in genetic terms; a character presented as a geneticist, even in a minor role (the owner includes *The Hand That Rocks the Cradle* for this reason); passing mentions of DNA or genetics;
- **eugenics**: breeding programmes, forced sterilisation, hereditarian social policy, as a plot element;
- **nature versus nurture** when it is a main topic of the story.

**Do not search for forensics** (DNA identification in crime, paternity, remains). A title whose only genetic element is DNA identification is out of scope; record `forensics` only on a title that is in another group and where DNA identification is a plot point.

**Exclude:**
- purely supernatural or magical transformations, and radiation monsters with no genetic framing;
- reproductive technology (sperm donation, IVF) with no genetic framing and no nature-versus-nurture theme;
- plots whose only genetic element is that identical twins share DNA;
- a child resembling a parent, and a passing DNA test in a crime story.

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
- **Create entries only with** `uv run code/add_entry.py NEW.json` (run `--help` for the format; use `--dry-run` first). Never write files in `works/entries/` directly; other agents are working in parallel.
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

Fetch web pages with `uv run code/webget.py URL` (run from the repo root; add `--max-chars N` to limit output) instead of your own fetch tool. It caches every page, so nothing is downloaded twice, and it identifies the project politely. Searching the web with your search tool is fine.
