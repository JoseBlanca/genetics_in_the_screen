# Assisted reproduction in fiction released before 1990: search report

The records are in `found.json` (94). Finished on 24 December 2026.

## How far the records can be trusted

- All 94 ids are in the IMDb table (`cache/imdb/title.basics.tsv.gz`), and the title, year and type
  were copied from it. Years are IMDb's, and for a series the year is that of its start.
- No work was watched. Everything rests on synopses, most of them short.
- 82 records rest on at least one page that was read. Two rest only on search excerpts (To Father a
  Child, Tomorrow's Child of 1982). Ten rest only on the title, or on the title and an excerpt that
  adds no plot; those ten have `what_happens` as "unknown", or as what the title says.
- 17 records are borderline, and their note says why. The usual reason is a surrogate whose pregnancy
  is not said to be medical; others are closer to cloning or to creature stories. In To Have and to
  Hold the synopsis says that the child is conceived naturally.
- When the source did not state the country, it was filled in from general knowledge for some
  title-only records (D.C. Follies, Luna, Maguy).
- Four long-running serials are recorded as series, because the episodes could not be identified. The
  storylines are later than the year shown: Days of Our Lives (c. 1975-77), General Hospital (between
  1965 and 1968), Crossroads (1983), and The Secret Storm (date not established, before its end in 1974).

## Counts

| Period | Records |
|---|---|
| to 1929 | 4 |
| 1930-1949 | 1 |
| 1950s | 7 |
| 1960s | 6 |
| 1970s | 19 |
| 1980s | 57 |
| **Total** | **94** |

All four records to 1929 are versions of *Alraune*. The one that IMDb dates 1929 is dated 1930 by
Wikipedia. Robot Jox is 1989 in IMDb and 1990 in Wikipedia.

| Country | Records |
|---|---|
| United States | 43 |
| United Kingdom | 7 |
| France, Japan | 6 each |
| Canada | 5 |
| West Germany | 4 |
| Brazil, Germany (before 1949), India, Spain | 3 each |
| Italy | 2 |
| Australia, Belgium, Finland, Hungary, Indonesia, Malaysia, Philippines, Poland, Turkey | 1 each |
| unknown | 2 |

Co-productions count once under each country, so the column adds up to 96.

| Role in the story | Records | | Certainty | Records |
|---|---|---|---|---|
| drives the story | 44 | | high | 46 |
| secondary strand | 34 | | medium | 31 |
| only mentioned | 3 | | low | 17 |
| unclear | 13 | | | |

By type: 48 films, 32 episodes, 5 TV films, 4 miniseries, 4 series, 1 short.

**The weight of the United States is partly an effect of the sources.** 25 of the 32 episodes are
American or Canadian, because English Wikipedia has episode tables with summaries for American series
and hardly any other country has an equivalent. The counts do not measure how common the subject was
in each country.

## Searches made

1. **Wikipedia full-text search**, 135 query lines in 35 language editions, with each result matched
   to IMDb through Wikidata and filtered by year. The queries and the number of hits are in
   `work/searchlog.tsv`, `work/o2a_searchlog.tsv`, `work/o2b_searchlog.tsv` and `work/o3_searchlog.tsv`.
   Languages: English, German, French, Italian, Spanish, Portuguese, Catalan, Japanese, Korean,
   Chinese, Swedish, Danish, Norwegian, Finnish, Dutch, Polish, Czech, Slovak, Hungarian, Russian,
   Ukrainian, Turkish, Hindi, Greek, Romanian, Serbian, Serbo-Croatian, Croatian, Persian, Arabic,
   Hebrew, Tamil, Malayalam, Bengali, Indonesian.
   - No hits at all: Danish "insemination film", Serbo-Croatian "umjetna oplodnja", Malayalam.
   - "test-tube babies" film OR television (English) failed because the server was busy and was not repeated.
   - Five English queries with OR returned tens of thousands of hits or more. Only the first were
     looked at, so they count as weak searches.
2. **Sweep of the episode tables of English Wikipedia** (`work/tables.py`; results in
   `work/tables_a.txt`, `tables_b.txt`, `tables_c.txt`), for 18 terms. It reads the source text of
   the tables, which the plain-text search shows badly. Reading the tables gave 11 records
   that the searches of films and titles had missed: Medic, Falcon Crest (3), 227, Night Court, Murphy Brown, L.A. Law (The Son Also Rises),
   Bizarre, Hades Project Zeorymer, War of the Worlds. It sees only series whose episodes have
   summaries there.
3. **IMDb title table**, for words of the subject in several languages.
4. **TMDB keyword pages**: artificial insemination, insemination, surrogacy, surrogate mother, sperm
   donor, sperm bank, sperm, fertility, fertility clinic, fertilization, in vitro fertilization,
   infertility, sterility, childless, embryo, impregnation, eugenics, homunculus and others.
5. **Episode guides**: thetvdb, ctva.biz, episode lists of medical, legal and family series.
6. **Web searches** in English, German, French, Italian, Spanish, Portuguese, Japanese, Korean,
   Chinese, Swedish, Danish, Polish, Czech, Russian, Turkish and for Indian cinema.

Three films (Demon Seed, Brave New World, Sexmission) were not led to by any search: they were known
beforehand and checked.

### Web searches that gave nothing

- American drama of the 1950s and 1960s (The Defenders, Ben Casey and similar); American soaps of 1985-88
- British single plays and Emergency Ward 10; EastEnders and Coronation Street in the 1980s
- French TV films and serials of the 1980s; German TV films and series (Schwarzwaldklinik, Lindenstraße, Tatort)
- Italian comedies with a sperm bank or a paid mother; Spanish comedies
- Swedish, Danish and Norwegian films; Polish, Czech and Soviet fiction (only a Soviet documentary of 1988)
- Mexican, Argentine and Venezuelan films and telenovelas; Brazilian telenovelas before 1990
- Korean, Hong Kong and Taiwanese films; Japanese television drama of the 1980s
- Lesbian self-insemination in fiction before 1990 (only documentaries)
- Plots of the Turkish film, the Brazilian Mulher de Proveta and the title-only episodes

The search stopped when the last round of web searches, in about ten languages, brought no new work
except title-only leads. The sweep of episode tables was still giving new episodes on its first two
passes; its third pass, with wider terms, gave one.

## Seen and left out

- **Surrogacy or a paid mother with no medical means:** Paternity (1981), Sibaji (1986), Black Market Baby (1977).
- **Creature or alien impregnation, cloning, homunculi:** Inseminoid, Humanoids from the Deep, Alien
  Seed, The Boys from Brazil, Spermula. The line is thin next to Demon Seed and War of the Worlds,
  which are in as borderline.
- **Animals:** All Creatures Great and Small, "Barks and Bites" and "The Bull with the Bowler Hat"
  (1988, insemination of cattle); Miami Vice, "The Cows of October" (1988, cattle sperm).
- **Not fiction:** Gay Life (1981 episode on lesbian mothers), Make Me a Child (Soviet, 1988).
- **Sketches and stand-up:** Saturday Live (UK), a "Surrogate mother" sketch (1985) and a routine on
  test-tube babies (1987).
- **Radio:** CBS Radio Mystery Theater.
- **The title misleads:** Trapper John, M.D. "The Surrogate", T.J. Hooker "The Surrogate".
- **From 1990 on:** Barriga de Aluguel, Twin Peaks, The Handmaid's Tale.

## Leads not resolved

- *Tomorrow's Child* (Australia, live TV play, 1957, tt3359708): a comedy set in a future police
  state, from a play by John Coates (1947). The title suggests the subject, but no plot was found.
- A Kannada horror film with Suhasini and Jai Jagadish that involves a laboratory conception,
  described in an article of theladiesfinger.com. The site did not answer and the title is unknown.
- Pink Flamingos (1972): women made pregnant for a baby ring. Chinese Wikipedia mentions artificial
  insemination; the English page does not.
- The Man from U.N.C.L.E. "The Test Tube Killer Affair" (1967): supermen "bred" by the enemy, method not stated.
- Episodes known only by title, on infertility: King of Kensington "Fertility for Two" (1976), Having
  Babies / Julie Farr, M.D. "Sterile Wife" (1978), The Love Boat "The Babymakers" (1984).
- Finder of Lost Loves "Surrogates" (1985), Marcus Welby "The Fruitfulness of Mrs. Steffie Rhodes",
  St. Elsewhere "The Boom Boom Womb" (1986): no evidence of the subject was found.
- Later episodes of Dynasty (season 8) and Falcon Crest (season 5) continue the surrogacy stories and
  were not recorded one by one.

## What remains uncovered

- **Silent era to 1949.** Only the Alraune films and Test Tube Babies. Period words (such as
  "eutelegenesis" or "ghost father") were not searched in newspapers or trade papers.
- **Newspaper archives, national film archives and theses** were hardly used: they were reached only
  through web searches. filmportal.de did not answer, a Würzburg dissertation could not be
  downloaded, and nordicwomeninfilm returned only its front page.
- **Refused automated reading:** imdb.com, filmaffinity, unifrance, davinotti. Other sources were used instead.
- **Television outside the United States**, above all France, Germany, Italy, Latin America, Japan and
  Eastern Europe, where no episode guide with summaries was found. This is probably the largest gap.
- **Daily serials** (American soaps, British serials, telenovelas): storylines are poorly documented,
  and those recorded came from pages about characters.
- **Indian regional cinema, Turkey, Egypt, Iran, Hong Kong, Taiwan, Korea**: Wikipedia synopses are
  short or missing, so the absence of works there means little.
- **Erotic and pornographic films**: only what titles and TMDB keywords show.
