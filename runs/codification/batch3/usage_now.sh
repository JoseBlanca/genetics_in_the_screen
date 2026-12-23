#!/bin/zsh
# This account's usage, from a tiny Haiku call, printed as {five_hour, seven_day}. Printed straight from the
# answer and kept in its own file: the status lines of both sessions write cache/usage/rate_limits.json.
cd /Users/jose/analyses/film_and_genetics
ev=$(cd /tmp && claude -p "Reply with the word ok." --model haiku --output-format stream-json --verbose 2>/dev/null \
     | grep '"rate_limit_event"' | tail -1)
[[ -z $ev ]] && { print "usage: unknown (no rate_limit_event)" >&2; exit 1; }
out=$(print -r -- "$ev" | jq -ce --argjson now "$(date +%s)" '.rate_limit_info.unifiedWindows as $w |
  {written_at: $now,
   five_hour: {used_percentage: ($w.five_hour.utilization * 100 | floor), resets_at: $w.five_hour.resetsAt},
   seven_day: {used_percentage: ($w.seven_day.utilization * 100 | floor), resets_at: $w.seven_day.resetsAt}}') || exit 1
print -r -- $out > cache/usage/batch3.json.$$ && mv cache/usage/batch3.json.$$ cache/usage/batch3.json
print -r -- $out
