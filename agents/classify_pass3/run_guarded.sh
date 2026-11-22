#!/bin/bash
# Build missing candidate dossiers 4 at a time; before each batch, make sure Qwen is loaded
# with a 32K context (LM Studio's automatic reload uses 8K, too small for these prompts).
# Usage: run_guarded.sh ID ...   (run from the project root)
ids=("$@")
for ((i = 0; i < ${#ids[@]}; i += 4)); do
  if ! lms ps 2>/dev/null | grep "qwen/qwen3.6-27b" | grep -q 32768; then
    echo "reloading model with 32K context"
    lms unload --all >/dev/null 2>&1; lms load qwen/qwen3.6-27b -c 32768 --parallel 4 -y >/dev/null 2>&1
  fi
  for id in "${ids[@]:i:4}"; do
    uv run scripts/build_dossier.py --candidates "${CANDS:-agents/discovery_pass3/candidates.json}" \
      --out-dir agents/classify_pass3/dossiers --model qwen/qwen3.6-27b "$id" &
  done
  wait
done
