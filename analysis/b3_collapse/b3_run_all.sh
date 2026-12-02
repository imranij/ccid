#!/bin/bash
# b3: nine new 150-epoch training runs, one at a time, one thread.
cd "$(dirname "$0")"
mkdir -p logs checkpoints
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
run() { tag=$1; shift
  if [ -f "checkpoints/${tag}_checkpoint.pt" ]; then echo "skip $tag"; return; fi
  python b3_train.py --tag "$tag" "$@" > "logs/${tag}.log" 2>&1; echo "finished $tag $(date +%T)"; }
# missing cell: batch-total floor at beta_max = 0.01
run b3_buggy_b0.01_s42 --loss buggy --beta-max 0.01 --init-seed 42
# replicate seeds for the three key cells
run b3_fb0.0_b0.1_s1   --loss fixed --free-bits-per-dim 0.0 --beta-max 0.1  --init-seed 1
run b3_fb0.0_b0.1_s2   --loss fixed --free-bits-per-dim 0.0 --beta-max 0.1  --init-seed 2
run b3_fb0.0_b0.01_s1  --loss fixed --free-bits-per-dim 0.0 --beta-max 0.01 --init-seed 1
run b3_fb0.0_b0.01_s2  --loss fixed --free-bits-per-dim 0.0 --beta-max 0.01 --init-seed 2
run b3_fb0.5_b0.01_s1  --loss fixed --free-bits-per-dim 0.5 --beta-max 0.01 --init-seed 1
run b3_fb0.5_b0.01_s2  --loss fixed --free-bits-per-dim 0.5 --beta-max 0.01 --init-seed 2
# condition-shortcut controls at beta_max = 0.1, no floor
run b3_uncond_fb0.0_b0.1_s42 --loss fixed --free-bits-per-dim 0.0 --beta-max 0.1 --init-seed 42 --cond-mode zero
run b3_noisy_fb0.0_b0.1_s42  --loss fixed --free-bits-per-dim 0.0 --beta-max 0.1 --init-seed 42 --cond-mode noisy --cond-noise 0.3
echo "B3 ALL DONE $(date +%T)"
