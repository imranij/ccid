"""SHA-256 checksums of the source datasets, checked only for the files that are present.

The datasets are not part of the repository (see README.md, section Setup). Reads the
dataset files; writes nothing.
"""
from __future__ import annotations

import hashlib

import pytest

SHA256 = {
    "shared_datasets/matminer/castelli_perovskites.json.gz":
        "fc8b44d7213515f9bc2ef3a5a5d3e4b946b321c1311f14c8be31f857b61b10d7",
    "shared_datasets/matminer/wolverton_oxides.json.gz":
        "3e66c2a5bd23dac335f045210258ca14babf730824bf989b0127640c24bcb78b",
    "shared_datasets/matminer/double_perovskites_gap.json.gz":
        "746072db995ec46f44b67c3f55fccdc24a7ec6233be1b96cc52dab8db4bf0ba4",
    "Paper_1_Uncertainty_Calibrated_Data_Repair_for_Ceramic_Materials/data/dielectric_constant.json.gz":
        "8eb24812148732786cd7c657eccfc6b5ee66533429c2cfbcc4f0059c0295e8b6",
}


@pytest.mark.parametrize("rel", sorted(SHA256))
def test_dataset_checksum(root, rel):
    p = root / rel
    if not p.exists():
        pytest.skip(f"{rel} not present")
    assert hashlib.sha256(p.read_bytes()).hexdigest() == SHA256[rel]
