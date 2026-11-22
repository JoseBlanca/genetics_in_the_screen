#!/bin/bash
# Run eval_local on one input part, resuming up to 4 times; reload Qwen at 32K if it was unloaded.
# Usage: run.sh N   (from the project root)
n=$1; Q=agents/new_titles/qwen
for attempt in 1 2 3 4; do
  if ! lms ps 2>/dev/null | grep "qwen/qwen3.6-27b" | grep -q 32768; then
    echo "reloading model with 32K context"
    lms unload --all >/dev/null 2>&1; lms load qwen/qwen3.6-27b -c 32768 --parallel 4 -y >/dev/null 2>&1
  fi
  uv run scripts/eval_local.py $Q/input_$n.json $Q/qwen_$n.json --model qwen/qwen3.6-27b
  done_n=$(python3 -c "import json,os;p='$Q/qwen_$n.json';print(len(json.load(open(p))) if os.path.exists(p) else 0)")
  total=$(python3 -c "import json;print(len(json.load(open('$Q/input_$n.json'))))")
  [ "$done_n" -ge "$total" ] && break
done
echo "part $n: $done_n/$total"
