#!/bin/zsh
# The full run: both coders of five batches at a time, their checks and the agreement after each group, then the third readers.
# Stops when a check or the agreement fails; started again, it skips the coders already claimed. The curator (2026-12-29) said not to
# mind the weekly limit; the 5-hour window may be used up to 85% for now (the curator, 2026-12-29).  runs/therapy/run_main.sh
set -u
cd /Users/jose/analyses/film_and_genetics
export THERAPY_RUN=main MAX_WEEK=100 MAX_FIVE_HOUR=${MAX_FIVE_HOUR:-85}
run=runs/therapy/main
wave() {
  runs/codification/batch4/run_waves.sh $run therapy opus "$@" || { print "STOPPED: the wave runner"; exit 1; }
  for a in "$@"; do uv run runs/therapy/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
}
batches=(${(f)"$(jq -r 'keys[]' $run/batches.json)"})
for ((i = 1; i <= ${#batches}; i += 5)); do
  agents=(); for b in "${(@)batches[i,i+4]}"; do agents+=(therapy-$b-c1 therapy-$b-c2); done
  wave $agents
  uv run runs/therapy/agree.py || { print "STOPPED: agreement"; exit 1; }
done
uv run runs/therapy/build_adjudication.py || exit 1
third=($run/coders/therapy-adj*(N:t))
(( ${#third} )) && wave $third
print "ALL DONE"
