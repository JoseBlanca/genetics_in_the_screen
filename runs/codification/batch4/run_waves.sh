#!/bin/zsh
# Run blind coding agents (launch_agent.sh) in waves of 5 (WAVE=10 for ten), logging each in RUN/launch.md, and stop after
# the first wave in which an agent fails (for instance on the usage limit), so nothing is lost silently.
# Two runners can share a list: each agent is claimed in RUN/logs/claims/ before it starts, and one already
# claimed is skipped. A failed agent loses its claim; to run a finished one again, remove its claim.
#
#   runs/codification/batch4/run_waves.sh RUN STAGE MODEL AGENT [AGENT ...]
set -u
cd /Users/jose/analyses/film_and_genetics
if [[ ${CLAUDE_CONFIG_DIR:-} == */film_and_genetics/.claude ]]; then
  print -u2 "this is batch 3's account (CLAUDE_CONFIG_DIR=$CLAUDE_CONFIG_DIR); batch 4 runs on the other one"; exit 3
fi
# This account's project memory holds curator rulings: without this, every coder would load its index
export CLAUDE_CODE_DISABLE_AUTO_MEMORY=1
run=$1 stage=$2 model=$3; shift 3
agents=("$@")
wave=${WAVE:-5}
max_five_hour=${MAX_FIVE_HOUR:-70}   # % of the 5-hour window above which no new wave starts (70: the curator, 2026-12-24; a wave
                   # of five Opus coders has used up to ~15% of the window)
# The curator said (2026-12-23) that the limits get a special reset on 2026-12-24 at 09:00: until then the week may be
# used almost whole (what is left would be lost), and a full week waits for that hour; afterwards it stops at 92%.
special_reset=$(date -j -f "%Y-%m-%d %H:%M:%S" "2026-12-24 09:00:00" +%s)
recheck=1800   # seconds between looks while waiting: a special reset may come before the time the server gives
wait_for_room() {
  local u five week reset now max_week said=""
  while true; do
    u=$(runs/codification/batch4/usage_now.sh) || { print "usage unknown at $(date +%H:%M): looking again in 10 minutes"; sleep 600; continue; }
    five=$(print -r -- $u | jq '.five_hour.used_percentage'); week=$(print -r -- $u | jq '.seven_day.used_percentage')
    now=$(date +%s)
    if (( now < special_reset )); then max_week=${MAX_WEEK:-97}; else max_week=${MAX_WEEK:-92}; fi
    if (( week >= max_week )); then
      # half an hour of grace after 09:00, in case the reset comes a little late
      if (( now >= special_reset + 1800 )); then print "stopped: week at $week% (limit $max_week%)"; exit 4; fi
      reset=$(( now < special_reset ? special_reset : now + 480 ))
    elif (( five >= max_five_hour )); then reset=$(print -r -- $u | jq '.five_hour.resets_at')
    else print "usage before wave: 5h $five%, week $week%"; return; fi
    [[ $said == $reset ]] || print "usage 5h $five%, week $week%: waiting until $(date -r $reset +%H:%M)"
    said=$reset
    reset=$(( reset - now + 120 ))
    sleep $(( reset < recheck ? reset : recheck ))
  done
}
mkdir -p $run/logs/claims
next=1
while true; do
  (( next <= ${#agents} )) || break
  wait_for_room
  batch=()
  while (( next <= ${#agents} && ${#batch} < wave )); do
    a=$agents[next]; (( next++ ))
    if mkdir $run/logs/claims/$a 2>/dev/null; then batch+=($a); else print "$a: already claimed, skipped"; fi
  done
  (( ${#batch} )) || break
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
      failed=1; rmdir $run/logs/claims/$a
    fi
  done <<< "$out"
  if (( failed )); then print "stopped: an agent failed"; exit 1; fi
done
