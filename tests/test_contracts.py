from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(name: str):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))

def test_manifest_pins_exact_commits():
    manifest = load("STACK_MANIFEST.json")
    assert manifest["authority"]["main_merge_allowed"] is False
    for spec in manifest["components"].values():
        commit = spec["commit"]
        assert len(commit) == 40
        int(commit, 16)

def test_decision_triad_has_no_internal_authority():
    triad = load("contracts/DECISION_TRIAD_V0_1.json")
    assert triad["axes"]["I"]["authority"] is False
    assert triad["axes"]["R"]["authority"] is False
    assert triad["axes"]["E"]["execution_authority"] is False
    assert triad["admission"]["separate_from_triad"] is True
    assert triad["admission"]["self_authorization_forbidden"] is True

def test_qhtri_factorization_is_four_families():
    abi = load("contracts/QHTRI_OPERATOR_ABI_V0_1.json")
    assert set(abi["families"]) == {"K1", "K2", "K3", "K4"}
    assert abi["authority"]["external_effect"] is False

def test_bees_is_modulator_not_authority():
    bees = load("contracts/BEES_M0_M11_MODULATION_V0_1.json")
    firewall = " ".join(bees["firewall"]).lower()
    assert "does not directly mutate" in firewall
    assert "does not establish truth" in firewall
    assert "admission remains outside bees" in firewall
