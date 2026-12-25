#!/bin/sh
# Scan what no net has read, give the reproduction hits to the agent waiting for them, then complete the other nets.
set -e
cd "$(dirname "$0")/../../../.."
S=runs/medical/selection/scripts
nice -n 15 uv run $S/scan.py --first unread --workers "${WORKERS:-6}"
nice -n 15 uv run $S/reproduction_hits.py
nice -n 15 uv run $S/frame.py
nice -n 15 uv run $S/scan.py --workers "${WORKERS:-6}"
