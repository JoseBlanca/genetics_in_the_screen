#!/bin/zsh
# Set up batch 4's run after the curator approves the draw: the run folder, the double-coded marks and the
# inclusion probabilities, the dialogue of the series' episodes (from the local corpus zip), the scope prompts.
#
#   runs/codification/batch4/prepare_run.sh [RUN]      (default runs/codification/batch4/main)
set -eu
cd /Users/jose/analyses/film_and_genetics
run=${1:-runs/codification/batch4/main}
ids=(${(f)"$(jq -r '.works[].imdb_id' runs/codification/batch4/works.json)"})
uv run code/codify.py init --run $run --ids $ids
jq --slurpfile d runs/codification/batch4/works.json '($d[0].works | map({(.imdb_id): .}) | add) as $w
  | .works |= map(. + {double_coded: $w[.imdb_id].double_coded, inclusion_probability: $w[.imdb_id].inclusion_probability})' \
  $run/works.json > $run/works.json.tmp && mv $run/works.json.tmp $run/works.json
series=(${(f)"$(jq -r '.works[] | select(.type == "series") | .imdb_id' $run/works.json)"})
episodes_dialogue() {
  local eps got
  eps=(${(f)"$(uv run code/enrich_context.py $1 --episodes | sed -nE 's/^    (tt[0-9]+) [0-9]+\.[0-9]+ .*/\1/p')"})
  (( ${#eps} )) || { print "$1: no episodes listed"; return; }
  # `get` exits 1 when an episode is not in the corpus: that is a result to report, not an error
  got=$( { uv run code/subtitle_corpus.py get $eps || true; } | grep -c "read with" || true)
  print "$1: dialogue of $got of ${#eps} episodes"
}
for ((k = 1; k <= ${#series}; k += 5)); do   # five at a time
  for s in $series[k,k+4]; do episodes_dialogue $s & done
  wait
done
print "# Launch log: ${run#runs/codification/}\n\n| agent | model | date | result | tokens |\n|---|---|---|---|---|" > $run/launch.md
uv run code/codify.py render --run $run --stage scope | tail -1
