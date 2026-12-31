#!/bin/zsh
# The pilot's works again (batches p01-p05), once run.sh has ended well.  runs/activity/run_pilot_again.sh
set -u
cd /Users/jose/analyses/film_and_genetics
run=runs/activity/main
while pgrep -f "zsh runs/activity/run.sh" > /dev/null; do sleep 60; done
tail -1 $run/logs/run.log | grep -qx "ALL DONE" || { print "NOT STARTED: the 291 did not end well"; exit 1; }
agents=(activity-p0{1..5}-c{1,2})
runs/codification/batch4/run_waves.sh $run activity opus $agents || { print "STOPPED: the wave runner"; exit 1; }
for a in $agents; do uv run runs/activity/check.py $run/coders/$a || { print "STOPPED: $a fails the check"; exit 1; }; done
uv run runs/activity/agree.py
print "PILOT AGAIN DONE"
