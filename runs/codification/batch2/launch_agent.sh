#!/bin/bash
# Run one coding agent as a separate headless Claude session, so that it starts blind: with its rendered
# prompt and the files it reads, and nothing of the coordinating session (the curator decided,
# 2026-12-21, after agents launched from the session were found to receive the curator's messages).
#
#   runs/codification/batch2/launch_agent.sh RUN STAGE AGENT MODEL
#   e.g. runs/codification/batch2/launch_agent.sh runs/codification/batch2/main scope scope-b03-c1 opus
#
# Writes RUN/logs/AGENT.json (the session's final JSON: result, usage, cost) and prints one line:
# AGENT, exit code, new tokens (input + cache writes + output; comparable to the subagent counts) and cache reads.
set -euo pipefail
cd /Users/jose/analyses/film_and_genetics
run=$1 stage=$2 agent=$3 model=$4
prompt="$run/rendered/$stage/$agent.md"
[ -f "$prompt" ] || { echo "no prompt $prompt" >&2; exit 2; }
mkdir -p "$run/logs"
log="$run/logs/$agent.json"
extra=()
[ "$stage" = enrich ] && extra=("WebSearch")   # enrichment finds pages with WebSearch, reads them via webget.py
set +e
claude -p "Read the file $(pwd)/$prompt and follow it exactly: it is your whole task and the only instructions you have." \
  --model "$model" --output-format json --permission-mode acceptEdits \
  --allowedTools "Read" "Write" "Edit" "Glob" "Grep" "Bash(uv run *)" "Bash(gzcat *)" "Bash(zgrep *)" \
                 "Bash(zcat *)" "Bash(grep *)" "Bash(ls *)" "Bash(mkdir *)" "Bash(wc *)" "Bash(head *)" \
                 "Bash(tail *)" "Bash(sed -n *)" "Bash(python3 *)" "Bash(date *)" ${extra[@]+"${extra[@]}"} \
  > "$log" 2> "$run/logs/$agent.err"
code=$?
set -e
tokens=$(python3 -c "
import json,sys
try:
    u=json.load(open('$log')).get('usage',{})
    print(sum(u.get(k,0) for k in ('input_tokens','cache_creation_input_tokens','output_tokens')), '(cache reads', u.get('cache_read_input_tokens',0), ')')
except Exception as e:
    print('unknown ('+type(e).__name__+')')")
echo "$agent exit=$code tokens=$tokens"
