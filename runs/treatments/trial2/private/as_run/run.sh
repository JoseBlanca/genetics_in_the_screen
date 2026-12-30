#!/bin/zsh
# One run: facts, third reader, settled list, portrayal, third reader. Every step is checked before the next.
#   runs/treatments/round/run.sh RUN MOST_TOKENS
# It stops before a stage if a cost is unknown, or if what is spent plus the forecast of the stage passes MOST_TOKENS.
# Started again, it skips the coders already done and the steps already built.
set -u
cd /Users/jose/analyses/film_and_genetics
run=$1 most=$2 code=runs/treatments/round
per_work=${PER_WORK:-17600}   # tokens per work and coder, measured in the pilot (1,692,738 for 24 works and 4 passes)
stop() { print "STOPPED: $1"; exit 1; }
shasum -c $run/private/rules.sha > /dev/null || stop "the rules changed"
spent() {   # every attempt counts, also a failed one; 'unknown' when any of them has no figure
  awk -F'|' 'NR > 2 && NF > 5 {split($6, t, " "); if (t[1] !~ /^[0-9]+$/ || t[1] == 0) bad = 1; n += t[1]} END {print bad ? "unknown" : n + 0}' $run/launch.md
}
build() { [[ -e $run/rendered/$1 ]] || uv run $code/build.py $run $1 || stop "building $1"; }
pass() {
  local agents=($run/coders/$1-*(N/:t)) n s
  (( $#agents )) || { print "$1: nobody needed"; return; }
  n=$(cat $run/coders/$1-*/works.md | grep -c '^- tt')
  s=$(spent); [[ $s != unknown ]] || stop "a cost is unknown before $1"
  (( s + n * per_work <= most )) || stop "$1 would pass the limit: spent $s, forecast $(( n * per_work )), limit $most"
  print "$1: $#agents agents, $n works; spent so far $s"
  MAX_FIVE_HOUR=70 MAX_WEEK=92 runs/codification/batch3/run_waves.sh $run $1 opus $agents || stop "the wave runner, $1"
  for a in $agents; do uv run $code/check.py $run/coders/$a || stop "$a fails the check"; done
}
build facts;       pass facts
build settlefacts; pass settlefacts
build view;        pass view
build settleview;  pass settleview
uv run $code/build.py $run finish || stop "finish"
print "ALL DONE, $(spent) tokens"
