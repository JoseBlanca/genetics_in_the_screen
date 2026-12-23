#!/bin/zsh
# Run blind coding agents (launch_agent.sh) in waves of 5, logging each in RUN/launch.md, and stop after
# the first wave in which an agent fails (for instance on the usage limit), so nothing is lost silently.
#
#   runs/codification/batch4/run_waves.sh RUN STAGE MODEL AGENT [AGENT ...]
set -u
cd /Users/jose/analyses/film_and_genetics
if [[ ${CLAUDE_CONFIG_DIR:-} == */film_and_genetics/.claude ]]; then
  print -u2 "this is batch 3's account (CLAUDE_CONFIG_DIR=$CLAUDE_CONFIG_DIR); batch 4 runs on the other one"; exit 3
fi
run=$1 stage=$2 model=$3; shift 3
agents=("$@")
wave=5
max_five_hour=${MAX_FIVE_HOUR:-85}   # % of the 5-hour window above which no new wave starts (guessed, not measured: a wave
                   # of five Opus coders has used up to ~15% of the window)
wait_for_room() {
  local u five week reset
  while true; do
    u=$(runs/codification/batch4/usage_now.sh) || { print "usage unknown; going on"; return; }
    five=$(print -r -- $u | jq '.five_hour.used_percentage'); week=$(print -r -- $u | jq '.seven_day.used_percentage')
    if (( five >= max_five_hour )); then reset=$(print -r -- $u | jq '.five_hour.resets_at')
    elif (( week >= 99 )); then reset=$(print -r -- $u | jq '.seven_day.resets_at')
    else print "usage before wave: 5h $five%, week $week%"; return; fi
    print "usage 5h $five%, week $week%: waiting for the reset at $(date -r $reset +%H:%M)"
    sleep $(( reset - $(date +%s) + 120 ))
  done
}
for ((i = 1; i <= ${#agents}; i += wave)); do
  batch=("${(@)agents[i,i+wave-1]}")
  wait_for_room
  out=$(for a in $batch; do runs/codification/batch2/launch_agent.sh $run $stage $a $model & done; wait)
  print -r -- "$out"
  failed=0
  while read -r a code tok rest; do
    [[ -z $a ]] && continue
    code=${code#exit=}; tok=${tok#tokens=}
    if [[ $code == 0 ]]; then
      print "| $a | $model (headless) | $(date +%F\ %H:%M) | done, blind | $tok |" >> $run/launch.md
    else
      print "| $a | $model (headless) | $(date +%F\ %H:%M) | FAILED exit $code (see logs/$a.err) | $tok |" >> $run/launch.md
      failed=1
    fi
  done <<< "$out"
  if (( failed )); then print "stopped: an agent failed"; exit 1; fi
done
