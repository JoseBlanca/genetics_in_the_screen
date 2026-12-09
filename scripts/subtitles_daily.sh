#!/bin/zsh
# Daily OpenSubtitles download, run by launchd at 09:00 (net.jblanca.subtitles).
# Removes its own launchd job after END_DATE or once nothing is left to download.
# Downloads start as `verified: pending`: check them with `opensubtitles.py status` / `verify`.

END_DATE=2027-02-09
LABEL=net.jblanca.subtitles
PLIST=~/Library/LaunchAgents/$LABEL.plist
ROOT=/Users/jose/analyses/film_and_genetics
UV=/opt/homebrew/bin/uv

remove_job() {
    echo "$(date '+%F %T') $1: removing the scheduled job"
    rm -f "$PLIST"
    launchctl bootout gui/$(id -u)/$LABEL 2>/dev/null
    exit 0
}

cd "$ROOT" || exit 1
echo "=== $(date '+%F %T')"
[[ $(date +%F) > $END_DATE ]] && remove_job "past $END_DATE"
queue=$("$UV" run scripts/opensubtitles.py status | sed -n 's/^queue.*: //p')
[[ "$queue" == 0 ]] && remove_job "queue empty"
"$UV" run scripts/opensubtitles.py download
"$UV" run scripts/opensubtitles.py status
