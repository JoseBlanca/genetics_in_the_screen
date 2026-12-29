#!/bin/zsh
# Every coder of a run in waves of 5, below 70% of the 5-hour window (the wave runner waits by itself), then the check of each. Started again, it skips
# the coders already claimed.  runs/beings/private/run.sh val|main
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/beings/$1
agents=(${(f)"$(cat runs/beings/private/$1_agents.txt)"})
runs/beings/private/run_waves.sh $run beings opus $agents || { print "STOPPED: the wave runner"; exit 1; }
failed=0
for a in $agents; do uv run runs/beings/coder/check.py $run/coders/$a > $run/logs/$a.check 2>&1 || { print "$a fails the check"; failed=1; }; done
uv run runs/beings/private/audit_reads.py $1 || failed=1
(( failed )) && exit 1
print "ALL DONE"
