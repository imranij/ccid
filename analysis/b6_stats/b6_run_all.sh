#!/usr/bin/env bash
# b6_run_all.sh -- regenerate every b6 output from scratch (unified statistics).
# Usage (from anywhere):  bash analysis/b6_stats/b6_run_all.sh
# Arms whose draws files are absent are skipped with a log line; the primary learned arm D
# is included automatically once results/b1_draws_D_top4.csv (and the other D files) exist.
# Set B6_KEEP_CACHE=1 to keep the per-formula annotation cache and the per-run filter
# sensitivity cache (both are keyed so that stale entries are not reused).
set -euo pipefail
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"
mkdir -p logs cache
if [ "${B6_KEEP_CACHE:-0}" != "1" ]; then
  rm -f cache/*.pkl
fi
run () { echo "== $1 $(date +%T)"; nice python3 "$1" > "logs/${1%.py}.log" 2>&1 || { echo "FAILED: $1 (see logs/${1%.py}.log)"; tail -20 "logs/${1%.py}.log"; exit 1; }; grep -E "skip|placeholder|absent|mismatch" "logs/${1%.py}.log" | sort -u || true; }
run b6_runtable.py
run b6_pairwise.py
run b6_conditioning.py
run b6_filter_sens.py
run b6_tables.py
echo "== test_b6.py $(date +%T)"
python3 test_b6.py
echo "== done $(date +%T)"
