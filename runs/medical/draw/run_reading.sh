#!/bin/zsh
# The new works' first reading, then further readers until no work needs one, then the selection.
set -eu
cd /Users/jose/analyses/film_and_genetics
D=runs/medical/draw; R=runs/shared/run_d
export MAX_FIVE_HOUR=${MAX_FIVE_HOUR:-85}
runs/codification/batch3/run_waves.sh $R reading opus $(jq -r '.more[].agents[].name' $D/reading.json) >> $R/waves_more.log 2>&1
for i in 1 2 3 4 5; do
  todo=$(jq -r '.rounds[-1].agents[]?.name' $D/reading.json 2>/dev/null || true)
  [[ -n $todo ]] && runs/codification/batch3/run_waves.sh $R reading opus ${=todo} >> $R/waves_more.log 2>&1
  new=$(uv run $D/make_next_round.py)
  [[ -z $new ]] && break
done
uv run $D/select_works.py
