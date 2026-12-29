#!/bin/zsh
# Send the works the local model lets in to the agents while it goes on reading: runs/nature_applied/feed_agents.sh PID
# PID: the shell that runs the local model on sample_more.tsv. Stops if a stage fails; can be started again.
set -u
cd /Users/jose/analyses/film_and_genetics
pid=$1
send() {
  local agents
  agents=($(ls runs/shared/run_n/rendered/reading | grep '^reading-r2' | sed 's/\.md$//'))
  (( ${#agents} )) || return 0
  runs/codification/batch3/run_waves.sh runs/shared/run_n reading opus $agents | grep -v "already done"
  return $pipestatus[1]
}
while kill -0 $pid 2>/dev/null; do
  uv run runs/nature_applied/make_more.py || exit 1
  send || { print "stopped: agents failed"; exit 1; }
  for n in {1..30}; do kill -0 $pid 2>/dev/null || break; sleep 20; done
done
uv run runs/nature_applied/make_more.py --last && send
