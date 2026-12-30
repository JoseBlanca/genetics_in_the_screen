#!/bin/zsh
# The pilot: the facts pass, its checks, the lists for the view pass, that pass and its checks, the results.
# Started again, it skips the coders already claimed.
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/treatments/pilot
pass() {
  local agents=($run/coders/$1-*(/N:t))
  (( $#agents )) || { print "STOPPED: no coders for $1"; exit 1; }
  runs/codification/batch4/run_waves.sh $run $1 opus $agents || { print "STOPPED: the wave runner, $1"; exit 1; }
  for a in $agents; do uv run runs/treatments/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
}
shasum -c runs/treatments/private/rules.sha || { print "STOPPED: the rules changed"; exit 1; }
pass facts
spent=$(awk -F'|' '/facts-/ {split($6, t, " "); n += t[1]} END {print n + 0}' $run/launch.md)
print "facts pass: $spent tokens"
(( spent > 0 && spent <= 1750000 )) || { print "STOPPED: facts pass over budget or cost unknown"; exit 1; }
[[ -e runs/treatments/private/view_lists.json ]] || uv run runs/treatments/build.py view || { print "STOPPED: view lists"; exit 1; }
pass view
uv run runs/treatments/private/results.py > runs/treatments/private/output.txt || { print "STOPPED: results"; exit 1; }
print "ALL DONE"
