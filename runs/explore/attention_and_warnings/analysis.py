"""Books, screen topics and screen warnings: every table of this exploration (see README.md).

Reads the v1 snapshot (inputs/), mapping.csv, human_cloning.csv, words_alternative.csv, imdb_fiction_by_year.csv.
Run (about 10 s): uv run runs/explore/attention_and_warnings/analysis.py
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "code/analysis"))
import fear_wheel as F  # noqa: E402
import storyline_portrayal as S  # noqa: E402
import themes_over_time as T  # noqa: E402
import topics_books_films as B  # noqa: E402

V1, OUT = ROOT / "results/why_they_fear_us/v1", Path(__file__).parent
IN = V1 / "inputs"
SEED, DRAWS = 20261228, 2000
FINE = ["before 1960", "1960s", *(f"{y}-{(y + 4) % 100:02d}" for y in range(1970, 2020, 5)), "2020 on"]
FIVES = FINE[2:]  # the eleven periods of five years: the only ones the correlations use
BROAD = ["before 1980", "1980-99", "2000-09", "2010 on"]
# topic: (Ngram topic of v1, catalogue tag, coded tag). `human_cloning` is not a tag: see human_cloning.csv.
TOPICS = {
    "Genetic engineering": ("Genetic engineering", "genetic_engineering", "genetic_engineering"),
    "Genetic testing": ("Genetic testing", "genetic_testing", "predictive_testing"),
    "Human cloning": ("Cloning people", "human_cloning", "human_cloning"),
    "Eugenics": ("Eugenics", "eugenics", "eugenics"),
    "Germ weapons": ("Germ weapons", "bioweapon", "bioweapon"),
    "GM food and crops": ("GM food and crops", "gmo", "gmo"),
    "Radiation and mutants": ("Radiation and mutants", "mutants", "mutants"),
    "Test-tube babies": ("Test-tube babies", "donor_conception", "donor_conception"),
}
PRIORITY = list(TOPICS)[:4]


def read(path):
    return pd.read_csv(path, dtype=str, keep_default_na=False)


def write(table, name):
    table.to_csv(OUT / name, index=False, lineterminator="\n", float_format="%.5f")


def broad(year):
    return BROAD[0] if year < 1980 else BROAD[1] if year < 2000 else BROAD[2] if year < 2010 else BROAD[3]


def wilson(k, n):
    """95% Wilson interval of k of n: what so few works can say, if they were a simple random sample."""
    if n == 0:
        return np.nan, np.nan
    z, p = 1.959964, k / n
    mid, half = (p + z * z / (2 * n)) / (1 + z * z / n), z / (1 + z * z / n) * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, mid - half), min(1.0, mid + half)


# ---- the screen: catalogue ----
human = read(OUT / "human_cloning.csv").set_index("imdb_id").clones
population = T.read_population(IN / "population.csv")
entries, _ = T.select_in_scope(population)


def add_human(imdb_id, tags):
    return (*tags, "human_cloning") if "cloning" in tags and human[imdb_id] == "people" else tags


entries = entries.assign(themes=[add_human(i, t) for i, t in zip(entries.imdb_id, entries.themes)])
catalogue = T.make_works(entries)
catalogue = catalogue.assign(period=catalogue.year.map(B.get_film_period))

# ---- the screen: coded works (rated, as in the fears analysis) ----
C = IN / "codings"
rated = S.make_storylines(S.read_works(C / "works.csv"), S.read_units(C / "units.csv"))
warnings, _ = F.select_rated(F.read_warnings(C / "warnings.csv"), rated)
raw = read(C / "warnings.csv")[["imdb_id", "unit", "warning", "stance", "weight", "acts"]]
raw = raw[raw.imdb_id.isin(set(rated[rated.portrayal != "not_rated"].imdb_id))]
assert len(raw) == len(warnings), "the same warnings as the fears analysis"
held = raw[raw.stance != "rejected"]  # as in the fears analysis: endorsed and open
info = read(C / "works.csv")
info = info[info.track == "full"]
actions, patients, people = read(C / "actions.csv"), read(C / "patients.csv"), read(C / "participants.csv")
split = lambda text: set(text.split("|"))  # noqa: E731
is_human = {(p.imdb_id, p.id) for p in people.itertuples() if "human" in split(p.kind)}
is_clone = {(p.imdb_id, p.id) for p in people.itertuples() if "cloned" in split(p.origin) or "clone" in split(p.genetic_status)}
is_many = {(p.imdb_id, p.id) for p in people.itertuples() if p.collectivity in {"population", "organisation"}}
on = {}
for p in patients.itertuples():
    on.setdefault((p.imdb_id, p.order), set()).add((p.imdb_id, p.patient))
NOT_PREDICTIVE = {"identity", "ancestry", "kinship", "whole_genome", "origin", "none", "not_stated"}  # derive_tags.py


def topics_of_act(a):
    """The topics an act belongs to, by the rules of code/codification/derive_tags.py for the coded tags."""
    how, patients_of = split(a.technique), on.get((a.imdb_id, a.order), set())
    persons, found = patients_of & is_human, set()
    if "engineering" in how:
        found.add("genetic_engineering")
    if ("molecular_test" in how and split(a.trait) - NOT_PREDICTIVE) or (
        "selection" in how and how & {"molecular_test", "assisted_reproduction"}
    ):
        found.add("predictive_testing")
    if "cloning" in how and persons & is_clone:
        found.add("human_cloning")
    if persons and (
        "shape_heredity" in split(a.purpose)
        or (a.act == "prevent" and (a.by_heredity == "yes" or "selection" in how))
        or ("selection" in how and persons & is_many)
    ):
        found.add("eugenics")
    return found


act_topics = {(a.imdb_id, a.order): topics_of_act(a) for a in actions.itertuples()}
clones_people = {i for (i, _), t in act_topics.items() if "human_cloning" in t} | {i for i, _ in is_human & is_clone}
tags = read(C / "tags.csv")
tags = tags[tags.value == "yes"].groupby("imdb_id").tag.agg(set)
themes_of = entries.set_index("imdb_id").themes
in_scope = set(themes_of.index)
rows = []
for w in info.itertuples():
    mine = set(tags.get(w.imdb_id, set()))
    if "cloning" in mine and w.imdb_id in clones_people:
        mine.add("human_cloning")
    notes = held[held.imdb_id == w.imdb_id]
    # Tied: a warning that has, among its acts, one of the topic, in a work with the topic's tag (the rules alone
    # also find acts too minor for the tag).
    linked_codes = {(r.warning, t) for r in notes.itertuples() for a in split(r.acts) for t in act_topics.get((w.imdb_id, a), set()) & mine}
    linked = {t for _, t in linked_codes}
    rows.append({
        "imdb_id": w.imdb_id, "title": w.title, "year": int(w.year), "type": w.type, "tags": mine,
        "catalogue_tags": set(themes_of.get(w.imdb_id, ())), "boosted": bool(split(w.groups) & {"eugenics", "nature_nurture"}),
        "in_scope": w.imdb_id in in_scope,
        "held": set(notes.warning), "endorsed": set(notes[notes.stance == "endorsed"].warning),
        "central": set(notes[notes.weight == "central"].warning), "linked": linked, "linked_codes": linked_codes,
    })
coded = pd.DataFrame(rows)
coded = coded.assign(period=coded.year.map(B.get_film_period), broad=coded.year.map(broad))
assert len(coded) == rated[rated.portrayal != "not_rated"].imdb_id.nunique()

# Weights: the draws took eugenics and nature-nurture entries and early years more often. Each coded work stands
# for the catalogue entries of its broad period and draw group (coded entries out of the scope get weight 0).
entry = entries.assign(broad=entries.year.map(broad), boosted=[bool(set(g) & {"eugenics", "nature_nurture"}) for g in entries.groups])
target = entry.groupby(["broad", "boosted"]).size()
have = coded[coded.in_scope].groupby(["broad", "boosted"]).size()
assert set(target.index) == set(have.index), "a cell of the catalogue without coded works"
coded["weight"] = [target[b, g] / have[b, g] if s else 0.0 for b, g, s in zip(coded.broad, coded.boosted, coded.in_scope)]

mapping = pd.read_csv(OUT / "mapping.csv", dtype=str, keep_default_na=False)
direct = {t: set(mapping[(mapping.topic == t) & (mapping.relation == "direct")].code) for t in TOPICS}
wide = {t: set(mapping[(mapping.topic == t) & mapping.relation.isin(["direct", "thematic"])].code) for t in TOPICS}

# ---- the books ----
shares = B.read_shares(IN / "ngram.csv")
base = shares.groupby(["topic", "corpus", "year"]).per_million_words.sum()
other = pd.read_csv(OUT / "words_alternative.csv", keep_default_na=False)
other_by_year = other.groupby(["topic", "vocabulary", "corpus", "year"]).per_million_words.sum()
CORPORA = {"en-US": "US books", "en-fiction": "fiction books"}


def by_period(series, periods=B.get_film_period):
    """The median year of each period (of `before 1960`, all its years from 1900)."""
    return series.groupby(series.index.map(periods)).median()


books = {(t, "v1", c): by_period(base[TOPICS[t][0], c]) for t in TOPICS for c in CORPORA}
books |= {(t, v, c): by_period(other_by_year[t, v, c]) for t, v, c in other_by_year.index.droplevel("year").unique()}
imdb = pd.read_csv(OUT / "imdb_fiction_by_year.csv").set_index("year").sum(axis=1)
imdb_n = imdb[imdb.index <= 2026].groupby(lambda y: B.get_film_period(y)).sum()

# ---- counting ----


def has_topic(t, frame, column="tags"):
    tag = TOPICS[t][1 if column in {"themes", "catalogue_tags"} else 2]
    return np.array([tag in x for x in frame[column]], dtype=bool)


def warns(frame, codes, column="held"):
    return np.array([bool(x & codes) for x in frame[column]], dtype=bool)


def count(topic, period, measure, k, n, weighted=np.nan):
    lo, hi = wilson(k, n)
    return {"topic": topic, "period": period, "measure": measure, "n": int(k), "of": int(n),
            "share": k / n if n else np.nan, "low": lo, "high": hi, "weighted_share": weighted}


def share_w(mask, weight, within=None):
    within = np.ones(len(mask), bool) if within is None else within
    total = weight[within].sum()
    return weight[mask & within].sum() / total if total else np.nan


def make_counts(periods, column):
    out = []
    for t in TOPICS:
        for p in periods:
            cat = catalogue[(catalogue.period if column == "period" else catalogue.year.map(broad)) == p]
            out.append(count(t, p, "C catalogue works with the topic", has_topic(t, cat, "themes").sum(), len(cat)))
            w = coded[coded[column] == p]
            topic, weight = has_topic(t, w), w.weight.to_numpy()
            out.append(count(t, p, "C2 coded works with the topic", topic.sum(), len(w), share_w(topic, weight)))
            for name, codes in (("direct", direct[t]), ("direct or thematic", wide[t])):
                if codes:
                    k = warns(w, codes)
                    out.append(count(t, p, f"D coded works with a {name} warning", k.sum(), len(w), share_w(k, weight)))
                    out.append(count(t, p, f"E topic works with a {name} warning", (k & topic).sum(), topic.sum(), share_w(k, weight, topic)))
            if direct[t]:
                for name, col in (("endorsed", "endorsed"), ("central", "central")):
                    k = warns(w, direct[t], col)
                    out.append(count(t, p, f"D coded works with a direct warning, {name} only", k.sum(), len(w), share_w(k, weight)))
                    out.append(count(t, p, f"E topic works with a direct warning, {name} only", (k & topic).sum(), topic.sum(), share_w(k, weight, topic)))
            if t in PRIORITY:
                k = np.array([TOPICS[t][2] in x for x in w.linked], dtype=bool)
                out.append(count(t, p, "D coded works with any warning tied to an act of the topic", k.sum(), len(w), share_w(k, weight)))
                out.append(count(t, p, "E topic works with any warning tied to an act of the topic", (k & topic).sum(), topic.sum(), share_w(k, weight, topic)))
    return pd.DataFrame(out)


fine, wide_periods = make_counts(FINE, "period"), make_counts(BROAD, "broad")
write(fine, "screen_by_period.csv")
write(wide_periods, "screen_by_broad_period.csv")
write(pd.DataFrame([{"topic": t, "vocabulary": v, "corpus": CORPORA[c], "period": p, "per_million_words": x[p], "of_peak": x[p] / x[FINE].max()}
                    for (t, v, c), x in books.items() for p in FINE]), "books_by_period.csv")
write(pd.DataFrame([{"topic": t, "period": p, "n_works": int(k := has_topic(t, g, "themes").sum()), "imdb_fiction_titles": int(imdb_n[p]),
                     "per_10000_titles": 1e4 * k / imdb_n[p]} for t in TOPICS for p in FINE for g in [catalogue[catalogue.period == p]]]),
      "screen_per_imdb_titles.csv")

# ---- trajectories: correlations over the eleven five-year periods ----


def spearman(a, b):
    return pd.Series(np.asarray(a, float)).corr(pd.Series(np.asarray(b, float)), method="spearman")


def screen_line(t, measure, table=fine, value="share"):
    x = table[(table.topic == t) & (table.measure == measure)].set_index("period")[value]
    return x.reindex(FIVES)


def screen_draws(t, measure, rng):
    """Shares redrawn from the counts: how far the few works alone move a line."""
    x = fine[(fine.topic == t) & (fine.measure == measure)].set_index("period").reindex(FIVES)
    n = x["of"].to_numpy(int)
    return rng.binomial(n, np.nan_to_num(x.share.to_numpy()), size=(DRAWS, len(n))) / np.where(n, n, np.nan)


def rank_corr(book, draws):
    keep = ~np.isnan(draws).any(axis=0)
    r = pd.DataFrame(draws[:, keep]).rank(axis=1).to_numpy()
    b = pd.Series(np.asarray(book, float)[keep]).rank().to_numpy()
    r, b = r - r.mean(axis=1, keepdims=True), b - b.mean()
    with np.errstate(invalid="ignore", divide="ignore"):
        return (r @ b) / np.sqrt((r**2).sum(axis=1) * (b**2).sum())


rng = np.random.default_rng(SEED)
time = np.arange(len(FIVES), dtype=float)
detrend = lambda x: np.asarray(x, float) - np.polyval(np.polyfit(time, np.asarray(x, float), 1), time)  # noqa: E731
MEASURES = ["C catalogue works with the topic", "C2 coded works with the topic", "D coded works with a direct warning",
            "D coded works with any warning tied to an act of the topic", "E topic works with a direct warning",
            "E topic works with any warning tied to an act of the topic"]
rows = []
for (t, v, c), book in books.items():
    for m in MEASURES:
        line = screen_line(t, m)
        ok = line.notna().to_numpy()
        if line.isna().all() or ok.sum() < 8:  # too few periods with a denominator
            continue
        b = book[FIVES]
        d = rank_corr(b, screen_draws(t, m, rng))
        full = bool(ok.all())
        rows.append({
            "topic": t, "vocabulary": v, "corpus": CORPORA[c], "screen_measure": m, "n_periods": int(ok.sum()),
            "works_counted": int(fine[(fine.topic == t) & (fine.measure == m) & fine.period.isin(FIVES)].n.sum()),
            "spearman_levels": spearman(b[ok], line[ok]), "low_from_few_works": np.nanpercentile(d, 2.5), "high_from_few_works": np.nanpercentile(d, 97.5),
            "spearman_changes": spearman(np.diff(b), np.diff(line)) if full else np.nan,
            "spearman_detrended": spearman(detrend(b), detrend(line)) if full else np.nan,
            "book_with_time": spearman(b[ok], time[ok]), "screen_with_time": spearman(line[ok], time[ok]),
            "book_lag1_autocorrelation": pd.Series(b.to_numpy()).autocorr(1),
            "spearman_weighted": spearman(b[ok], w[ok]) if (w := screen_line(t, m, value="weighted_share")).notna().any() else np.nan,
        })
corr = pd.DataFrame(rows)
write(corr, "correlations.csv")

# Does a topic's book line fit its own screen line better than the other topics' lines?
rows = []
for m in MEASURES[:4]:
    for c in CORPORA:
        for kind, f in (("levels", lambda x: x), ("changes", np.diff)):
            for bt in PRIORITY:
                for st in PRIORITY:
                    rows.append({"screen_measure": m, "corpus": CORPORA[c], "kind": kind, "book_topic": bt, "screen_topic": st, "own": bt == st,
                                 "spearman": spearman(f(books[bt, "v1", c][FIVES].to_numpy()), f(screen_line(st, m).to_numpy()))})
# (With the IMDb denominator too.)
rate = pd.read_csv(OUT / "screen_per_imdb_titles.csv").set_index(["topic", "period"]).per_10000_titles
for c in CORPORA:
    for kind, f in (("levels", lambda x: x), ("changes", np.diff)):
        rows += [{"screen_measure": "works per 10,000 IMDb fiction titles", "corpus": CORPORA[c], "kind": kind, "book_topic": bt, "screen_topic": st, "own": bt == st,
                  "spearman": spearman(f(books[bt, "v1", c][FIVES].to_numpy()), f(rate[st].reindex(FIVES).to_numpy()))} for bt in PRIORITY for st in PRIORITY]
write(pd.DataFrame(rows), "own_and_other_topics.csv")

# Lags, all of them, catalogue only (the coded works are too few). Positive: the screen comes after the books.
rows = []
for t in PRIORITY:
    line = screen_line(t, MEASURES[0]).to_numpy()
    for c in CORPORA:
        book = books[t, "v1", c][FIVES].to_numpy()
        for kind, x, y in (("levels", book, line), ("changes", np.diff(book), np.diff(line)), ("detrended", detrend(book), detrend(line))):
            for lag in range(-2, 3):
                a, b = (x[: len(x) - lag], y[lag:]) if lag >= 0 else (x[-lag:], y[:lag])
                rows.append({"topic": t, "corpus": CORPORA[c], "kind": kind, "screen_after_books_by_periods": lag, "n_periods": len(a), "spearman": spearman(a, b)})
write(pd.DataFrame(rows), "lags.csv")

# When each line first reaches half of its peak, and peaks, among the five-year periods.
rows = []
for t in PRIORITY:
    lines = {CORPORA[c]: books[t, "v1", c][FIVES] for c in CORPORA} | {m: screen_line(t, m) for m in MEASURES[:4]}
    for name, x in lines.items():
        rows.append({"topic": t, "line": name, "first_half_of_peak": x[x >= x.max() / 2].index[0], "peak": x.idxmax(), "value_at_peak": x.max()})
write(pd.DataFrame(rows), "timing.csv")

# The same comparison with the other denominator (IMDb's fiction output, not our genetics works) and with the
# five-year periods started one to four years later (1971-75, 1972-76...), whole periods only.
rows = []
for t in PRIORITY:
    for c in CORPORA:
        b, x = books[t, "v1", c][FIVES], rate[t].reindex(FIVES)
        rows.append({"topic": t, "corpus": CORPORA[c], "variant": "works per 10,000 IMDb fiction titles", "n_periods": len(FIVES),
                     "spearman_levels": spearman(b, x), "spearman_changes": spearman(np.diff(b), np.diff(x)), "spearman_detrended": spearman(detrend(b), detrend(x))})
        for start in range(5):
            bins = lambda y, s=start: (y - 1970 - s) // 5  # noqa: E731
            inside = catalogue[(catalogue.year >= 1970 + start) & (catalogue.year <= 2022)]
            x = pd.Series(has_topic(t, inside, "themes"), index=inside.year).groupby(bins).mean()
            yearly = base[TOPICS[t][0], c]
            b = yearly[yearly.index >= 1970 + start].groupby(bins).median()
            n = pd.Series(1, index=range(1970 + start, 2023)).groupby(bins).size()
            keep = n[n == 5].index
            b, x, along = b[keep].to_numpy(), x[keep].to_numpy(), np.arange(len(keep), dtype=float)
            res = lambda v, a=along: v - np.polyval(np.polyfit(a, v, 1), a)  # noqa: E731
            rows.append({"topic": t, "corpus": CORPORA[c], "variant": f"periods from {1970 + start}", "n_periods": len(keep), "spearman_levels": spearman(b, x),
                         "spearman_changes": spearman(np.diff(b), np.diff(x)), "spearman_detrended": spearman(res(b), res(x))})
write(pd.DataFrame(rows), "correlation_variants.csv")

# ---- more stories, or more warning? ----
rows = []
for t in PRIORITY:
    for name in ("direct", "tied"):
        for first, last in (("1980-99", "2010 on"), ("before 1980", "2010 on")):
            cell = []
            for p in (first, last):
                w = coded[coded.broad == p]
                k = warns(w, direct[t]) if name == "direct" else np.array([TOPICS[t][2] in x for x in w.linked], dtype=bool)
                topic = has_topic(t, w)
                cell.append((topic.mean(), (k & topic).sum() / max(topic.sum(), 1), (k & topic).mean(), topic.sum()))
            (a, pa, ja, na), (b, pb, jb, nb) = cell
            rows.append({"topic": t, "warning": name, "from": first, "to": last, "topic_works_from": na, "topic_works_to": nb,
                         "joint_share_from": ja, "joint_share_to": jb, "change": jb - ja,
                         "from_more_topic_works": (b - a) * (pa + pb) / 2, "from_more_warning_per_topic_work": (pb - pa) * (a + b) / 2})
write(pd.DataFrame(rows), "decomposition.csv")

# ---- how far each warning belongs to its topic, and which warnings are tied to it ----
rows = []
for t in TOPICS:
    topic = has_topic(t, coded)
    for code in sorted(wide[t]):
        k = warns(coded, {code})
        rows.append({"topic": t, "warning": code, "relation": "direct" if code in direct[t] else "thematic", "works_with_warning": k.sum(),
                     "of_them_with_topic": (k & topic).sum(), "topic_works": topic.sum(), "share_in_topic_works": (k & topic).sum() / topic.sum(),
                     "share_in_other_works": (k & ~topic).sum() / (~topic).sum(),
                     "tied_to_act_of_topic": sum((code, TOPICS[t][2]) in x for x in coded.linked_codes) if t in PRIORITY else np.nan})
write(pd.DataFrame(rows), "warning_specificity.csv")
rows = [{"topic": t, "warning": c, "works": sum((c, TOPICS[t][2]) in x for x in coded.linked_codes), "topic_works": int(has_topic(t, coded).sum())}
        for t in PRIORITY for c in sorted({c for x in coded.linked_codes for c, tt in x if tt == TOPICS[t][2]})]
write(pd.DataFrame(rows).sort_values(["topic", "works", "warning"], ascending=[True, False, True]), "tied_warnings.csv")

# ---- catalogue against coded works ----
# Works named in the coder sheets or the theory documents, and the first trial's, were kept out of every draw.
excluded = {}
for path in sorted((IN / "draws").glob("*.json")):
    excluded |= json.loads(path.read_text(encoding="utf-8"))["excluded"]
kept_out = entries.imdb_id.isin({i for i, why in excluded.items() if why.startswith(("named in", "trial work"))}).to_numpy()
rows = []
drawn = coded[coded.in_scope]
for t in TOPICS:
    a, b, own = has_topic(t, entries, "themes"), has_topic(t, drawn, "catalogue_tags"), has_topic(t, drawn)
    wt = drawn.weight.to_numpy()
    rows.append({"topic": t, "entries_with_tag": a.sum(), "entries": len(entries), "with_tag_kept_out_of_draws": (a & kept_out).sum(), "kept_out_of_draws": kept_out.sum(), "catalogue_share": a.mean(), "coded_with_catalogue_tag": b.sum(), "coded": len(drawn),
                 "coded_share_catalogue_tag": b.mean(), "coded_share_catalogue_tag_weighted": share_w(b, wt), "coded_share_own_tag": own.mean(),
                 "coded_share_own_tag_weighted": share_w(own, wt), "both_tags": (b & own).sum(), "only_catalogue_tag": (b & ~own).sum(), "only_coded_tag": (~b & own).sum()})
write(pd.DataFrame(rows), "catalogue_and_coded.csv")

# ---- sensitivity of the conditional share: series, centrality ----
relevance = info.set_index("imdb_id").relevance
rows = []
for t in PRIORITY:
    for name, keep in (("all", np.ones(len(coded), bool)), ("films and episodes only", (coded.type != "series").to_numpy()),
                       ("genetics central in the scope check", (coded.imdb_id.map(relevance) == "central").to_numpy())):
        for p in BROAD:
            w = coded[keep & (coded.broad == p).to_numpy()]
            topic = has_topic(t, w)
            for measure, k in (("direct", warns(w, direct[t])), ("tied", np.array([TOPICS[t][2] in x for x in w.linked], dtype=bool))):
                rows.append(count(t, p, f"{name}: {measure}", (k & topic).sum(), topic.sum()))
write(pd.DataFrame(rows).drop(columns="weighted_share"), "conditional_sensitivity.csv")

# ---- cloning: any, people, not people ----
rows = []
for p in FINE:
    ids = entries[entries.imdb_id.map(human.get).notna()]
    g = catalogue[catalogue.period == p]
    any_, ppl = np.array(["cloning" in x for x in g.themes]), has_topic("Human cloning", g, "themes")
    rows.append({"period": p, "works": len(g), "cloning": any_.sum(), "cloning_people": ppl.sum(), "share_cloning": any_.mean(), "share_people": ppl.mean(),
                 "of_cloning_people": ppl.sum() / any_.sum() if any_.sum() else np.nan})
write(pd.DataFrame(rows), "cloning_people_or_not.csv")

# ---- checks against v1 ----
v1 = pd.read_csv(V1 / "books_and_films/topics_by_period.csv", keep_default_na=False)
for t in PRIORITY:
    old = v1[(v1.topic == TOPICS[t][0]) & (v1.line == "Films and series")].set_index("period").n_works.astype(int)
    tag = "cloning" if t == "Human cloning" else TOPICS[t][1]
    new = {p: sum(tag in x for x in catalogue[catalogue.period == p].themes) for p in FINE}
    assert all(old[p] == new[p] for p in FINE), t
fears = pd.read_csv(V1 / "fears/warning_counts.csv", keep_default_na=False).set_index("warning").n_storylines
mine = held.drop_duplicates(["imdb_id", "unit", "warning"]).warning.value_counts()
assert all(mine[c] == n for c, n in fears.items()), "warning counts differ from the fears analysis"
for t in PRIORITY:  # the act rules give back the coded tags
    acts = {i for (i, _), x in act_topics.items() if TOPICS[t][2] in x}
    own = set(coded[has_topic(t, coded)].imdb_id)
    print(f"{t}: tag {len(own)} works, act rules {len(acts & set(coded.imdb_id))}, both {len(own & acts)}")
print(f"catalogue {len(catalogue)} works, coded {len(coded)}; checks against v1 passed")
