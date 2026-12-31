#!/bin/sh
# The project's checks on Phase A. Phase B has its own check.sh. Run from the project's root. The four run at the same time.
D=runs/explore/invisible_genetics_search
ONLY="include=[\"$D/*.py\",\"$D/tests/*.py\"]"
SKIP="extend-exclude=[\"$D/phase_b\"]"
export PYTHONDONTWRITEBYTECODE=1
uv run --locked ruff format --no-cache --config "$ONLY" --config "$SKIP" ${1:---check} $D & P1=$!
uv run --locked ruff check --no-cache --config "$ONLY" --config "$SKIP" --config "src=[\"$D\",\"code\"]" \
  --config "lint.per-file-ignores={\"$D/tests/**\"=[\"PLR2004\",\"FBT\"]}" $D & P2=$!
uv run --locked ty check --extra-search-path $D --extra-search-path code --config 'src.include=["'$D'"]' $D/run.py $D/retrieval.py $D/estimates.py $D/plots.py $D/overlap.py $D/tests/*.py & P3=$!
uv run --locked pytest -c $D/pytest.ini $D/tests -q & P4=$!
BAD=0; for P in $P1 $P2 $P3 $P4; do wait $P || BAD=1; done; exit $BAD
