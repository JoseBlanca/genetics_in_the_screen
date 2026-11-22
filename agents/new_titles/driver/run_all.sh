#!/bin/bash
# One driver for all Qwen work, so only one process ever (re)loads the model.
# Usage: run_all.sh   (from the project root)
ensure() {
  if ! lms ps 2>/dev/null | grep "qwen/qwen3.6-27b" | grep -q 32768 || lms ps | grep -q " 8192 "; then
    echo "reloading model with 32K context"
    lms unload --all >/dev/null 2>&1; lms load qwen/qwen3.6-27b -c 32768 --parallel 4 -y >/dev/null 2>&1
  fi
}
dossiers() {  # CANDS OUTDIR ID...
  local cands=$1 out=$2; shift 2; local ids=("$@")
  for ((i = 0; i < ${#ids[@]}; i += 4)); do
    ensure
    for id in "${ids[@]:i:4}"; do
      uv run scripts/build_dossier.py --candidates "$cands" --out-dir "$out" --model qwen/qwen3.6-27b "$id" &
    done
    wait
  done
}
echo "== redo dossiers"
dossiers agents/new_titles/redo2_candidates.json agents/new_titles/redo_dossiers $(cat agents/new_titles/redo2_ids.txt)
echo "== nature-nurture dossiers"
dossiers agents/discovery_nn/candidates.json agents/classify_pass3/dossiers $(cat agents/discovery_nn/ids.txt)
echo "== qwen evaluation"
Q=agents/new_titles/qwen
for attempt in 1 2 3 4; do
  ensure
  for n in 1 2 3 4; do
    uv run scripts/eval_local.py $Q/input_$n.json $Q/qwen_$n.json --model qwen/qwen3.6-27b > $Q/run_$n.log 2>&1 &
  done
  wait
  missing=$(python3 -c "
import json,os
m=0
for n in range(1,5):
    p=f'$Q/qwen_{n}.json'; d=json.load(open(p)) if os.path.exists(p) else {}
    m+=len(json.load(open(f'$Q/input_{n}.json')))-len(d)
print(m)")
  echo "attempt $attempt: $missing missing"
  [ "$missing" -eq 0 ] && break
done
