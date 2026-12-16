# Proposed methodology: tags, story slots, clustering and typical stories

Status: **proposal**, not yet implemented. To be started after the evaluation of all titles is finished.

This document describes how we plan to go beyond rating each title individually, towards comparing titles and describing the recurring stories that cinema and TV tell about genetics. It builds on the pipeline that already exists:

- **Dossiers** (`works/dossiers/<imdb_id>.md`): a detailed, source-grounded account of each title (synopsis, people involved with genetics, genetic elements, non-genetic science, framing, uncertainties), written by a local model from cached Wikipedia, Fandom and review pages (`code/fetch_sources.py`, `code/build_dossier.py`).
- **Evaluation** (`docs/agent_docs/evaluate_titles.md`): portrayal, outcome, intent, affiliation and genetics themes, rated independently by two models from different families, with an adjudicator for disagreements.

All steps below work from the dossiers, so they need no new downloads. Most can be done by local models (LM Studio), with Claude used for checks, adjudication and the final writing.

---

## 1. Tagging

### Two layers

| Layer | Content | Assigned by | Status |
|---|---|---|---|
| **Genetics themes** | the 22 keywords of the evaluation rubric (cloning, eugenics, genetic_engineering, nazi, mutants, …) | the evaluation: two raters plus adjudicator | planned (part of the evaluation) |
| **General tags** | genre, content, audience and format; used for browsing and as descriptors of clusters | Wikidata plus local model | this proposal |

### General tags

- **Genre**: science fiction, horror, comedy, drama, thriller, action, animation, documentary, superhero, family, … Taken mainly from Wikidata's genre property (P136), which is already cached, and mapped to our short list. No model is needed except for titles that Wikidata does not cover.
- **Content**: what is in the story, e.g. dinosaurs, sharks, apes, insects, zombies, aliens, human clones, super-soldiers, viruses, twins, … Assigned by the local model from the dossier.
- **Audience and format**: children or family, anime, silent film, short film, miniseries, …

### Rules

- **Fixed vocabulary.** The model chooses only from the list and may propose new tags in a separate field. Proposals are reviewed before they are added to the vocabulary. This avoids near-duplicates such as dinosaur, dinosaurs and dino.
- **Spot-check.** Claude reviews the local tags of a random 10% of titles. If errors are systematic, fix the instructions and re-run.
- **Provenance**, as for every other field: origin (`ai`, `curator`, or `wikidata`) and review status.

---

## 2. Story slots: creating the codebook

The slots are a fixed set of questions asked of every story. Each answer comes from a fixed vocabulary of values. Together they encode a story in a form that can be counted, compared and clustered. They are built like a codebook in qualitative content analysis: theory proposes the questions, the data proposes the answers, and a reliability test decides what survives.

### 2.1 Choosing the questions (top-down)

- **Narrative structure**: protagonist, antagonist, central conflict, turning point, resolution.
- **The genetics**:
  - who does it and why;
  - what is made or changed;
  - what goes wrong, and who pays the price;
  - what happens to the scientist, and to the creation;
  - the implied moral.
- **The literature on fictional scientists**:
  - Roslynn Haynes, *From Faust to Strangelove* (1994): a typology of recurring scientist stereotypes. This is a candidate source of values for a "scientist archetype" slot.
  - David A. Kirby, *Lab Coats in Hollywood* (2011): how films use science and scientists.

A slot proposed by the curator during the evaluation:

- **Why do things go wrong?** The recurring causes of bad outcomes:
  - **power and abuse**: the science is co-opted by corporations, armies or states;
  - **hubris**: tampering with biological systems that are not understood, "violating the natural order", "playing God";
  - **malice**: the science is used deliberately to harm;
  - **accident**: an escape or an error;
  - **nothing goes wrong**.

  The evaluation's affiliation data already supports the first cause: corporate, military and criminal practitioners are mostly villains, while academic ones are more often heroes. The slot would also show whether the dominant cause has changed over the decades.

The first draft should have about 12–15 slots. Slots that overlap with the evaluation (intent, outcome, affiliation) reuse the evaluation's values; they are not coded again.

### 2.2 Finding the answers (bottom-up, open coding)

1. Select a **diverse sample of about 40 dossiers**: different eras, genres, films and episodes, and documentaries.
2. A model answers each slot question in a **short free phrase**, e.g. "What goes wrong?" → "the dinosaurs escape when the power fails".
3. The free answers are **grouped into 4–8 values per slot**, each with a definition, plus `other`. For example, "what goes wrong" might become: creation escapes or rebels / creation suffers / unforeseen side effects / misuse by others / exposure / nothing goes wrong.
4. **The curator reviews the categories.** Which distinctions matter is a methodological decision.

### 2.3 Writing the codebook

For each slot, the codebook gives the question, the values with their definitions, rules for edge cases, and invented examples. It uses the same format as the evaluation rubric. It will be stored in `runs/archive/story_codebook.md`.

### 2.4 Reliability test and revision

- Two different coders, Claude and the local model, code the **same ~30 titles** independently.
- We compute **Cohen's κ per slot** (`code/eval_agreement.py` can be adapted for this).
- Slots with good agreement stay. Slots with poor agreement get sharper definitions or merged values, or are dropped: a slot that cannot be coded reliably only adds noise to the clustering.

### 2.5 Full extraction

- The local model codes all titles from their dossiers.
- **Monitoring**: if more than ~10% of the answers for a slot are `other`, the vocabulary is missing something. Add a value and re-code that slot.
- Titles whose slots are mostly "not stated" (thin sources) are flagged as **incomplete**.

### 2.6 Story beats

Story beats are an ordered sequence of plot functions per title, built the same way as the slots:

1. List each film's key events in free text.
2. Normalise them into a vocabulary of about 20–30 story functions, e.g. creation / warning ignored / creation escapes / creator punished / creation accepted.
3. Code each title as an ordered sequence of these functions.

This follows the idea of Vladimir Propp's *Morphology of the Folktale* (1928): many stories are built from a small set of recurring functions in a typical order.

---

## 3. Clustering

### 3.1 What to cluster on

| Features | Groups titles that… | Role |
|---|---|---|
| Story slots | tell the same kind of story | **used for clustering** |
| Story beats | share a plot structure | **used for clustering** |
| Genetics themes and general tags | are about the same topic | **not used for clustering**: they describe the clusters instead |
| Text embeddings of the dossiers (local nomic-embed model) | are similar overall | cross-check only |

Themes and tags are kept out of the clustering on purpose. If they were included, the clusters would mostly reproduce the tags. Kept out, they become a finding: for example, "story type 2 is strongly enriched in cloning and in military affiliation".

### 3.2 Distances

- **Slots** are categorical, so we use Gower or Hamming distance (the share of slots that differ).
- **Beat sequences** are compared by alignment: Needleman–Wunsch with a substitution matrix that encodes how similar two beats are (e.g. "creator dies" ≈ "creator is ruined"). The alignment score is converted into a distance.
- The two are **combined** into one distance matrix with chosen weights. We will check how much the result depends on the weights.

### 3.3 Algorithm and number of clusters

- **k-medoids (PAM)** on the distance matrix. Each cluster's centre is a real title, its **medoid**: the most typical title of that kind of story.
- **Hierarchical clustering** (average linkage), with a dendrogram as a complementary view.
- **Choosing k**: silhouette scores, balanced against readability. A few clear story types are better than many fuzzy ones.

### 3.4 Stability

We will resample titles (bootstrap), recluster, and record how often each pair of titles stays in the same cluster, analogous to bootstrap support for clades. Only stable clusters are reported.

### 3.5 Describing clusters

- **Enrichment tests**: Fisher's exact test of each slot value, theme and tag in a cluster against the rest of the titles, with multiple-testing correction, as in a GO enrichment. Example: "Cluster 3: corporate scientist (82% vs 31% overall), creation escapes (90%), military customer (45%)."
- **The medoid** and two or three other representative titles.

### 3.6 Visualisation

A 2D map of all titles, coloured by cluster. It can be built with multiple correspondence analysis (MCA, the categorical analogue of PCA) on the slots, or with principal coordinates (PCoA) on the combined distance matrix. On the website it would be interactive: hover over a point to see the title.

### 3.7 Pitfalls

- **Franchises and series.** The six *Enterprise* episodes or the *Jurassic* films would cluster together trivially and inflate their pattern. Weight each franchise as one unit, or keep one representative per franchise; run it both ways and compare.
- **Thin titles.** Titles flagged as incomplete look artificially similar because they share "not stated" values. Exclude them from the clustering.
- **Global and within-tag clustering.** Both are useful:
  - clustering all titles gives the main story types of genetics on screen;
  - clustering within a tag gives each tag's typical stories (see section 4).

---

## 4. Consensus and aggregation: the "typical story"

**Goal**: for a group of titles (a tag, or a cluster within a tag), describe its typical story, e.g. *"the typical cloning film: …"*, the way one can describe the typical buddy-cop film. The description must be grounded in our corpus, not in a model's general clichés.

### Why the naive approach is not enough

We could give a model all the dossiers of a tag and ask it for "the typical story". The result would be fluent, but there would be no way to tell whether it reflects our corpus or the model's training. It could not be checked or quantified.

### Method

1. **Cluster first.** A tag usually contains several distinct story types. Cloning, for example, includes:
   - the Frankenstein type: the creation rebels;
   - the identity type: the clone discovers what it is;
   - the dystopia type: clones bred for organs.

   Averaging across them gives a story nobody filmed, like the consensus of two unrelated protein families. So: one typical story per cluster, reported with its size, e.g. "3 recurring plots among cloning films".
2. **Slot profile.** For each cluster, compute the frequency of every slot value. The typical story uses the most frequent value of each slot, together with how typical that value is: "in 68% of these films the clone discovers what it is; in 55% the creator dies or is ruined".
3. **Consensus beat sequence.** Align the cluster's beat sequences (multiple alignment) and take the consensus:
   - **conserved** positions are the core of the story;
   - **variable** positions are optional episodes.

   This can be shown as a sequence-logo-style chart. In computational narratology this is known as a narrative schema (cf. Chambers & Jurafsky's work on narrative event chains).
4. **Writing.** A model writes the typical story as a short paragraph. It may use only slot values and beats above a frequency threshold (e.g. present in ≥ 50% of the cluster), and it must state the proportions.
5. **Anchoring.** The paragraph is shown together with the cluster's **medoid**, "the most typical film", and a few counter-examples. This lets readers, and us, check that the consensus makes sense.

### Possible website section

"The typical genetics film": for each tag, its recurring story types, each with a typical-story paragraph, the key proportions, the beat logo, the most typical film, and links to all titles in the cluster.

---

## 5. Order of work

1. Finish the evaluation of all titles (in progress).
2. General tags: Wikidata genre mapping, then local-model content tags, then a 10% spot-check.
3. Draft the slot list (section 2.1), for the curator to review.
4. Open coding on ~40 dossiers, then the categories, then curator review, then the codebook.
5. Reliability test (κ per slot), then revision.
6. Full extraction of slots and beats by the local model.
7. Clustering, stability analysis and enrichment.
8. Typical stories, then the website sections (cluster map, typical stories).

Steps 2 and 6–8 are cheap: they use local models and plain Python. Steps 3–5 are where the curator's judgement matters most.
