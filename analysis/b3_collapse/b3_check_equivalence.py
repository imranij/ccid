"""Check that b3_train.py (normal conditions, init seed = split seed = 42) reproduces
a8_train.py exactly. Both run for 2 epochs into a scratch folder; histories are compared.
Usage: python b3_check_equivalence.py <scratch_dir>
Reads the source datasets through the a8 code. Writes the two 2-epoch runs (checkpoint,
history, test metrics) into <scratch_dir>/a8 and <scratch_dir>/b3 and prints the comparison;
nothing is written to results/.
The value 'buggy' of the --loss option is the name a8_train.py gives to the batch-total
KL floor of composition_cvae_common.cvae_loss.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import b3_common as B

import pandas as pd

scratch = Path(sys.argv[1])
(scratch / "a8").mkdir(parents=True, exist_ok=True)
(scratch / "b3").mkdir(parents=True, exist_ok=True)

a8_driver = (
    "import sys, pathlib, torch; torch.set_num_threads(1); "
    f"sys.path.insert(0, {str(B.ROOT / 'analysis/a8_retrain')!r}); "
    "import a8_common as A; "
    f"A.CKPT_DIR = pathlib.Path({str(scratch / 'a8')!r}); "
    "import a8_train; "
    "sys.argv = ['a8_train.py', '--tag', 'eq', '--loss', 'buggy', '--beta-max', '0.1', '--epochs', '2']; "
    "a8_train.main()"
)
subprocess.run([sys.executable, "-c", a8_driver], check=True)
subprocess.run([sys.executable, str(B.B3_DIR / "b3_train.py"), "--tag", "eq", "--loss", "buggy",
                "--beta-max", "0.1", "--epochs", "2", "--out-dir", str(scratch / "b3")], check=True)
h1 = pd.read_csv(scratch / "a8" / "eq_history.csv").drop(columns="seconds")
h2 = pd.read_csv(scratch / "b3" / "eq_history.csv").drop(columns="seconds")
print(h1.to_string()); print(h2.to_string())
print("max abs difference:", float((h1 - h2).abs().to_numpy().max()))
