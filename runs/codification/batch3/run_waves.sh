#!/bin/zsh
# Run blind coding agents in waves of 5 (WAVE=n for another size), as batch2/run_waves.sh does, with four changes
# for long unattended runs: agents already done in RUN/launch.md are skipped, so a stopped stage can be started
# again; a failed agent is run once more, after waiting for room, before the stage stops; the usage is this
# account's own; and no wave starts above 92% of the 5-hour window (measured in batch 3: a wave uses 3 to 6%).
#
#   runs/codification/batch3/run_waves.sh RUN STAGE MODEL AGENT [AGENT ...]
set -u
cd /Users/jose/analyses/film_and_genetics
if [[ ${CLAUDE_CONFIG_DIR:-} != */film_and_genetics/.claude ]]; then
  print -u2 "not batch 3's account (CLAUDE_CONFIG_DIR=${CLAUDE_CONFIG_DIR:-unset})"; exit 3
fi
export CLAUDE_CODE_DISABLE_AUTO_MEMORY=1   # coders must not load the session's memory
run=$1 stage=$2 model=$3; shift 3
wave=${WAVE:-5} max_five_hour=${MAX_FIVE_HOUR:-92} max_week=${MAX_WEEK:-97}
nap() {   # by the clock: a plain long sleep stops counting while the laptop sleeps
  local end=$(( $(date +%s) + $1 ))
  while (( $(date +%s) < end )); do sleep 20; done
}
wait_for_room() {
  local u five week reset left
  while true; do
    if ! u=$(runs/codification/batch3/usage_now.sh); then print "usage unknown; asking again in 3 minutes"; nap 180; continue; fi
    five=$(jq '.five_hour.used_percentage' <<< $u); week=$(jq '.seven_day.used_percentage' <<< $u)
    if (( week >= max_week )); then
      print "week at $week%: waiting until the curator resets it (asking every 10 minutes, $(date +%H:%M))"
      nap 600; continue
    fi
    if (( five < max_five_hour )); then print "usage before wave: 5h $five%, week $week%"; return; fi
    reset=$(jq '.five_hour.resets_at' <<< $u); left=$(( reset - $(date +%s) + 60 ))
    print "usage 5h $five%, week $week%: waiting for the reset at $(date -r $reset +%H:%M)"
    nap $(( left > 900 ? 900 : left > 60 ? left : 60 ))   # a reset by hand may come earlier: ask again
  done
}
is_done() { grep -qF "| $1 | $model (headless) |" $run/launch.md && grep -F "| $1 |" $run/launch.md | tail -1 | grep -q "done, blind"; }
run_list() {   # runs the agents given in waves; the failed ones are left in $failed
  local batch out a code tok rest
  failed=()
  while (( $# )); do
    batch=("${(@)argv[1,wave]}"); shift $(( $# < wave ? $# : wave ))
    wait_for_room
    out=$(for a in $batch; do runs/codification/batch2/launch_agent.sh $run $stage $a $model & done; wait)
    print -r -- "$out"
    while read -r a code tok rest; do
      [[ -z $a ]] && continue
      code=${code#exit=}; tok=${tok#tokens=}
      if [[ $code == 0 ]]; then
        print "| $a | $model (headless) | $(date +%F\ %H:%M) | done, blind | $tok |" >> $run/launch.md
      else
        print "| $a | $model (headless) | $(date +%F\ %H:%M) | FAILED exit $code (see logs/$a.failed.json) | $tok |" >> $run/launch.md
        cp $run/logs/$a.json $run/logs/$a.failed.json 2>/dev/null; failed+=($a)
      fi
    done <<< "$out"
    (( ${#failed} >= wave )) && { print "stopped: ${#failed} agents failed"; exit 1; }
  done
}
todo=()
for a in "$@"; do is_done $a && print "$a: already done, skipped" || todo+=($a); done
run_list $todo
if (( ${#failed} )); then
  print "once more: $failed"
  run_list $failed
  (( ${#failed} )) && { print "stopped: failed twice: $failed"; exit 1; }
fi
exit 0
