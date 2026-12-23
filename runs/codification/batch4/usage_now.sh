#!/bin/zsh
# Ask the server for the current usage with a tiny Haiku call (the status line only updates while the
# coordinating session is active, so its file goes stale while headless coders run), write it to
# cache/usage/batch4.json in the status line's format, and print it. The file is batch 4's own: batch 3 runs
# on another account and writes cache/usage/rate_limits.json.
cd /Users/jose/analyses/film_and_genetics
if [[ ${CLAUDE_CONFIG_DIR:-} == */film_and_genetics/.claude ]]; then
  print -u2 "this is batch 3's account (CLAUDE_CONFIG_DIR=$CLAUDE_CONFIG_DIR); batch 4 runs on the other one"; exit 3
fi
ev=$(cd /tmp && claude -p "Reply with the word ok." --model haiku --output-format stream-json --verbose 2>/dev/null \
     | grep '"rate_limit_event"' | tail -1)
[[ -z $ev ]] && { print "usage: unknown (no rate_limit_event)" >&2; exit 1; }
print -r -- "$ev" | jq -c --argjson now "$(date +%s)" '.rate_limit_info.unifiedWindows as $w |
  {written_at: $now,
   five_hour: {used_percentage: (($w.five_hour.utilization // 0) * 100 | floor), resets_at: $w.five_hour.resetsAt},
   seven_day: {used_percentage: (($w.seven_day.utilization // 0) * 100 | floor), resets_at: $w.seven_day.resetsAt}}' \
  > cache/usage/batch4.json.tmp && mv cache/usage/batch4.json.tmp cache/usage/batch4.json
cat cache/usage/batch4.json
