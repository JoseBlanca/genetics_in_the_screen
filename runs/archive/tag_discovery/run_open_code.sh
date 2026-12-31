#!/bin/bash
# Open coding in 4 shards, resuming up to 3 times; the only process that (re)loads the model.
for attempt in 1 2 3; do
  if ! lms ps 2>/dev/null | grep "qwen/qwen3.6-27b" | grep -q 32768 || lms ps | grep -q " 8192 "; then
    lms unload --all >/dev/null 2>&1; lms load qwen/qwen3.6-27b -c 32768 --parallel 4 -y >/dev/null 2>&1
  fi
  for k in 1 2 3 4; do uv run agents/tag_discovery/open_code.py --shard $k/4 > agents/tag_discovery/open_code_$k.log 2>&1 & done
  wait
  grep -q "FAILED" agents/tag_discovery/open_code_*.log || break
done
tail -1 agents/tag_discovery/open_code_*.log
