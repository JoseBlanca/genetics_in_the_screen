#!/bin/zsh
# One run: facts, third reader, settled list, portrayal, third reader. Every step is checked before the next.
#   runs/treatments/round/run.sh RUN MOST_TOKENS
# It stops before a stage if a cost is unknown, if a rule changed, or if what is spent plus the forecast of the stage passes MOST_TOKENS.
# Started again, it skips the coders already done and the steps already built.
set -u
cd /Users/jose/analyses/film_and_genetics
run=$1 most=$2 code=runs/treatments/round
# Tokens per work and reader: what the trial of 30 December measured, and a tenth more. settleview was not measured: as settlefacts.
typeset -A rate=(facts 25100 settlefacts 35700 view 21400 settleview 35700)
stop() { print "STOPPED: $1"; exit 1; }
rules() { shasum -c $run/private/rules.sha | grep -v ': OK$' && stop "the rules changed"; return 0; }
[[ -s $run/private/rules.sha ]] || stop "no $run/private/rules.sha"
spent() {   # every attempt counts, also a failed one; 'unknown' when any of them has no figure
  awk -F'|' 'NR > 2 && NF > 5 {split($6, t, " "); if (t[1] !~ /^[0-9]+$/ || t[1] == 0) bad = 1; n += t[1]} END {print bad ? "unknown" : n + 0}' $run/launch.md
}
build() { [[ -e $run/rendered/$1 ]] || uv run $code/build.py $run $1 || stop "building $1"; }
pass() {
  local agents=($run/coders/$1-*(N/:t)) n=0 s
  (( $#agents )) || { print "$1: nobody needed"; return; }
  rules
  for a in $agents; do   # Works still to do: a coder already done costs nothing.
    grep -F "| $a |" $run/launch.md | grep -q "done, blind" || (( n += $(grep -c '^- tt' $run/coders/$a/works.md) ))
  done
  s=$(spent); [[ $s == <-> ]] || stop "a cost is unknown before $1"
  (( s <= most )) || stop "the limit is already passed before $1: spent $s, limit $most"
  (( s + n * rate[$1] <= most )) || stop "$1 would pass the limit: spent $s, forecast $(( n * rate[$1] )), limit $most"
  print "$1: $#agents agents, $n works still to do, forecast $(( n * rate[$1] )); spent so far $s"
  MAX_FIVE_HOUR=70 MAX_WEEK=92 runs/codification/batch3/run_waves.sh $run $1 opus $agents || stop "the wave runner, $1"
  rules
  for a in $agents; do uv run $code/check.py $run/coders/$a || stop "$a fails the check"; done
}
build facts;       pass facts
build settlefacts; pass settlefacts
build view;        pass view
build settleview;  pass settleview
rules
uv run $code/build.py $run finish || stop "finish"
print "ALL DONE, $(spent) tokens"
