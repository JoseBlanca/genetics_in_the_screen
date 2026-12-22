#!/bin/zsh
# Ask the server for the current usage with a tiny Haiku call (the status line only updates while the
# coordinating session is active, so its file goes stale while headless coders run), write it to
# cache/usage/rate_limits.json in the status line's format, and print it.
cd /Users/jose/analyses/film_and_genetics
ev=$(cd /tmp && claude -p "Reply with the word ok." --model haiku --output-format stream-json --verbose 2>/dev/null \
     | grep '"rate_limit_event"' | tail -1)
[[ -z $ev ]] && { print "usage: unknown (no rate_limit_event)" >&2; exit 1; }
print -r -- "$ev" | jq -c --argjson now "$(date +%s)" '.rate_limit_info.unifiedWindows as $w |
  {written_at: $now,
   five_hour: {used_percentage: (($w.five_hour.utilization // 0) * 100 | floor), resets_at: $w.five_hour.resetsAt},
   seven_day: {used_percentage: (($w.seven_day.utilization // 0) * 100 | floor), resets_at: $w.seven_day.resetsAt}}' \
  > cache/usage/rate_limits.json.tmp && mv cache/usage/rate_limits.json.tmp cache/usage/rate_limits.json
cat cache/usage/rate_limits.json
