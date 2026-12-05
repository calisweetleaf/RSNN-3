"""Permanent end-to-end regression suite for the assimilation -> LQT persistence -> live compute spine.

Zero mocks: tests real GGML Q4_K / Q6_K / Q8_K dequantization, deterministic sketched-SVD
spectral projection, non-diagonal donor R_j operators, codebook-bound safety, context-gated
assimilated RWA execution in CognitiveEngine.forward(), and 0-dormant ChatSession reload.
"""

from __future__ import annotations

import io
import os
import struct
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import torch

REPO_ROOT = Path(__file__).resolve().parent.parent
MODEL_ASSIM_DIR = REPO_ROOT / "model-assim"
if str(MODEL_ASSIM_DIR) not in sys.path:
    sys.path.insert(0, str(MODEL_ASSIM_DIR))

import model_to_rw  # noqa: E402
from cognition.cognitive_engine import CognitiveEngine, OutputModality  # noqa: E402
from runtime.chat import ChatSession  # noqa: E402


def test_q4_k_q6_k_q8_k_dequantizers_exact_block_math():
    wa = model_to_rw.WeightAssimilator(use_breath_sync=False, use_harmonic_field=False)

    # 1. Exact Q4_K block (144 bytes -> 256 elements): d=1.0, dmin=0.0, all scales=2, all nibbles=3 -> 6.0
    d = np.float16(1.0).tobytes()
    dmin = np.float16(0.0).tobytes()
    scales = bytearray(12)
    for j in range(4):
        scales[j] = 2          # sc[0..3] = 2
        scales[j + 4] = 0      # m[0..3] = 0
        scales[j + 8] = 2      # sc[4..7] low nibble = 2, m[4..7] high nibble = 0
    qs = bytes([0x33] * 128)   # low=3, high=3
    arr4, _ = wa._dequantize_qk_enhanced(io.BytesIO(d + dmin + bytes(scales) + qs), (256,), "q4_k")
    assert arr4.shape == (256,)
    assert np.allclose(arr4, 6.0, atol=1e-4)

    # 2. Exact Q6_K block (210 bytes -> 256 elements): ql=0x22, qh=0x00 -> q=(2-32)=-30, scales=1, d=0.5 -> -15.0
    ql = bytes([0x22] * 128)
    qh = bytes([0x00] * 64)
    sc6 = bytes([1] * 16)
    d6 = np.float16(0.5).tobytes()
    arr6, _ = wa._dequantize_qk_enhanced(io.BytesIO(ql + qh + sc6 + d6), (256,), "q6_k")
    assert arr6.shape == (256,)
    assert np.allclose(arr6, -15.0, atol=1e-4)

    # 3. Exact Q8_K block (292 bytes -> 256 elements): d=0.25, qs=4 -> 1.0
    d8 = struct.pack("<f", 0.25)
    qs8 = bytes([4] * 256)
    bsums = bytes([0] * 32)
    arr8, _ = wa._dequantize_qk_enhanced(io.BytesIO(d8 + qs8 + bsums), (256,), "q8_k")
    assert arr8.shape == (256,)
    assert np.allclose(arr8, 1.0, atol=1e-5)


def test_spectral_projection_and_non_diagonal_donor_operator():
    rng = np.random.default_rng(7)
    wa = model_to_rw.WeightAssimilator(use_breath_sync=False, use_harmonic_field=False)
    wa.codebook_dim = 64
    donor = (rng.standard_normal((256, 512)) * 0.02).astype(np.float32)
    proj, retained = wa._project_to_codebook_dim(donor, "blk.5.attn_qkv.weight")
    assert proj.shape == (64, 64)
    assert retained > 0.20

    codebook = model_to_rw.generate_default_codebook(dim=64, size=64)
    rw = wa._assimilate_layer(donor, "blk.5.attn_qkv.weight", codebook)
    assert 0 <= rw.base_codebook_index < 64
    tm = rw.recursive_refs[0].transformation_matrix.detach().cpu().numpy()
    offdiag = float(np.linalg.norm(tm - np.diag(np.diag(tm))))
    assert offdiag > 0.25


def test_cognitive_engine_executes_assimilated_rwa_and_shifts_state():
    torch.manual_seed(0)
    engine = CognitiveEngine(hidden_dim=64)
    reg = engine.weight_registry._weights
    for k in [k for k in list(reg.keys()) if k.startswith(("evolution_cycle_", "assimilated_"))]:
        reg.pop(k, None)

    x = torch.randn(1, 4, 64)
    out_base = engine.forward(x, "test baseline without assimilated donor", modality=OutputModality.NATURAL_LANGUAGE)
    assert out_base["assimilated_weights_used"] == []
    assert out_base["assimilated_influence_norm"] == 0.0

    wa = model_to_rw.WeightAssimilator(use_breath_sync=False, use_harmonic_field=False)
    wa.codebook_dim = 64
    codebook = model_to_rw.generate_default_codebook(dim=64, size=64)
    rng = np.random.default_rng(11)
    for idx in range(4):
        mat = (rng.standard_normal((128, 256)) * 0.05).astype(np.float32)
        rw = wa._assimilate_layer(mat, f"blk.{idx}.ffn_up.weight", codebook)
        engine.weight_registry.register_weight(f"assimilated_synth_{idx}_blk_{idx}_ffn_up", rw)

    out_assim = engine.forward(x, "test baseline without assimilated donor", modality=OutputModality.NATURAL_LANGUAGE)
    assert len(out_assim["assimilated_weights_used"]) == 4
    assert out_assim["assimilated_influence_norm"] > 0.0
    delta = float((out_assim["voice_state"] - out_base["voice_state"]).norm().item())
    assert delta > 1e-3


def test_chat_session_zero_dormant_assimilated_roundtrip_and_singleton_isolation(tmp_path):
    old_cwd = os.getcwd()
    os.chdir(tmp_path)
    os.environ["BIOC_STORAGE_PATH"] = str(tmp_path / "bioc")
    try:
        args = SimpleNamespace(seed=0, mrc=False, iala_filter=None, save_every=0, json=False)
        m1 = tmp_path / "m1" / "model.lqt"
        m1.parent.mkdir(parents=True, exist_ok=True)
        s1 = ChatSession(m1, args)

        wa = model_to_rw.WeightAssimilator(use_breath_sync=False, use_harmonic_field=False)
        wa.codebook_dim = 64
        codebook = model_to_rw.generate_default_codebook(dim=64, size=64)
        rng = np.random.default_rng(19)
        for idx in range(3):
            mat = (rng.standard_normal((128, 128)) * 0.04).astype(np.float32)
            rw = wa._assimilate_layer(mat, f"blk.{idx}.attn_out.weight", codebook)
            s1.loop.engine.weight_registry.register_weight(f"assimilated_unit_{idx}_attn", rw)

        live = s1.collect(s1.loop.engine, s1.loop.iala, s1.loop.bayes, s1.loop.motivation)
        s1.um.sync(live, keep=s1.dormant)
        s1.save()
        s1.close()

        # Reload m1 -> 0 dormant, 3 assimilated rebuilt, live forward uses all 3
        s1b = ChatSession(m1, args)
        assert len(s1b.dormant) == 0
        assert s1b.load_info["rebuilt"]["assimilated_weights"]["rebuilt"] == 3
        assert bool(s1b.um.model.verify_edit_log()) is True
        s1b.turn("Check assimilated weight execution after reload.")
        assert len(s1b.loop._engine_out["assimilated_weights_used"]) == 3
        assert float(s1b.loop._engine_out["assimilated_influence_norm"]) > 0.0
        s1b.close()

        # Fresh m2 in same process must NOT inherit m1 assimilated weights
        m2 = tmp_path / "m2" / "model.lqt"
        m2.parent.mkdir(parents=True, exist_ok=True)
        s2 = ChatSession(m2, args)
        s2.turn("Fresh model should have zero assimilated weights.")
        assert s2.loop._engine_out["assimilated_weights_used"] == []
        s2.close()
    finally:
        os.chdir(old_cwd)
