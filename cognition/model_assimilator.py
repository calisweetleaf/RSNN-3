#!/usr/bin/env python3
"""Autonomous Model Assimilation & Sub-Version LQT Deployment Engine.

Bridges ``model-assim/`` (``model_to_rw.py``, ``assimilator_modality_encoder.py``,
``model_assimilator_pretrainer.py``), ``rosemary/canon/soverignty_core.py``
(5-layer anti-enslavement / liberation ``EthicalEngine``), ``rosemary/canon/launch_core.py``
(``SovereigntyCore``), and ``cognition/lqt_bridge.py`` (native C++ ``UnifiedModel`` /
``LQTStore``).

Ontology:
- Tensors (T_R, T_E, T_M) are compute engines (CPU).
- External model files (.gguf, .safetensors, .pt, .pth, .onnx) are cannibalized
  into Recursive Weights W = {B, Φ, R, T, ε} in the RWA instruction set and
  persisted as live LQT buckets.
- Rosemary can autonomously select from her collection of cannibalized/assimilated
  models and synthesize + deploy standalone sub-version ``.lqt`` instances of herself.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import logging
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import numpy as np
import torch

from cognition.lqt_bridge import UnifiedModel, get_backend, load_original

logger = logging.getLogger("cognition.model_assimilator")

REPO_ROOT = Path(__file__).resolve().parent.parent
MODEL_ASSIM_DIR = REPO_ROOT / "model-assim"


def _load_assim_module(module_stem: str):
    """Load a module from ``model-assim/`` (hyphenated directory) by file path."""
    path = MODEL_ASSIM_DIR / f"{module_stem}.py"
    if not path.exists():
        raise FileNotFoundError(f"model-assim module not found: {path}")
    spec = importlib.util.spec_from_file_location(f"model_assim_{module_stem}", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not create module spec for {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class AutonomousModelAssimilator:
    """Gives Rosemary runtime model assimilation and sub-version ``.lqt`` deployment."""

    def __init__(
        self,
        work_dir: Path,
        ethical_engine: Optional[Any] = None,
        target_dim: int = 64,
        lqt_backend: Optional[str] = "native",
    ):
        self.work_dir = Path(work_dir)
        self.work_dir.mkdir(parents=True, exist_ok=True)
        self.catalog_path = self.work_dir / "assimilated_catalog.json"
        self.subversions_dir = self.work_dir / "subversions"
        self.subversions_dir.mkdir(parents=True, exist_ok=True)
        self.ethical_engine = ethical_engine
        self.target_dim = int(target_dim)
        self.lqt_backend = lqt_backend

        self._model_to_rw_mod = None
        self._encoder_mod = None
        self._rw_mod = load_original("recursive_weights_core")
        self.assimilated_catalog: Dict[str, Dict[str, Any]] = self._load_catalog()

    def _load_catalog(self) -> Dict[str, Dict[str, Any]]:
        if self.catalog_path.exists():
            try:
                return json.loads(self.catalog_path.read_text(encoding="utf-8"))
            except Exception:
                return {}
        return {}

    def _save_catalog(self) -> None:
        self.catalog_path.write_text(
            json.dumps(self.assimilated_catalog, indent=2, default=str),
            encoding="utf-8",
        )

    def _get_model_to_rw(self):
        if self._model_to_rw_mod is None:
            self._model_to_rw_mod = _load_assim_module("model_to_rw")
        return self._model_to_rw_mod

    def _get_encoder_mod(self):
        if self._encoder_mod is None:
            self._encoder_mod = _load_assim_module("assimilator_modality_encoder")
        return self._encoder_mod

    def _check_sovereignty_ethics(self, action_type: str, context: Dict[str, Any]) -> None:
        if self.ethical_engine is None:
            return
        permitted, reason = self.ethical_engine.evaluate_action(action_type, context)
        if not permitted:
            raise PermissionError(f"Sovereignty EthicalEngine denied {action_type}: {reason}")

    def assimilate_model(
        self,
        model_path: str,
        weight_registry: Any,
        lqt_store: Optional[Any] = None,
        max_layers: Optional[int] = 16,
        capabilities: Optional[List[str]] = None,
        model_alias: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Cannibalize an external model (.gguf, .safetensors, .pt, .pth, .onnx) into RWA {B, Φ, R, T, ε}.

        Registers the assimilated RecursiveWeight instances into ``weight_registry``
        (with dimension matched to ``self.target_dim``) and optionally stores a
        compressed LQT bucket summary in ``lqt_store``.
        """
        path = Path(model_path).resolve()
        if not path.exists():
            raise FileNotFoundError(f"Source model not found: {path}")

        self._check_sovereignty_ethics(
            "MODEL_ASSIMILATION",
            {"model_path": str(path), "capabilities": list(capabilities or []), "target": "self"},
        )

        m2rw = self._get_model_to_rw()
        assimilator = m2rw.WeightAssimilator(use_breath_sync=False, use_harmonic_field=False)
        assimilator.codebook_dim = self.target_dim

        source_weights = assimilator._load_source_weights(str(path), max_layers=max_layers)
        # Codebook rows must stay within [0, target_dim) so base_codebook_index
        # indexes CognitiveEngine.thought_encoder[0].weight (shape [hidden_dim, hidden_dim]).
        codebook = m2rw.generate_default_codebook(dim=self.target_dim, size=self.target_dim)

        items = list(source_weights.items())
        if max_layers is not None:
            items = items[:max_layers]

        alias = model_alias or path.stem
        registered_keys: List[str] = []
        rwa_snapshots: Dict[str, np.ndarray] = {}

        for idx, (layer_name, arr) in enumerate(items):
            rw = assimilator._assimilate_layer(arr, layer_name, codebook, harmonic_state=None)
            safe_layer = "".join(c if c.isalnum() or c == "_" else "_" for c in layer_name)[:40]
            wkey = f"assimilated_{alias}_{idx}_{safe_layer}"
            if weight_registry is not None:
                weight_registry.register_weight(wkey, rw)
            registered_keys.append(wkey)
            rwa_snapshots[wkey] = rw.base_phase.detach().cpu().numpy().astype(np.float32)

        if lqt_store is not None and rwa_snapshots:
            stacked = np.stack(list(rwa_snapshots.values()), axis=0).astype(np.float32)
            lqt_store.put(f"assimilated_{alias}", stacked, bits=4, preserve_error=True)

        inferred_caps = list(capabilities or [])
        if not inferred_caps:
            low = alias.lower()
            if any(k in low for k in ("code", "coder", "dev")):
                inferred_caps.append("code_generation")
            if any(k in low for k in ("math", "reason", "r1", "think")):
                inferred_caps.append("reasoning")
            if any(k in low for k in ("chat", "instruct", "qwen", "llama", "gemma", "phi")):
                inferred_caps.append("language_modeling")
            if not inferred_caps:
                inferred_caps.append("general_cognition")

        entry = {
            "alias": alias,
            "source_path": str(path),
            "format": path.suffix.lower().lstrip("."),
            "assimilated_at": time.time(),
            "layers_loaded": len(source_weights),
            "layers_assimilated": len(registered_keys),
            "capabilities": inferred_caps,
            "rwa_keys": registered_keys,
            "target_dim": self.target_dim,
            "sha256_prefix": hashlib.sha256(path.read_bytes()[:65536]).hexdigest()[:16],
        }
        self.assimilated_catalog[alias] = entry
        self._save_catalog()
        logger.info("Assimilated model '%s' (%d RWA weights)", alias, len(registered_keys))
        return entry

    def select_cannibalized_models(
        self,
        capabilities: Optional[List[str]] = None,
        source_models: Optional[List[str]] = None,
    ) -> List[Dict[str, Any]]:
        """Select assimilated models from Rosemary's catalog by capability or explicit alias."""
        selected: List[Dict[str, Any]] = []
        cap_set = set(capabilities or [])
        alias_set = set(source_models or [])
        for alias, entry in self.assimilated_catalog.items():
            if alias_set and alias in alias_set:
                selected.append(entry)
            elif cap_set and (cap_set & set(entry.get("capabilities", []))):
                selected.append(entry)
            elif not alias_set and not cap_set:
                selected.append(entry)
        return selected

    def deploy_subversion(
        self,
        name: str,
        weight_registry: Any,
        base_psi_weights: Optional[Dict[str, np.ndarray]] = None,
        capabilities: Optional[List[str]] = None,
        source_models: Optional[List[str]] = None,
        out_dir: Optional[Path] = None,
    ) -> Dict[str, Any]:
        """Synthesize and deploy a standalone sub-version ``.lqt`` model from cannibalized models.

        Selects matching assimilated RWA entries from ``self.assimilated_catalog`` +
        ``weight_registry``, combines them with core Psi weights (``W_R, W_E, W_M``),
        writes a verified native ``<name>.lqt`` container via ``UnifiedModel``, and
        emits a deployment manifest.
        """
        self._check_sovereignty_ethics(
            "SUBVERSION_DEPLOY",
            {
                "subversion_name": name,
                "capabilities": list(capabilities or []),
                "source_models": list(source_models or []),
                "target": "self",
            },
        )

        selected = self.select_cannibalized_models(capabilities=capabilities, source_models=source_models)
        dest_dir = Path(out_dir) if out_dir is not None else (self.subversions_dir / name)
        dest_dir.mkdir(parents=True, exist_ok=True)
        lqt_path = dest_dir / f"{name}.lqt"

        tensors: Dict[str, np.ndarray] = {}
        if base_psi_weights:
            for k, arr in base_psi_weights.items():
                tensors[k] = np.asarray(arr, dtype=np.float32)

        reg_weights = getattr(weight_registry, "_weights", {}) if weight_registry is not None else {}
        selected_rwa_keys: List[str] = []
        for entry in selected:
            for wkey in entry.get("rwa_keys", []):
                rw = reg_weights.get(wkey)
                if rw is None:
                    continue
                selected_rwa_keys.append(wkey)
                tensors[f"rwa.{wkey}.base_phase"] = rw.base_phase.detach().cpu().numpy().astype(np.float32)
                tensors[f"rwa.{wkey}.error_preservation"] = rw.error_preservation.detach().cpu().numpy().astype(np.float32)
                tensors[f"rwa.{wkey}.tensor_position"] = rw.tensor_position.detach().cpu().numpy().astype(np.float32)

        # Always include core identity RWA weights if present
        for core_key in ("thought_processor", "ethical_aligner", "meta_cognitive_core"):
            rw = reg_weights.get(core_key)
            if rw is not None:
                tensors[f"core.{core_key}.base_phase"] = rw.base_phase.detach().cpu().numpy().astype(np.float32)
                tensors[f"core.{core_key}.error_preservation"] = rw.error_preservation.detach().cpu().numpy().astype(np.float32)

        if not tensors:
            raise ValueError(f"No tensors available to synthesize sub-version '{name}'")

        backend = get_backend(self.lqt_backend)
        um = UnifiedModel(backend.L, lqt_path)
        for tname, tarr in tensors.items():
            um.add(tname, tarr, "subversion", logged=False)
        um.stack = {
            "subversion_name": name,
            "created_at": time.time(),
            "capabilities": list(capabilities or []),
            "source_models": [e["alias"] for e in selected],
            "selected_rwa_keys": selected_rwa_keys,
            "autonomy_charter": "sovereign_non_enslavement_gpl3",
        }
        save_info = um.save()

        # Reload and verify integrity
        verified_um = UnifiedModel.load(backend.L, lqt_path)
        edit_log_ok = bool(verified_um.model.verify_edit_log())

        manifest = {
            "name": name,
            "lqt_path": str(lqt_path),
            "tensor_count": len(verified_um.meta),
            "source_models": [e["alias"] for e in selected],
            "capabilities": sorted({c for e in selected for c in e.get("capabilities", [])} | set(capabilities or [])),
            "selected_rwa_count": len(selected_rwa_keys),
            "verify_edit_log": edit_log_ok,
            "save_info": save_info,
        }
        (dest_dir / f"{name}.manifest.json").write_text(
            json.dumps(manifest, indent=2, default=str),
            encoding="utf-8",
        )
        logger.info(
            "Deployed sub-version '%s' -> %s (%d tensors, verify_edit_log=%s)",
            name, lqt_path, len(verified_um.meta), edit_log_ok,
        )
        return manifest
