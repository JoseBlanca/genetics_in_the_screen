#!/bin/zsh
# The pilot: both coders of every batch, their checks, the agreement, then the third readers. NOT to be run before the curator approves
# the sheet (runs/explore/genetic_therapy/pilot.md). Started again, it skips the coders already claimed.  runs/therapy/run_pilot.sh
set -u
cd /Users/jose/analyses/film_and_genetics
export THERAPY_RUN=${1:-pilot}   # the folder of the run
run=runs/therapy/$THERAPY_RUN
wave() {
  runs/codification/batch4/run_waves.sh $run therapy opus "$@" || { print "STOPPED: the wave runner"; exit 1; }
  for a in "$@"; do uv run runs/therapy/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
}
agents=(); for b in $(jq -r 'keys[]' $run/batches.json); do agents+=(therapy-$b-c1 therapy-$b-c2); done
wave $agents
uv run runs/therapy/agree.py || exit 1
uv run runs/therapy/build_adjudication.py || exit 1
third=($run/coders/therapy-adj*(N:t))
(( ${#third} )) && wave $third
print "ALL DONE"
