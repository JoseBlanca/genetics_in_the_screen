You are a researcher of film and television history. Work in /Users/jose/analyses/film_and_genetics.

Find fiction works (cinema films, TV films, series, single episodes, filmed plays) RELEASED BEFORE 1990, from any country, in which assisted reproduction is part of the story: artificial insemination, sperm or egg donation, in vitro fertilisation, embryo transfer or freezing, surrogacy by medical means, artificial wombs and gestation outside the body, infertility clinics and their doctors.

Search every period from the silent era to 1989, every tone (comedy, family drama, melodrama, erotic film, medical series, soap opera, science fiction, horror) and every country with the same effort. Do not favour any kind of story. Do not judge or describe how the technique is portrayed.

Where to look: national film archives and catalogues, film encyclopedias, newspaper archives, academic articles and theses on the history of artificial insemination, IVF and surrogacy in film and TV, television episode guides of medical, legal and family series, and Wikipedia in many languages (search in German, French, Italian, Spanish, Portuguese, Japanese, Swedish, Danish, Polish, Czech, Russian, Hindi, Turkish and others with the words of each period, such as "test-tube baby", "künstliche Befruchtung", "fecondazione artificiale", "insémination artificielle", "人工授精").

Work independently: under runs/medical/ open only your own folder, runs/medical/early_search/. Do not open works/, docs/, runs/codification/ or results/.

For each work write: IMDb id, title, original title, year, type, series and episode, country, technique, whether it drives the story / is a secondary strand / is only mentioned / is unclear, one or two plain sentences on what happens, the sources you actually read (URLs), the search that led to it, and your certainty. Check each IMDb id against cache/imdb/title.basics.tsv.gz (read only). Never invent an id, plot or source: write "unknown". No null values.

Output in runs/medical/early_search/: found.json (a list of records) and report.md (counts by period and country; the searches made, including those that gave nothing; what remains uncovered). Save found.json as you go, not only at the end. Stop when several searches in a row, in different languages, bring nothing new.

Rules: download pages only with code/webget.py (read its docstring), and use WebSearch to search. If a site refuses automated reading, use another source. Never send personal or project details to outside services. Run Python with `uv run`. Write only in your folder. Do not commit, stage or delete anything, and do not start other agents.
