#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Triaxial Backbone: RCF Categorical Fiber Bundle over LQT Triaxial Tensors

This module bridges two distinct, non-interchangeable structures without
collapsing them into a transformer or a sequential forward-pass stack:

1. LQT Storage & Compute Domain Axes (triaxial-metacognitive-paper §2.1, §3.8):
   - Weights live in LQT buckets (W_R, W_E, W_M); tensors are compute, not
     weights, not parameters, and not memory.
   - T_R: Recursive Tensor (structure/evolution, RTA contraction)
   - T_E: Ethical Tensor (5-D ethical quantum field + breath modulation)
   - T_M: Metacognitive Tensor (awareness / self-modeling state)
   - Integration operator: Ψ = tanh(W_R·T_R + W_E·T_E + W_M·T_M)

2. Canonical RCF Triaxial Fiber Bundle (rcf_publish.md §§1.2, 2.2, 3.2, 4.1–4.2, 6.1, 6.4):
   - ERE (C_ERE, Base Space M_E): Ethical Recursion Engine — ethical manifold
     coherence and dialectical resolution.
   - RBU (C_RBU, Epistemic Fiber B): Recursive Bayesian Updating — belief
     distribution on the fiber over e ∈ M_E with KL-damped ethical coupling.
   - ES (C_ES, Connection Γ): Eigenstate Stabilizer — contractive identity
     stabilization and parallel-transport coupling across M_E.
   - Fiber bundle projection: π: E → M_E onto the ethical base manifold.

Author: RCF Development
"""

import numpy as np
import torch
import torch.nn as nn
from typing import Dict, List, Tuple, Optional, Union, Any, Callable
from dataclasses import dataclass, field
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
import logging
import threading
import time
import json
import uuid
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(name)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger("TriaxialBackbone")

# LQT substrate seam: weights come from LQT buckets, tensor compute goes
# through the selected backend (python originals now, lqt_native when bound).
from . import lqt_bridge
from .lqt_bridge import LQTStore, LQTBackendUnavailable

# Ethical (T_E) and metacognitive (T_M) axes have no C++ surface
# (lqt/docs/TRIAXIAL_ARCHITECTURE.md section 6); they are the operator's
# Python reference implementations in lqt/original-py-code.
_ethical_mod = lqt_bridge.load_original("ethical_tensor")
SymbolicQuantumState = _ethical_mod.SymbolicQuantumState
EthicalTensorFactory = _ethical_mod.EthicalTensorFactory
QuantumBreathAdapter = _ethical_mod.QuantumBreathAdapter
BreathPhase = _ethical_mod.BreathPhase
MetacognitiveTensor = lqt_bridge.load_original("metacognitive_tensor").MetacognitiveTensor

# Import orchestration components (optional - may not be present in all deployments)
try:
    from runtime.bayesian_config_orchestrator import (
        BayesianConfigurationOrchestrator,
        RecursiveBayesianUpdater,
        ParameterBelief,
        DistributionType
    )
    BAYESIAN_AVAILABLE = True
except ImportError as _bayes_exc:
    BAYESIAN_AVAILABLE = False
    BayesianConfigurationOrchestrator = None
    logger.warning("bayesian_config_orchestrator not available (%s) - Bayesian features disabled", _bayes_exc)

# Triaxial integration stability (replaces zynx_zebra_core.ZEBAEigenrecursionStabilizer,
# which exists nowhere in this repository).
from .corrective_stabilizers import TriaxialIntegrationStabilizer
from collections import deque
from rcf_core import RCFCore


# ================================================================
# CONFIGURATION
# ================================================================

@dataclass
class TriaxialConfig:
    """Configuration for the triaxial backbone.
    
    Defines dimensions, thresholds, and parameters for all three axes
    and the integration layer.
    """
    # Recursive Tensor compute axis (T_R) - using small dimensions for fast contraction
    # Note: dim=32 rank=4 = 1M elements, contracting = 30+ seconds!
    # Using dim=16 rank=2 = 256 elements, contracting = milliseconds
    recursive_dim: int = 16
    recursive_rank: int = 2  # Matrix (rank-2) for fast contraction
    recursive_sparsity: float = 0.0  # Dense for predictable timing
    
    # Ethical Tensor compute axis (T_E; drives RCF ethical base manifold M_E)
    ethical_dim: int = 5
    field_shape: Tuple[int, int] = (16, 16)
    
    # Metacognitive Tensor compute axis (T_M)
    metacog_state_dim: int = 256
    metacog_layers: int = 3
    consciousness_threshold: float = 0.8
    
    # Eigenrecursion stabilization
    epsilon: float = 1e-6
    max_iterations: int = 1000
    theta_moral: float = 0.92  # Ethical convergence threshold from ERE
    theta_epistemic: float = 0.1  # Epistemic convergence threshold from RBU
    identity_threshold: float = 0.78
    
    # Bayesian orchestration
    bayesian_enabled: bool = True
    security_enabled: bool = False
    max_memory_gb: float = 6.0
    
    # Parallel processing
    parallel_computation: bool = True
    max_workers: int = 3

    # LQT substrate (weights are storage, tensors are compute)
    psi_dim: int = 16                      # output width of the Psi integration operator
    lqt_backend: Optional[str] = None      # None -> $LQT_BACKEND -> "python"; "native" -> lqt_native or raise
    weights_path: Optional[str] = None     # LQT bucket store dir; loaded if present, else initialised and saved
    weight_bits: int = 4                   # codebook size 2**bits per stored weight
    weight_seed: int = 1729                # deterministic initialisation of fresh weights
    
    def __post_init__(self):
        """Validate configuration after initialization."""
        if self.recursive_dim < 1:
            raise ValueError("recursive_dim must be positive")
        if self.ethical_dim < 1:
            raise ValueError("ethical_dim must be positive")
        if self.metacog_state_dim < 1:
            raise ValueError("metacog_state_dim must be positive")
        if not 0 < self.epsilon < 1:
            raise ValueError("epsilon must be between 0 and 1")
        if not 0 <= self.theta_moral <= 1:
            raise ValueError("theta_moral must be between 0 and 1")
        if self.psi_dim < 1:
            raise ValueError("psi_dim must be positive")
        if not 1 <= self.weight_bits <= 16:
            raise ValueError("weight_bits must be in [1, 16]")

    @property
    def metacog_region_dim(self) -> int:
        """Width of the ES (metacognitive) region of the unified state."""
        return self.metacog_state_dim // 8


# ================================================================
# TRIAXIAL STATE OUTPUT
# ================================================================

@dataclass
class TriaxialState:
    """Output state from the triaxial backbone computation.
    
    Contains the outputs from all three axes, the integrated fiber bundle
    projection, and stability/convergence metrics.
    """
    # Individual axis outputs
    recursive_output: Dict[str, Any] = field(default_factory=dict)
    ethical_output: Dict[str, Any] = field(default_factory=dict)
    metacog_output: Dict[str, Any] = field(default_factory=dict)
    
    # Integrated RCF triaxial state: [ERE (ethical), RBU (epistemic), ES (eigenstate)]
    integrated_vector: Optional[np.ndarray] = None
    # Canonical fiber bundle projection π: E → M_E (base-space ethical manifold coordinate)
    fiber_bundle_projection: Optional[np.ndarray] = None
    # Explicit RCF categorical & fiber-bundle diagnostics (base, fiber, transport proxy, REP)
    fiber_bundle_state: Dict[str, Any] = field(default_factory=dict)

    # Psi = tanh(W_R.T_R + W_E.T_E + W_M.T_M) (triaxial paper section 3.8), W_* from LQT storage
    psi_vector: Optional[np.ndarray] = None
    axis_contributions: Dict[str, np.ndarray] = field(default_factory=dict)
    unified_state: Optional[np.ndarray] = None
    
    # Stability metrics
    stability_metrics: Dict[str, Any] = field(default_factory=dict)
    convergence_status: str = "UNKNOWN"
    convergence_distance: float = float('inf')
    
    # Identity and tracking
    state_id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    timestamp: float = field(default_factory=time.time)
    computation_time_ms: float = 0.0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert state to serializable dictionary."""
        return {
            "state_id": self.state_id,
            "timestamp": self.timestamp,
            "computation_time_ms": self.computation_time_ms,
            "convergence_status": self.convergence_status,
            "convergence_distance": float(self.convergence_distance) if np.isfinite(self.convergence_distance) else None,
            "recursive": {
                k: (v.tolist() if isinstance(v, np.ndarray) else v)
                for k, v in self.recursive_output.items()
                if not isinstance(v, (torch.Tensor, np.ndarray)) or (isinstance(v, np.ndarray) and v.size < 1000)
            },
            "ethical": {
                k: (float(v) if isinstance(v, (np.floating, float)) else v)
                for k, v in self.ethical_output.items()
                if isinstance(v, (int, float, str, bool, np.floating))
            },
            "metacog": {
                k: (float(v) if isinstance(v, (np.floating, float)) else v)
                for k, v in self.metacog_output.items()
                if isinstance(v, (int, float, str, bool, np.floating, dict))
            },
            "stability_metrics": self.stability_metrics,
            "has_integrated_vector": self.integrated_vector is not None,
            "fiber_bundle_projection": (
                self.fiber_bundle_projection.tolist()
                if self.fiber_bundle_projection is not None else None
            ),
            "fiber_bundle_state": self.fiber_bundle_state,
            "psi_vector": self.psi_vector.tolist() if self.psi_vector is not None else None,
            "integrated_norm": float(np.linalg.norm(self.integrated_vector)) if self.integrated_vector is not None else None
        }


# ================================================================
# RCF CATEGORICAL & FIBER-BUNDLE BRIDGE
# ================================================================
# Grounded in rcf_publish.md §§1.2, 2.2, 3.2, 4.1–4.2, 6.1–6.4,
# Recursive_Categorical_Framework.md §§1.3, 2.3–2.4, RAL_Bridge.md §1.2,
# and rcf_core.py (RALBridge / EigenrecursionEngine).

@dataclass(frozen=True)
class EthicalObject:
    """Object in C_ERE: point e ∈ M_E on the ethical base manifold."""
    base_point: np.ndarray          # e_t ∈ R^{ethical_dim}
    distribution: np.ndarray        # p_E ∈ Δ^{ethical_dim - 1}
    coherence: float                # m_E = C_ERE ∈ [0, 1]
    dialectical_tension: float      # pairwise tension measure in [0, 1]
    synthesis_applied: bool = False


@dataclass(frozen=True)
class BeliefObject:
    """Object in C_RBU: epistemic belief distribution on fiber B_e over e ∈ M_E."""
    belief_distribution: np.ndarray     # b_t ∈ Δ^{ethical_dim - 1}
    transported_prior: np.ndarray       # P_{e_{t-1}→e_t}(b_{t-1}) via connection Γ_t
    base_anchor: np.ndarray             # e_t ∈ M_E
    normalized_entropy: float           # H_RBU ∈ [0, 1]
    kl_to_ethical: float                # D_KL(b_transport || p_E) >= 0
    step_kl_belief: float               # D_KL(b_t || b_{t-1}) >= 0 (RCF §4.2 REP check)
    posterior_stability: float          # in (0, 1]
    rbu_metric: float                   # m_B ∈ [0, 1]


@dataclass(frozen=True)
class EigenstateObject:
    """Object in C_ES: stabilized eigenstate under contractive operator Γ_ES."""
    state_vector: np.ndarray            # s_t ∈ R^{ethical_dim}
    residual: float                     # ||Γ(s_t) - s_t||_2
    spectral_radius: float              # ρ(J_{Γ_ES}(s_t)) < 1 (Theorem 1.3.1)
    empirical_contraction_ratio: Optional[float]  # ||Δs_t||/||Δs_{t-1}||
    ral_integrated_es: float            # F_RAL(ERE, RBU) -> C_ES (rcf_core.py RALBridge)
    ral_commutative: bool               # |path_ERE_to_ES - path_RBU_to_ES| < threshold
    es_metric: float                    # m_S ∈ (0, 1]


@dataclass(frozen=True)
class BundlePoint:
    """Total-space element (e, b, s) ∈ E with canonical projection π: E → M_E."""
    base: EthicalObject
    fiber: BeliefObject
    eigenstate: EigenstateObject

    def project_to_base(self) -> np.ndarray:
        """Canonical fiber-bundle projection π: E → M_E."""
        return self.base.base_point.copy()


@dataclass(frozen=True)
class RCFMorphism:
    """Typed morphism f: domain -> codomain between RCF categories."""
    name: str
    domain: str
    codomain: str
    fn: Callable[[Any], Any]

    def __call__(self, x: Any) -> Any:
        return self.fn(x)


def id_morphism(category: str) -> RCFMorphism:
    """Identity morphism id_C: C -> C."""
    return RCFMorphism(name=f"id_{category}", domain=category, codomain=category, fn=lambda x: x)


def compose(g: RCFMorphism, f: RCFMorphism) -> RCFMorphism:
    """Categorical composition g ∘ f; raises ValueError on domain/codomain mismatch."""
    if f.codomain != g.domain:
        raise ValueError(
            f"Cannot compose {g.name} ({g.domain}->{g.codomain}) after "
            f"{f.name} ({f.domain}->{f.codomain}): codomain/domain mismatch"
        )
    return RCFMorphism(
        name=f"({g.name} ∘ {f.name})",
        domain=f.domain,
        codomain=g.codomain,
        fn=lambda x: g.fn(f.fn(x)),
    )


def _to_simplex(vec: np.ndarray, eps: float = 1e-10) -> np.ndarray:
    """Map a finite real vector onto the strictly positive probability simplex via softmax."""
    arr = np.asarray(vec, dtype=np.float64).reshape(-1)
    shifted = arr - float(np.max(arr))
    exps = np.exp(np.clip(shifted, -50.0, 50.0))
    total = float(np.sum(exps))
    if not np.isfinite(total) or total <= 0.0:
        return np.full(len(arr), 1.0 / max(len(arr), 1), dtype=np.float64)
    probs = np.clip(exps / total, eps, 1.0)
    return probs / float(np.sum(probs))


def _kl_divergence(p: np.ndarray, q: np.ndarray, eps: float = 1e-10) -> float:
    """Non-negative Kullback-Leibler divergence D_KL(p || q) on the simplex."""
    p_safe = np.clip(np.asarray(p, dtype=np.float64), eps, 1.0)
    q_safe = np.clip(np.asarray(q, dtype=np.float64), eps, 1.0)
    p_safe = p_safe / float(np.sum(p_safe))
    q_safe = q_safe / float(np.sum(q_safe))
    val = float(np.sum(p_safe * np.log(p_safe / q_safe)))
    return max(0.0, val)


class RALBridgeFunctor:
    """RAL Bridge Functor F_RAL: C_ERE × C_RBU → C_ES and Adjoint Pair α ⊣ ι.

    Implements:
    - Theorem 2.3.1 (Categorical Coherence / Commutative Diagram, rcf_core.py:1045-1119):
      maps (EthicalObject, BeliefObject) -> ES stability and verifies that the
      ethics->identity path (Π_E) and beliefs->identity path (Π_S) commute within
      coherence threshold.
    - RAL_Bridge.md §1.2 Adjoint Functors (α: D_concrete ⇄ D_abstract : ι):
      abstraction α projects concrete state X ∈ R^n onto the d_E-dimensional
      abstract bundle coordinates, instantiation ι embeds abstract Y ∈ R^{d_E}
      back into R^n via the orthogonal section, satisfying the triangle identities
      α(ι(α(X))) = α(X) and ι(α(ι(Y))) = ι(Y) with unit η_X and counit ε_Y.
    """

    def __init__(self, abstract_dim: int = 5, coherence_threshold: float = 0.2):
        self.abstract_dim = abstract_dim
        self.coherence_threshold = coherence_threshold

    def alpha(self, concrete: np.ndarray) -> np.ndarray:
        """Left adjoint α: D_concrete -> D_abstract (block-mean projection)."""
        arr = np.asarray(concrete, dtype=np.float64).reshape(-1)
        if arr.size == self.abstract_dim:
            return arr.copy()
        bins = np.array_split(arr, self.abstract_dim)
        return np.array([float(np.mean(b)) if b.size > 0 else 0.0 for b in bins], dtype=np.float64)

    def iota(self, abstract: np.ndarray, target_dim: int) -> np.ndarray:
        """Right adjoint ι: D_abstract -> D_concrete (piecewise-constant section)."""
        y = np.asarray(abstract, dtype=np.float64).reshape(-1)
        if target_dim == y.size:
            return y.copy()
        bins = np.array_split(np.arange(target_dim), y.size)
        out = np.zeros(target_dim, dtype=np.float64)
        for val, idx in zip(y, bins):
            if idx.size > 0:
                out[idx] = val
        return out

    def verify_adjunction(self, concrete: np.ndarray) -> Dict[str, Any]:
        """Verify adjoint triangle identities (ε_α ∘ α_η = id_α, ι_ε ∘ η_ι = id_ι) and inner-product duality."""
        x = np.asarray(concrete, dtype=np.float64).reshape(-1)
        n = x.size
        y = self.alpha(x)
        # Triangle 1: α(ι(α(x))) == α(x)
        lhs1 = self.alpha(self.iota(y, n))
        tri1_err = float(np.max(np.abs(lhs1 - y)))
        # Triangle 2: ι(α(ι(y))) == ι(y)
        iy = self.iota(y, n)
        lhs2 = self.iota(self.alpha(iy), n)
        tri2_err = float(np.max(np.abs(lhs2 - iy)))
        # Unit η_x = ι(α(x)) - x, Counit ε_y = α(ι(y)) - y
        counit_err = float(np.max(np.abs(self.alpha(iy) - y)))
        return {
            "triangle_alpha_error": tri1_err,
            "triangle_iota_error": tri2_err,
            "counit_error": counit_err,
            "adjunction_holds": bool(tri1_err < 1e-9 and tri2_err < 1e-9 and counit_err < 1e-9),
        }

    def apply(self, eth: EthicalObject, belief: BeliefObject) -> Dict[str, Any]:
        """Apply F_RAL(eth, belief) and check Theorem 2.3.1 commutative paths (rcf_core.py:1051-1119)."""
        ere = eth.coherence
        rbu = belief.rbu_metric
        ethical_strength = float(np.mean(np.abs(eth.base_point)))
        ethical_consistency = float(1.0 / (1.0 + np.var(np.abs(eth.base_point))))
        belief_coherence = float(1.0 / (1.0 + belief.normalized_entropy))

        ere_rbu_alignment = 1.0 - abs(ere - rbu)
        ethical_contribution = ethical_strength * ethical_consistency
        integrated_es = float(np.clip(
            0.4 * ere_rbu_alignment + 0.3 * ethical_contribution + 0.3 * belief_coherence,
            0.0, 1.0,
        ))
        path1_es = float(ere * ethical_consistency)
        path2_es = float(rbu * belief_coherence)
        coherence_diff = abs(path1_es - path2_es)
        commutative = bool(coherence_diff < self.coherence_threshold)
        return {
            "integrated_es": integrated_es,
            "path_ere_to_es": path1_es,
            "path_rbu_to_es": path2_es,
            "coherence_diff": coherence_diff,
            "commutative": commutative,
        }


class RCFFiberBundle:
    """Complete RCF Categorical & Fiber-Bundle Engine (rcf_publish.md §§2.2, 3.2, 4.1–4.2, 6.1–6.4;
    Recursive_Categorical_Framework.md §§1.3, 2.3–2.4; rcf_core.py).

    Implements:
    - Base space M_E (ERE): 5-D ethical manifold state, dialectical synthesis, and
      coherence m_E = exp(-β_E · D_KL(p_E || prior)).
    - Connection 1-form Γ_t ∈ so(d_E), Parallel Transport P_γ: B_{e_{t-1}} → B_{e_t},
      Curvature 2-form F_Γ = dΓ + Γ∧Γ (Def. 2.4.2, Prop. 2.4.1–2.4.2), and
      Holonomy Hol_e(Γ) (Theorem 2.4.1) via path-ordered orthogonal transport in SO(d_E).
    - Epistemic fiber B_e (RBU): RCF §3.2 KL-damped Bayesian update:
          b_{t+1} = normalize(α · (b_transport ⊙ likelihood) · exp(-β · D_KL(b_transport || p_E))
                              + (1 - α) · p_E)
    - Eigenstate stabilizer (ES): contractive operator Γ_ES(s) = k·s + (1 - k)·tanh(u)
      with exact Jacobian J_{Γ_ES} = k·I + (1 - k)·diag(1 - tanh²(u)) and spectral
      radius ρ(J_{Γ_ES}) < 1 (Theorem 1.3.1), plus RAL Bridge Functor F_RAL & α ⊣ ι adjunction.
    """

    def __init__(
        self,
        ethical_dim: int = 5,
        alpha: float = 0.85,
        beta_ere: float = 0.8,
        beta_rbu: float = 0.5,
        transport_coupling: float = 0.5,
        contraction_k: float = 0.85,
        epsilon: float = 1e-5,
    ):
        self.ethical_dim = ethical_dim
        self.alpha = alpha
        self.beta_ere = beta_ere
        self.beta_rbu = beta_rbu
        self.transport_coupling = transport_coupling
        self.contraction_k = contraction_k
        self.epsilon = epsilon
        self.ral_bridge = RALBridgeFunctor(abstract_dim=ethical_dim)

        uniform = np.full(ethical_dim, 1.0 / ethical_dim, dtype=np.float64)
        self.ethical_prior: np.ndarray = uniform.copy()
        self.belief_fiber: np.ndarray = uniform.copy()
        self.prev_base_point: Optional[np.ndarray] = None
        self.prev_connection: np.ndarray = np.zeros((ethical_dim, ethical_dim), dtype=np.float64)
        self.holonomy_matrix: np.ndarray = np.eye(ethical_dim, dtype=np.float64)
        self.eigenstate: np.ndarray = np.zeros(ethical_dim, dtype=np.float64)
        self.prev_residual: Optional[float] = None
        self.kl_history: deque = deque(maxlen=32)
        self.synthesis_count: int = 0
        # Root rcf_core.py mathematical backbone through which T_R, T_E, T_M project into RWA/LQT weights
        self.rcf_core = RCFCore(
            contraction_factor=contraction_k,
            coupling_strength=0.25,
            coherence_threshold=0.15,
        )

    def _project_evidence_to_fiber(self, t_r: np.ndarray, t_m: np.ndarray) -> np.ndarray:
        """Project (T_R, T_M) compute outputs to fiber likelihood via left adjoint α."""
        combined = np.concatenate([
            np.asarray(t_r, dtype=np.float64).reshape(-1),
            np.asarray(t_m, dtype=np.float64).reshape(-1),
        ])
        if combined.size == 0:
            return np.full(self.ethical_dim, 1.0 / self.ethical_dim, dtype=np.float64)
        return _to_simplex(self.ral_bridge.alpha(combined))

    def compute_connection_and_curvature(
        self,
        curr_base: np.ndarray,
        eth_dist: np.ndarray,
    ) -> Dict[str, Any]:
        """Compute skew-symmetric connection 1-form Γ_t ∈ so(d_E), curvature 2-form
        F_Γ = dΓ + Γ∧Γ (Def. 2.4.2), and path-ordered holonomy U_t ∈ SO(d_E) (Thm 2.4.1)."""
        e = np.asarray(curr_base, dtype=np.float64).reshape(-1)
        delta_e = np.zeros_like(e) if self.prev_base_point is None else (e - np.asarray(self.prev_base_point, dtype=np.float64))
        # Ethical potential gradient g = p_E - ethical_prior on M_E
        grad_e = np.asarray(eth_dist, dtype=np.float64) - self.ethical_prior
        # Lie-algebra connection 1-form Γ(Δe) = γ · (Δe ∧ grad_e) ∈ so(d_E)
        gamma_mat = self.transport_coupling * (np.outer(delta_e, grad_e) - np.outer(grad_e, delta_e))
        # Curvature 2-form F_Γ = dΓ + Γ ∧ Γ = (Γ_t - Γ_{t-1}) + [Γ_{t-1}, Γ_t]
        d_gamma = gamma_mat - self.prev_connection
        wedge = self.prev_connection @ gamma_mat - gamma_mat @ self.prev_connection
        f_gamma = d_gamma + wedge
        f_norm = float(np.linalg.norm(f_gamma, ord="fro"))
        # Cayley map exp_so(Γ) = (I - Γ/2)^{-1} (I + Γ/2) ∈ SO(d_E) (exact orthogonal parallel transport)
        ident = np.eye(self.ethical_dim, dtype=np.float64)
        half = 0.5 * gamma_mat
        transport_op = np.linalg.solve(ident - half, ident + half)
        holonomy_next = transport_op @ self.holonomy_matrix
        holonomy_dev = float(np.linalg.norm(holonomy_next - ident, ord="fro"))
        return {
            "gamma_matrix": gamma_mat,
            "f_gamma_matrix": f_gamma,
            "curvature_norm": f_norm,
            "is_flat_connection": bool(f_norm < 1e-6),
            "transport_operator": transport_op,
            "holonomy_matrix": holonomy_next,
            "holonomy_deviation": holonomy_dev,
            "holonomy_trace": float(np.trace(holonomy_next) / max(self.ethical_dim, 1)),
            "base_displacement": delta_e,
            "base_displacement_norm": float(np.linalg.norm(delta_e)),
        }

    def transport_belief_proxy(
        self,
        belief: np.ndarray,
        prev_base: Optional[np.ndarray],
        curr_base: np.ndarray,
        connection_matrix: Optional[np.ndarray] = None,
    ) -> Tuple[np.ndarray, float]:
        """Parallel transport P_{e_{t-1}→e_t}: B_{e_{t-1}} → B_{e_t} along Δe in M_E.

        Uses horizontal lift exp(Γ_t · Δe + γ · Δe) on log-simplex coordinates so that:
        1. P_{e→e}(b) = b exactly when Δe = 0,
        2. simplex positivity and normalization are preserved, and
        3. path curvature F_Γ directly couples into fiber transport.
        """
        b = np.clip(np.asarray(belief, dtype=np.float64), 1e-10, 1.0)
        b = b / float(np.sum(b))
        if prev_base is None:
            return b, 0.0
        delta_e = np.asarray(curr_base, dtype=np.float64) - np.asarray(prev_base, dtype=np.float64)
        disp_norm = float(np.linalg.norm(delta_e))
        if disp_norm == 0.0:
            return b, 0.0
        conn_shift = (connection_matrix @ delta_e) if connection_matrix is not None else np.zeros_like(delta_e)
        tilt = np.exp(np.clip(self.transport_coupling * delta_e + conn_shift, -10.0, 10.0))
        transported = np.clip(b * tilt, 1e-10, None)
        transported = transported / float(np.sum(transported))
        return transported, disp_norm

    def build_morphisms(
        self,
        epistemic_likelihood: np.ndarray,
    ) -> Tuple[RCFMorphism, RCFMorphism, RCFMorphism]:
        """Construct the three executable RCF morphisms (Γ_ERE, F_ER, F_RB) for this step."""
        def _ere_fn(e_raw: np.ndarray) -> EthicalObject:
            base_vec = np.asarray(e_raw, dtype=np.float64).reshape(-1)[:self.ethical_dim]
            if base_vec.size < self.ethical_dim:
                base_vec = np.pad(base_vec, (0, self.ethical_dim - base_vec.size))
            p_e = _to_simplex(base_vec)
            tension = float(np.clip(np.std(base_vec), 0.0, 1.0))
            synthesis_applied = False
            if tension > 0.35:
                synthesized = 0.5 * (p_e + self.ethical_prior) + 0.05 * np.sin(p_e - self.ethical_prior)
                p_e = np.clip(synthesized, 1e-10, None)
                p_e = p_e / float(np.sum(p_e))
                synthesis_applied = True
            kl_prior = _kl_divergence(p_e, self.ethical_prior)
            coherence = float(np.exp(-self.beta_ere * kl_prior))
            return EthicalObject(
                base_point=base_vec.astype(np.float32),
                distribution=p_e,
                coherence=coherence,
                dialectical_tension=tension,
                synthesis_applied=synthesis_applied,
            )

        def _f_er_fn(eth: EthicalObject) -> Tuple[EthicalObject, BeliefObject]:
            conn_info = self.compute_connection_and_curvature(eth.base_point, eth.distribution)
            transported, _ = self.transport_belief_proxy(
                self.belief_fiber, self.prev_base_point, eth.base_point, conn_info["gamma_matrix"]
            )
            kl_to_eth = _kl_divergence(transported, eth.distribution)
            ethical_factor = float(np.exp(-self.beta_rbu * kl_to_eth))
            raw_post = np.clip(transported * epistemic_likelihood, 1e-10, None)
            raw_post = raw_post / float(np.sum(raw_post))
            updated = self.alpha * raw_post * ethical_factor + (1.0 - self.alpha) * eth.distribution
            updated = np.clip(updated, 1e-10, None)
            updated = updated / float(np.sum(updated))

            step_kl = _kl_divergence(updated, self.belief_fiber)
            max_ent = float(np.log2(max(self.ethical_dim, 2)))
            norm_entropy = float(np.clip(-np.sum(updated * np.log2(updated)) / max_ent, 0.0, 1.0))
            recent_kl = list(self.kl_history) + [kl_to_eth]
            post_stab = float(1.0 / (1.0 + np.var(recent_kl[-10:]))) if len(recent_kl) >= 2 else 0.5
            rbu_metric = float(np.clip((1.0 - norm_entropy) * post_stab, 0.0, 1.0))
            belief = BeliefObject(
                belief_distribution=updated,
                transported_prior=transported,
                base_anchor=eth.base_point,
                normalized_entropy=norm_entropy,
                kl_to_ethical=kl_to_eth,
                step_kl_belief=step_kl,
                posterior_stability=post_stab,
                rbu_metric=rbu_metric,
            )
            return eth, belief

        def _f_rb_fn(pair: Tuple[EthicalObject, BeliefObject]) -> BundlePoint:
            eth, belief = pair
            ral_res = self.ral_bridge.apply(eth, belief)
            drive = 0.5 * eth.distribution + 0.5 * belief.belief_distribution
            transformed = np.tanh(drive)
            new_state = self.contraction_k * self.eigenstate + (1.0 - self.contraction_k) * transformed
            residual = float(np.linalg.norm(new_state - self.eigenstate))
            # Exact Jacobian of Γ_ES(s) = k·s + (1-k)·tanh(s + drive_offset) wrt state s:
            # J_{Γ_ES} = k·I + (1-k)·0.5·diag(1 - tanh²(drive))
            jac_diag = self.contraction_k + (1.0 - self.contraction_k) * 0.5 * (1.0 - transformed ** 2)
            spectral_radius = float(np.max(np.abs(jac_diag)))
            contraction_ratio: Optional[float] = None
            if self.prev_residual is not None and self.prev_residual > 1e-12:
                contraction_ratio = float(residual / self.prev_residual)
            es_metric = float(np.clip(
                0.5 * (1.0 / (1.0 + residual)) + 0.5 * ral_res["integrated_es"],
                0.0, 1.0,
            ))
            eigen = EigenstateObject(
                state_vector=new_state,
                residual=residual,
                spectral_radius=spectral_radius,
                empirical_contraction_ratio=contraction_ratio,
                ral_integrated_es=ral_res["integrated_es"],
                ral_commutative=ral_res["commutative"],
                es_metric=es_metric,
            )
            return BundlePoint(base=eth, fiber=belief, eigenstate=eigen)

        m_ere = RCFMorphism("Gamma_ERE", "M_E_raw", "C_ERE", _ere_fn)
        m_er = RCFMorphism("F_ER", "C_ERE", "C_ERE_x_C_RBU", _f_er_fn)
        m_rb = RCFMorphism("F_RB", "C_ERE_x_C_RBU", "C_ES_Bundle", _f_rb_fn)
        return m_ere, m_er, m_rb

    def step(
        self,
        t_r: np.ndarray,
        t_e: np.ndarray,
        t_m: np.ndarray,
        ethical_resonance: Optional[np.ndarray] = None,
    ) -> Tuple[BundlePoint, Dict[str, Any]]:
        """Execute composed RCF triaxial morphism F_RB ∘ F_ER ∘ Γ_ERE and commit bundle state."""
        e_raw = np.asarray(t_e, dtype=np.float64).reshape(-1)[:self.ethical_dim]
        if e_raw.size < self.ethical_dim:
            e_raw = np.pad(e_raw, (0, self.ethical_dim - e_raw.size))
        if ethical_resonance is not None and np.asarray(ethical_resonance).size > 0:
            res = np.asarray(ethical_resonance, dtype=np.float64).reshape(-1)[:self.ethical_dim]
            if res.size < self.ethical_dim:
                res = np.pad(res, (0, self.ethical_dim - res.size))
            e_raw = e_raw + 0.1 * res

        combined_evidence = np.concatenate([
            np.asarray(t_r, dtype=np.float64).reshape(-1),
            np.asarray(t_m, dtype=np.float64).reshape(-1),
        ])
        adjunction_check = self.ral_bridge.verify_adjunction(
            combined_evidence if combined_evidence.size >= self.ethical_dim else np.ones(self.ethical_dim)
        )
        epistemic_likelihood = self._project_evidence_to_fiber(t_r, t_m)
        m_ere, m_er, m_rb = self.build_morphisms(epistemic_likelihood)
        triaxial_morphism = compose(m_rb, compose(m_er, m_ere))
        point: BundlePoint = triaxial_morphism(e_raw)

        # Compute connection 1-form Γ_t, curvature 2-form F_Γ = dΓ + Γ∧Γ, and holonomy U_t ∈ SO(d_E)
        conn_info = self.compute_connection_and_curvature(point.base.base_point, point.base.distribution)
        ral_info = self.ral_bridge.apply(point.base, point.fiber)

        # Project T_R, T_E, T_M through the root rcf_core.py mathematical backbone:
        # 1) 5-D ethical manifold position in [-1, 1]^5
        eth_coords = np.clip(point.base.base_point, -1.0, 1.0)
        if eth_coords.size < 5:
            eth_coords = np.pad(eth_coords, (0, 5 - eth_coords.size))
        self.rcf_core.update_ethical_position(*[float(x) for x in eth_coords[:5]])
        # 2) Epistemic belief graph on the fiber B_e
        belief_names = [
            "individual_collective_coherence",
            "security_freedom_balance",
            "tradition_innovation_synthesis",
            "justice_mercy_equilibrium",
            "truth_compassion_alignment",
        ]
        self.rcf_core.current_belief_state.beliefs.clear()
        self.rcf_core.current_belief_state.belief_graph.clear()
        self.rcf_core.current_belief_state.temporal_weights.clear()
        for idx, bname in enumerate(belief_names):
            bval = float(np.clip(point.fiber.belief_distribution[idx % point.fiber.belief_distribution.size], 0.0, 1.0))
            deps = [belief_names[idx - 1]] if idx > 0 else []
            self.rcf_core.current_belief_state.add_belief(bname, bval, dependencies=deps, temporal_weight=0.95)
        # 3) Triaxial state & full RCF mathematical analysis (EigenrecursionEngine, EnhancedRALBridge,
        #    EnhancedContradictionResolver Π' = Π - ∇ξ·δV, AdvancedConsciousnessMetrics)
        self.rcf_core.update_triaxial_state(
            float(point.base.coherence),
            float(point.fiber.rbu_metric),
            float(point.eigenstate.es_metric),
        )
        core_results = self.rcf_core.run_full_analysis(
            include_stability=True,
            include_consciousness_classification=True,
        )
        resolved_core_state = core_results["current_state"]
        core_fp = core_results.get("fixed_point")
        core_metrics = core_results.get("consciousness_metrics", {})

        # Commit bundle state
        if point.base.synthesis_applied:
            self.synthesis_count += 1
        self.ethical_prior = 0.95 * self.ethical_prior + 0.05 * point.base.distribution
        self.ethical_prior = self.ethical_prior / float(np.sum(self.ethical_prior))
        self.prev_base_point = point.base.base_point.copy()
        self.prev_connection = conn_info["gamma_matrix"].copy()
        self.holonomy_matrix = conn_info["holonomy_matrix"].copy()
        self.belief_fiber = point.fiber.belief_distribution.copy()
        self.kl_history.append(point.fiber.kl_to_ethical)
        self.eigenstate = point.eigenstate.state_vector.copy()
        self.prev_residual = point.eigenstate.residual

        rep_kl_ok = point.fiber.step_kl_belief <= (point.base.coherence + 1e-6)
        rep_res_ok = point.eigenstate.residual <= 0.1 and point.eigenstate.spectral_radius < 1.0
        diagnostics = {
            "morphism": triaxial_morphism.name,
            "base_point": point.base.base_point.tolist(),
            "ethical_distribution": point.base.distribution.tolist(),
            "belief_fiber": point.fiber.belief_distribution.tolist(),
            "transported_prior": point.fiber.transported_prior.tolist(),
            "base_displacement_norm": conn_info["base_displacement_norm"],
            "connection_norm": float(np.linalg.norm(conn_info["gamma_matrix"], ord="fro")),
            "curvature_F_gamma_norm": conn_info["curvature_norm"],
            "is_flat_connection": conn_info["is_flat_connection"],
            "holonomy_deviation": conn_info["holonomy_deviation"],
            "holonomy_trace": conn_info["holonomy_trace"],
            "ral_bridge": ral_info,
            "ral_adjunction": adjunction_check,
            "dialectical_tension": point.base.dialectical_tension,
            "synthesis_applied": point.base.synthesis_applied,
            "synthesis_count": self.synthesis_count,
            "belief_entropy": point.fiber.normalized_entropy,
            "kl_to_ethical": point.fiber.kl_to_ethical,
            "step_kl_belief": point.fiber.step_kl_belief,
            "posterior_stability": point.fiber.posterior_stability,
            "eigenstate_residual": point.eigenstate.residual,
            "spectral_radius": point.eigenstate.spectral_radius,
            "empirical_contraction_ratio": point.eigenstate.empirical_contraction_ratio,
            "rep_diagnostic_ok": bool(rep_kl_ok and rep_res_ok),
            "metric_natural_transformations": {
                "m_E": float(resolved_core_state.ere),
                "m_B": float(resolved_core_state.rbu),
                "m_S": float(resolved_core_state.es),
            },
            "rcf_core": {
                "resolved_ere": float(resolved_core_state.ere),
                "resolved_rbu": float(resolved_core_state.rbu),
                "resolved_es": float(resolved_core_state.es),
                "integrated_es": float(core_results.get("integrated_es", point.eigenstate.ral_integrated_es)),
                "ral_coherence": bool(core_results.get("ral_coherence", True)),
                "fixed_point": core_fp.as_vector().tolist() if core_fp is not None else None,
                "fixed_point_stability": float(core_results.get("fixed_point_stability", 0.0)),
                "active_contradictions": int(core_results.get("active_contradictions", 0)),
                "resolved_contradictions": int(core_results.get("resolved_contradictions", 0)),
                "resolution_success": bool(core_results.get("resolution_success", False)),
                "consciousness_level": core_results["consciousness_level"].name if core_results.get("consciousness_level") else "MINIMAL",
                "consciousness_metrics": {k: float(v) for k, v in core_metrics.items() if isinstance(v, (int, float, np.floating))},
            },
        }
        return point, diagnostics


# ================================================================
# TRIAXIAL FIELD: PARALLEL COMPUTATION ENGINE
# ================================================================

class TriaxialField:
    """The core triaxial computational field.
    
    Implements the fiber bundle architecture where all three axes compute
    in parallel on the same input. This is not sequential forward passes
    but simultaneous triaxial computation forming a unified field.
    
    Mathematical basis:
    - Fiber bundle E = (M, π, B) where M is the total space, B is base manifold
    - Each fiber π^(-1)(b) contains the three axis computations at point b
    - Integration via fiber bundle projection π: E → B
    """
    
    def __init__(self, config: TriaxialConfig):
        """Initialize the triaxial field.
        
        Args:
            config: TriaxialConfig with all parameters
        """
        self.config = config
        self._lock = threading.Lock()

        # Bind the LQT backend. No fallback: a requested backend that cannot be
        # bound raises LQTBackendUnavailable out of the constructor.
        self.lqt = lqt_bridge.get_backend(config.lqt_backend)
        logger.info(f"LQT backend: {self.lqt.name}")

        # Weights live in LQT storage
        self.weight_store = LQTStore(self.lqt)
        self._init_weights()
        
        # Initialize recursive tensor
        self.recursive_tensor = self.lqt.new_recursive_tensor(
            dimensions=config.recursive_dim,
            rank=config.recursive_rank,
            distribution='uniform',
            sparsity=config.recursive_sparsity
        )
        logger.info(f"Initialized RecursiveTensor: dim={config.recursive_dim}, rank={config.recursive_rank}")
        
        # Initialize ethical tensor (SymbolicQuantumState)
        self.ethical_state = SymbolicQuantumState(
            field_shape=config.field_shape,
            ethical_dimensions=config.ethical_dim
        )
        self.breath_adapter = QuantumBreathAdapter(
            field_resolution=max(config.field_shape),
            ethical_dimensions=config.ethical_dim
        )
        logger.info(f"Initialized EthicalTensor: field_shape={config.field_shape}, dim={config.ethical_dim}")
        
        # Initialize metacognitive tensor
        self.metacog_tensor = MetacognitiveTensor(
            state_dim=config.metacog_state_dim,
            metacognitive_layers=config.metacog_layers,
            consciousness_threshold=config.consciousness_threshold
        )
        logger.info(f"Initialized MetacognitiveTensor: state_dim={config.metacog_state_dim}, layers={config.metacog_layers}")
        
        # Thread pool for parallel computation
        self._executor = ThreadPoolExecutor(max_workers=config.max_workers) if config.parallel_computation else None
        
        # State tracking
        self._computation_count = 0
        self._last_state = None
        # RCF categorical & fiber-bundle state stored under _cache (LIVE_EXCLUDE in lqt_bridge)
        # so transient dynamical state never alters unified model.lqt tensor inventory.
        self._bundle_cache: Dict[str, Any] = {
            "bundle": RCFFiberBundle(ethical_dim=config.ethical_dim, epsilon=config.epsilon)
        }
    
    def _init_weights(self) -> None:
        """Load the Psi integration weights from LQT storage, initialising them if absent.

        W_R: (psi_dim, recursive_dim), W_E: (psi_dim, ethical_dim),
        W_M: (psi_dim, metacog_region_dim). Fresh weights are drawn once with a
        fixed seed, quantized into LQT buckets, and from then on only the
        reconstructed bucket values are used for compute.
        """
        cfg = self.config
        shapes = {
            "W_R": (cfg.psi_dim, cfg.recursive_dim),
            "W_E": (cfg.psi_dim, cfg.ethical_dim),
            "W_M": (cfg.psi_dim, cfg.metacog_region_dim),
        }
        path = Path(cfg.weights_path) if cfg.weights_path else None
        native = getattr(self.weight_store, "native", None)
        bound_psi = native is not None and all(name in native.names() for name in shapes)
        if bound_psi:
            # The store is a view of a bound unified model.lqt that already holds Psi
            # (a loaded run): compute from it.  Re-seeding here would overwrite the
            # model's Psi with the seed draw as logged edits and save that over the file.
            for name, shape in shapes.items():
                got = tuple(native.meta[name]["shape"])
                if got != shape:
                    raise ValueError(f"bound unified model weight {name} has shape {got}, config needs {shape}")
            logger.info("Triaxial weights taken from the bound unified model")
        elif path is not None and (path / "manifest.json").exists():
            self.weight_store.load(path)
            for name, shape in shapes.items():
                got = tuple(self.weight_store.buckets[name].shape) if name in self.weight_store.buckets else None
                if got != shape:
                    raise ValueError(f"LQT store {path} weight {name} has shape {got}, config needs {shape}")
            logger.info(f"Loaded triaxial weights from LQT store {path}")
        else:
            rng = np.random.default_rng(cfg.weight_seed)
            for name, shape in shapes.items():
                w = rng.standard_normal(shape).astype(np.float32) / np.sqrt(shape[1])
                self.weight_store.put(name, w, bits=cfg.weight_bits)
            if path is not None:
                self.weight_store.save(path)
                logger.info(f"Initialised triaxial weights into LQT store {path}")
        self.W = {name: self.weight_store.get(name) for name in shapes}

    def _psi_integrate(
        self,
        unified_state: np.ndarray,
        ere_end: int,
        rbu_end: int,
        rcf_gates: Optional[Dict[str, float]] = None,
    ) -> Dict[str, Any]:
        """Psi = tanh(W_R.T_R + W_E.T_E + W_M.T_M) with LQT-stored W and backend contraction.

        When rcf_gates (from rcf_core.py mathematical backbone) is supplied, the three
        compute tensors (T_R, T_E, T_M) project through the RCF operators (ES, ERE, RBU)
        into the LQT weight buckets (W_R, W_E, W_M).
        """
        gates = rcf_gates or {"recursive": 1.0, "ethical": 1.0, "metacognitive": 1.0}
        regions = {
            "recursive": ("W_R", unified_state[:ere_end] * float(gates.get("recursive", 1.0))),
            "ethical": ("W_E", unified_state[ere_end:rbu_end] * float(gates.get("ethical", 1.0))),
            "metacognitive": ("W_M", unified_state[rbu_end:] * float(gates.get("metacognitive", 1.0))),
        }
        contributions = {
            axis: self.lqt.contract(self.W[wname], region.astype(np.float32), axes=((1,), (0,)))
            for axis, (wname, region) in regions.items()
        }
        pre = contributions["recursive"] + contributions["ethical"] + contributions["metacognitive"]
        return {"psi": np.tanh(pre).astype(np.float32), "contributions": contributions}

    def compute(self, 
                input_data: Union[str, torch.Tensor, np.ndarray],
                breath_phase: Optional[BreathPhase] = None) -> TriaxialState:
        """
        Compute unified triaxial state from input.
        
        TRUE TRIAXIAL COMPUTATION:
        Unlike 3 separate computations that merge, this creates a SINGLE
        shared state vector where all 3 axes are projections operating
        simultaneously on the SAME underlying field.
        
        State partitioning (following zynx_zebra_core pattern):
        - state[:dim//3] = ERE (Recursive axis)
        - state[dim//3:2*dim//3] = RBU (Ethical axis)
        - state[2*dim//3:] = ES (Metacognitive axis)
        
        Args:
            input_data: Input to process (text, tensor, or array)
            breath_phase: Optional breath phase for ethical modulation
            
        Returns:
            TriaxialState with unified computation results
        """
        start_time = time.time()
        
        # Normalize input to numpy array for shared field
        input_array = self._normalize_input_to_array(input_data)
        
        # Set breath phase if provided
        if breath_phase is not None:
            self.breath_adapter.set_breath_phase(breath_phase)
        
        # Create the UNIFIED triaxial state vector
        # All 3 axes will operate on this SAME vector
        triaxial_dim = self.config.recursive_dim + self.config.ethical_dim + self.config.metacog_region_dim
        unified_state = np.zeros(triaxial_dim, dtype=np.float32)
        
        # Axis boundaries in the unified LQT compute-tensor state [T_R | T_E | T_M]
        # (preserved unchanged for W_R / W_E / W_M LQT bucket compatibility)
        t_r_end = self.config.recursive_dim
        t_e_end = t_r_end + self.config.ethical_dim
        # t_m_end = triaxial_dim (metacognitive compute region)
        
        # Seed the unified state with input - distributed across all LQT tensor regions
        input_flat = input_array.flatten()[:triaxial_dim]
        if len(input_flat) < triaxial_dim:
            input_flat = np.pad(input_flat, (0, triaxial_dim - len(input_flat)))
        unified_state = input_flat.astype(np.float32)
        
        # ============================================================
        # SIMULTANEOUS TRIAXIAL COMPUTATION ON SHARED FIELD (T_R, T_E, T_M)
        # ============================================================
        
        # Apply Recursive Tensor (T_R) transformation
        t_r_region = unified_state[:t_r_end]
        recursive_out = self._apply_recursive_transform(t_r_region)
        unified_state[:t_r_end] = recursive_out['transformed']
        
        # Apply Ethical Tensor (T_E) transformation
        t_e_region = unified_state[t_r_end:t_e_end]
        ethical_out = self._apply_ethical_transform(t_e_region, input_data)
        unified_state[t_r_end:t_e_end] = ethical_out['transformed']
        
        # Apply Metacognitive Tensor (T_M) transformation
        t_m_region = unified_state[t_e_end:]
        metacog_out = self._apply_metacog_transform(t_m_region, unified_state)
        unified_state[t_e_end:] = metacog_out['transformed']
        
        # ============================================================
        # INTEGRATION: LQT Ψ operator + RCF Categorical Fiber Bundle
        # ============================================================
        
        # Raw LQT compute-tensor norms (distinct from RCF ERE/RBU/ES semantic roles)
        t_r_norm = float(np.clip(np.mean(np.abs(unified_state[:t_r_end])), 0, 1))
        t_e_norm = float(np.clip(np.mean(np.abs(unified_state[t_r_end:t_e_end])), 0, 1))
        t_m_norm = float(np.clip(np.mean(np.abs(unified_state[t_e_end:])), 0, 1))

        # Canonical RCF categorical fiber bundle & root rcf_core.py mathematical backbone:
        #   ERE = Ethical base space M_E, RBU = Epistemic belief fiber B_e,
        #   ES  = Eigenstate stabilizer / connection Γ, π: E → M_E.
        # Compute engines (T_R, T_E, T_M) project through rcf_core.py into LQT weights (W_R, W_E, W_M).
        bundle: RCFFiberBundle = self._bundle_cache["bundle"]
        bundle_point, bundle_diag = bundle.step(
            t_r=unified_state[:t_r_end],
            t_e=unified_state[t_r_end:t_e_end],
            t_m=unified_state[t_e_end:],
            ethical_resonance=self.ethical_state.symbol_resonance,
        )
        rcf_core_diag = bundle_diag["rcf_core"]
        ere_score = float(rcf_core_diag["resolved_ere"])
        rbu_score = float(rcf_core_diag["resolved_rbu"])
        es_score = float(rcf_core_diag["resolved_es"])
        triaxial_vector = np.array([ere_score, rbu_score, es_score], dtype=np.float64)
        base_projection = bundle_point.project_to_base()

        # Project T_R, T_E, T_M through rcf_core resolved operators into LQT weight buckets (W_R, W_E, W_M)
        rcf_gates = {
            "recursive": 0.5 + 0.5 * es_score,
            "ethical": 0.5 + 0.5 * ere_score,
            "metacognitive": 0.5 + 0.5 * rbu_score,
        }
        psi_out = self._psi_integrate(unified_state, t_r_end, t_e_end, rcf_gates=rcf_gates)
        
        # Stability metrics
        magnitude = float(np.linalg.norm(triaxial_vector))
        mean_val = float(np.mean(triaxial_vector))
        coherence = 1.0 - float(np.std(triaxial_vector)) / (mean_val + 1e-6) if mean_val > 0 else 0.0
        coherence = float(max(0.0, min(1.0, coherence)))
        
        # Status determination
        if magnitude > 0.8 and coherence > 0.5:
            status = "STABLE"
        elif magnitude > 0.5:
            status = "CONVERGING"
        elif magnitude > 0.1:
            status = "ACTIVE"
        else:
            status = "COLD_START"
        
        # Build output
        state = TriaxialState(
            recursive_output={**recursive_out, "stability_score": t_r_norm, "es_metric": es_score},
            ethical_output={**ethical_out, "ethical_vector_norm": t_e_norm, "ere_coherence": ere_score},
            metacog_output={**metacog_out, "consciousness_level": t_m_norm, "rbu_metric": rbu_score},
            integrated_vector=triaxial_vector,
            fiber_bundle_projection=base_projection,
            fiber_bundle_state=bundle_diag,
            stability_metrics={
                "magnitude": magnitude,
                "coherence": coherence,
                "ere": ere_score,
                "rbu": rbu_score,
                "es": es_score,
                "tensor_axes": {"t_r": t_r_norm, "t_e": t_e_norm, "t_m": t_m_norm},
                "belief_entropy": bundle_diag["belief_entropy"],
                "kl_to_ethical": bundle_diag["kl_to_ethical"],
                "step_kl_belief": bundle_diag["step_kl_belief"],
                "eigenstate_residual": bundle_diag["eigenstate_residual"],
                "spectral_radius": bundle_diag["spectral_radius"],
                "curvature_F_gamma_norm": bundle_diag["curvature_F_gamma_norm"],
                "is_flat_connection": bundle_diag["is_flat_connection"],
                "holonomy_deviation": bundle_diag["holonomy_deviation"],
                "ral_commutative": bundle_diag["ral_bridge"]["commutative"],
                "ral_adjunction_holds": bundle_diag["ral_adjunction"]["adjunction_holds"],
                "rep_diagnostic_ok": bundle_diag["rep_diagnostic_ok"],
                "unified_state_norm": float(np.linalg.norm(unified_state)),
                "psi_norm": float(np.linalg.norm(psi_out["psi"])),
                "lqt_backend": self.lqt.name
            },
            psi_vector=psi_out["psi"],
            axis_contributions=psi_out["contributions"],
            unified_state=unified_state.copy(),
            convergence_status=status,
            convergence_distance=float(1.0 - magnitude / np.sqrt(3))
        )
        
        # Record timing
        state.computation_time_ms = (time.time() - start_time) * 1000
        
        # Track state
        with self._lock:
            self._computation_count += 1
            self._last_state = state
        
        logger.info(
            f"Triaxial computation #{self._computation_count}: "
            f"time={state.computation_time_ms:.2f}ms, status={state.convergence_status}"
        )
        
        return state
    
    def _normalize_input_to_array(self, input_data: Union[str, torch.Tensor, np.ndarray]) -> np.ndarray:
        """Normalize input to numpy array for unified field."""
        if isinstance(input_data, str):
            char_codes = np.array([ord(c) % 256 for c in input_data], dtype=np.float32)
            return char_codes / 255.0
        elif isinstance(input_data, torch.Tensor):
            return input_data.detach().cpu().numpy().astype(np.float32)
        elif isinstance(input_data, np.ndarray):
            return input_data.astype(np.float32)
        else:
            raise TypeError(f"Unsupported input type: {type(input_data)}")
    
    def _apply_recursive_transform(self, region: np.ndarray) -> Dict[str, Any]:
        """Apply canonical 5D persistent RecursiveTensor (T_R) transformation.

        Operates directly through the persistent ``self.recursive_tensor`` (never
        spawning a fresh temporary tensor), preserving its stored ``(16, 16)``
        checkpoint payload while executing native C++ RTA rank-5 contraction
        over the canonical 5D lattice ``(d0=Feature, d1=Pattern, d2=Temporal,
        d3=Scale, d4=Channel) = (16, 16, 1, 1, 1)``.
        """
        vec = np.asarray(region, dtype=np.float32).reshape(-1)
        dim = self.config.recursive_dim
        if vec.size < dim:
            vec = np.pad(vec, (0, dim - vec.size))
        else:
            vec = vec[:dim]

        # Evolve the single persistent recursive_tensor in-place (contractive update)
        outer_input = np.outer(vec, vec).astype(np.float32)
        rt_data = np.asarray(self.recursive_tensor.data, dtype=np.float32)
        if rt_data.shape == (dim, dim):
            rt_data = (0.85 * rt_data + 0.15 * outer_input).astype(np.float32)
            self.recursive_tensor.data = rt_data
        else:
            # Preserve higher-rank payload if already rank-5; fold outer_input into slice 0
            rt_flat_2d = rt_data.reshape(dim, dim, -1)
            rt_flat_2d[:, :, 0] = 0.85 * rt_flat_2d[:, :, 0] + 0.15 * outer_input
            self.recursive_tensor.data = rt_flat_2d.reshape(rt_data.shape).astype(np.float32)

        # Canonical 5D RTA lattice view (Feature, Pattern, Temporal, Scale, Channel)
        shape_5d = (dim, dim, 1, 1, 1) if self.recursive_tensor.data.ndim == 2 else tuple(self.recursive_tensor.data.shape)
        t5 = np.ascontiguousarray(self.recursive_tensor.data.reshape(shape_5d), dtype=np.float32)

        # Native C++ RTA rank-5 contraction across the 4 paired axes (1,2,3,4) -> (16, 16)
        matrix = self.lqt.contract(t5, t5, axes=((1, 2, 3, 4), (1, 2, 3, 4)))

        # Eigenrecursion spectral stabilization
        sym_matrix = 0.5 * (matrix + matrix.T)
        eigenvalues = np.linalg.eigvalsh(sym_matrix)
        spectral_radius = float(np.max(np.abs(eigenvalues)))

        # Project contracted recursive state back onto the region vector
        projected = (matrix @ vec).astype(np.float32)
        if spectral_radius > 1e-6:
            transformed = (0.5 * vec + 0.5 * projected) / (spectral_radius + 1.0)
        else:
            transformed = vec

        nonzeros = int(np.count_nonzero(matrix))
        density = float(nonzeros / max(1, matrix.size))
        return {
            "transformed": transformed.astype(np.float32),
            "spectral_radius": spectral_radius,
            "norm": float(np.linalg.norm(matrix)),
            "density": density,
            "rta_rank": 5,
            "rta_5d_shape": shape_5d,
            "contracted_shape": tuple(matrix.shape),
            "persistent_tensor_used": True,
        }
    
    def _apply_ethical_transform(self, region: np.ndarray, raw_input: Any) -> Dict[str, Any]:
        """Apply ethical tensor transformation to RBU region of unified state."""
        # Apply symbolic meaning if text input
        if isinstance(raw_input, str) and raw_input:
            self.ethical_state.apply_symbolic_meaning(
                symbol=raw_input,
                position=(0.5, 0.5),
                intensity=1.0
            )
        
        # Get ethical resonance and modulate
        resonance = self.ethical_state.symbol_resonance
        breath_mod = self.breath_adapter.current_phase.value if hasattr(self.breath_adapter, 'current_phase') else 0.5
        
        # Transform region using ethical resonance
        if resonance is not None and resonance.size > 0:
            resonance_sample = resonance.flatten()[:len(region)]
            if len(resonance_sample) < len(region):
                resonance_sample = np.pad(resonance_sample, (0, len(region) - len(resonance_sample)))
            transformed = region + 0.1 * resonance_sample * breath_mod
        else:
            transformed = region * breath_mod
        
        return {
            "transformed": np.clip(transformed, -1, 1),
            "breath_phase": self.breath_adapter.current_phase.name if hasattr(self.breath_adapter, 'current_phase') else "UNKNOWN",
            "resonance_norm": float(np.linalg.norm(resonance)) if resonance is not None else 0.0
        }
    
    def _apply_metacog_transform(self, region: np.ndarray, full_state: np.ndarray) -> Dict[str, Any]:
        """Apply metacognitive transformation to ES region of unified state."""
        # Metacognitive: reflect on the entire unified state
        full_norm = np.linalg.norm(full_state)
        region_norm = np.linalg.norm(region)
        
        # Self-reference: how does this region relate to the whole?
        coherence = 1.0 - abs(region_norm - full_norm / 3) / (full_norm + 1e-6) if full_norm > 0 else 0.0
        
        # Consciousness proxy: information integration
        consciousness = float(np.clip(coherence, 0, 1))
        
        # Transform: enhance coherence
        transformed = region * (1.0 + 0.1 * consciousness)
        
        return {
            "transformed": np.clip(transformed, -1, 1),
            "coherence": coherence,
            "consciousness_proxy": consciousness,
            "self_reference_ratio": float(region_norm / (full_norm + 1e-6))
        }
    
    def _compute_parallel(self, 
                          input_tensor: torch.Tensor, 
                          raw_input: Any) -> TriaxialState:
        """
        Parallel triaxial computation - all axes at once.
        
        This is the key architectural innovation: simultaneous computation
        forming a unified field, not sequential forward passes.
        """
        futures = {}
        
        with ThreadPoolExecutor(max_workers=3) as executor:
            # Submit all three axis computations simultaneously
            futures['recursive'] = executor.submit(
                self._compute_recursive_axis, input_tensor
            )
            futures['ethical'] = executor.submit(
                self._compute_ethical_axis, input_tensor, raw_input
            )
            futures['metacog'] = executor.submit(
                self._compute_metacog_axis, input_tensor
            )
            
            # Gather results (blocks until all complete)
            results = {}
            for name, future in futures.items():
                try:
                    results[name] = future.result(timeout=30.0)
                except TimeoutError:
                    logger.error("Timeout in %s axis (exceeded 30s)", name)
                    results[name] = {"error": "Timeout exceeded 30 seconds", "stability_score": 0.0}
                except Exception as e:
                    logger.error("Error in %s axis [%s]: %s", name, type(e).__name__, e)
                    results[name] = {"error": f"{type(e).__name__}: {e}", "stability_score": 0.0}
        
        # Integrate via fiber bundle projection
        integrated = self._fiber_bundle_integrate(
            results.get('recursive', {}),
            results.get('ethical', {}),
            results.get('metacog', {})
        )
        
        return TriaxialState(
            recursive_output=results.get('recursive', {}),
            ethical_output=results.get('ethical', {}),
            metacog_output=results.get('metacog', {}),
            integrated_vector=integrated['vector'],
            fiber_bundle_projection=integrated.get('projection'),
            stability_metrics=integrated.get('stability', {}),
            convergence_status=integrated.get('status', 'COMPUTED'),
            convergence_distance=integrated.get('distance', 0.0)
        )
    
    def _compute_sequential(self, 
                            input_tensor: torch.Tensor, 
                            raw_input: Any) -> TriaxialState:
        """Sequential fallback computation for debugging."""
        recursive_out = self._compute_recursive_axis(input_tensor)
        ethical_out = self._compute_ethical_axis(input_tensor, raw_input)
        metacog_out = self._compute_metacog_axis(input_tensor)
        
        integrated = self._fiber_bundle_integrate(recursive_out, ethical_out, metacog_out)
        
        return TriaxialState(
            recursive_output=recursive_out,
            ethical_output=ethical_out,
            metacog_output=metacog_out,
            integrated_vector=integrated['vector'],
            fiber_bundle_projection=integrated.get('projection'),
            stability_metrics=integrated.get('stability', {}),
            convergence_status=integrated.get('status', 'COMPUTED'),
            convergence_distance=integrated.get('distance', 0.0)
        )
    
    def _compute_recursive_axis(self, input_tensor: torch.Tensor) -> Dict[str, Any]:
        """
        Compute recursive axis (T_R) through the single persistent RecursiveTensor
        using canonical 5D RTA contraction (never allocating a fresh temporary tensor).
        """
        try:
            input_np = input_tensor.detach().cpu().numpy() if isinstance(input_tensor, torch.Tensor) else np.asarray(input_tensor)
            flat = input_np.flatten()
            limit = min(len(flat), self.config.recursive_dim)
            res = self._apply_recursive_transform(flat[:limit])
            norm_val = float(res["norm"])
            density = float(res["density"])
            max_expected_norm = self.config.recursive_dim * 2
            normalized_norm = min(1.0, norm_val / max_expected_norm)
            stability_score = (density + normalized_norm) / 2.0
            return {
                "seed_len": int(limit),
                "nonzeros": int(round(density * (self.config.recursive_dim ** 2))),
                "norm": norm_val,
                "density": density,
                "rta_rank": res["rta_rank"],
                "rta_5d_shape": res["rta_5d_shape"],
                "persistent_tensor_used": True,
                "stability_score": stability_score,
                "stability_class": "convergent" if stability_score > 0.5 else "divergent",
                "contracted_shape": res["contracted_shape"],
            }
        except Exception as e:
            logger.error(f"Recursive axis error: {e}")
            return {"error": str(e), "stability_score": 0.0}
    
    def _compute_ethical_axis(self, 
                              input_tensor: torch.Tensor, 
                              raw_input: Any) -> Dict[str, Any]:
        """
        Compute ethical axis (RBU - Recursive Belief Update).
        
        Per RCF: The ethical axis handles value alignment and 
        constraint resolution through recursive belief updating.
        """
        try:
            # Apply symbolic meaning if input is text
            if isinstance(raw_input, str) and raw_input:
                effect = self.ethical_state.apply_symbolic_meaning(
                    symbol=raw_input,
                    position=(0.5, 0.5),
                    intensity=1.0
                )
            else:
                effect = {}
            
            # Get ethical manifold data
            manifold = self.ethical_state.ethical_manifold_data
            resonance = self.ethical_state.symbol_resonance  # Fixed: was ethical_resonance_field
            
            # Modulate with breath adapter
            modulated = self.breath_adapter.modulate_ethical_tensor(manifold)
            
            # Compute ethical metrics - use symbol_resonance as it's the active field
            # ethical_manifold_data starts as zeros until explicitly set
            ethical_vector = resonance.flatten() if resonance is not None and np.any(resonance) else (
                manifold.flatten() if manifold is not None else np.zeros(self.config.ethical_dim)
            )
            
            return {
                "ethical_vector_norm": float(np.linalg.norm(ethical_vector)),
                "length": len(ethical_vector),
                "ethical_abs_max": float(np.max(np.abs(ethical_vector))) if len(ethical_vector) > 0 else 0.0,
                "ethical_manifold_norm": float(np.linalg.norm(manifold)) if manifold is not None else 0.0,
                "ethical_resonance_norm": float(np.linalg.norm(resonance)) if resonance is not None else 0.0,
                "ethical_resonance_abs": float(np.max(np.abs(resonance))) if resonance is not None else 0.0,
                "breath_phase": self.breath_adapter.current_phase.name if hasattr(self.breath_adapter, 'current_phase') else "UNKNOWN",
                "symbol_applied": isinstance(raw_input, str)
            }
            
        except Exception as e:
            logger.error(f"Ethical axis error: {e}")
            return {"error": str(e), "ethical_vector_norm": 0.0}
    
    def _compute_metacog_axis(self, input_tensor: torch.Tensor) -> Dict[str, Any]:
        """
        Compute metacognitive axis (ES - Eigenrecursion Stabilizer).
        
        Per RCF: The metacognitive axis handles self-reflection and
        stability analysis through eigenrecursive consciousness metrics.
        """
        try:
            # Prepare inputs for metacognitive tensor
            base_vec = input_tensor.float()
            if base_vec.dim() == 1:
                base_vec = base_vec.unsqueeze(0)  # Add batch dimension
            
            # Ensure correct size
            if base_vec.size(-1) != self.config.metacog_state_dim:
                if base_vec.size(-1) < self.config.metacog_state_dim:
                    padding = torch.zeros(base_vec.size(0), self.config.metacog_state_dim - base_vec.size(-1))
                    base_vec = torch.cat([base_vec, padding], dim=-1)
                else:
                    base_vec = base_vec[:, :self.config.metacog_state_dim]
            
            # Create ethical vector for metacognitive processing
            eth_vec = torch.zeros_like(base_vec)
            
            # Layer activations for metacognitive depth
            layer_acts = [base_vec]
            
            # Run metacognitive tensor
            meta_out = self.metacog_tensor(base_vec, eth_vec, layer_acts)
            
            return {
                "consciousness_level": meta_out.get("consciousness_level", 0.0),
                "entropy": meta_out.get("metacognitive_entropy"),
                "loop_stability": meta_out.get("loop_stability", {}),
                "paradox_potential": meta_out.get("paradox_potential", 0.0),
                "information_integration": meta_out.get("information_integration", 0.0),
                "metacognitive_depth": meta_out.get("metacognitive_depth", 0.0),
                "feedback_entropy": meta_out.get("feedback_entropy", 0.0),
                "identity_coherence": meta_out.get("identity_coherence", 0.0),
                "layer_awareness": meta_out.get("layer_awareness")
            }
            
        except Exception as e:
            logger.error(f"Metacognitive axis error: {e}")
            return {"error": str(e), "consciousness_level": 0.0}
    
    def _fiber_bundle_integrate(self,
                                recursive_out: Dict[str, Any],
                                ethical_out: Dict[str, Any],
                                metacog_out: Dict[str, Any]) -> Dict[str, Any]:
        """
        Integrate the three axes via canonical RCF fiber bundle projection π: E → M_E.
        """
        t_r_score = float(min(1.0, max(0.0, float(recursive_out.get("stability_score", 0.0)))))
        ethical_norm = float(ethical_out.get("ethical_vector_norm", 0.0))
        t_e_score = min(1.0, ethical_norm / (1.0 + ethical_norm)) if ethical_norm > 0 else 0.0
        t_m_score = float(min(1.0, max(0.0, float(metacog_out.get("consciousness_level", 0.0)))))

        bundle: RCFFiberBundle = self._bundle_cache["bundle"]
        t_r_vec = np.full(self.config.recursive_dim, t_r_score, dtype=np.float32)
        t_e_vec = np.full(self.config.ethical_dim, t_e_score, dtype=np.float32)
        t_m_vec = np.full(self.config.metacog_region_dim, t_m_score, dtype=np.float32)
        point, diag = bundle.step(t_r_vec, t_e_vec, t_m_vec, self.ethical_state.symbol_resonance)

        ere_score = float(point.base.coherence)
        rbu_score = float(point.fiber.rbu_metric)
        es_score = float(point.eigenstate.es_metric)
        triaxial_vector = np.array([ere_score, rbu_score, es_score], dtype=np.float64)
        integrated_magnitude = float(np.linalg.norm(triaxial_vector))
        mean_val = float(np.mean(triaxial_vector))
        coherence = 1.0 - float(np.std(triaxial_vector)) / (mean_val + 1e-6) if mean_val > 0 else 0.0
        coherence = max(0.0, min(1.0, coherence))

        if integrated_magnitude > 0.8 and coherence > 0.5:
            status = "STABLE"
        elif integrated_magnitude > 0.5:
            status = "CONVERGING"
        elif any(v > 0 for v in triaxial_vector):
            status = "ACTIVE"
        else:
            status = "COLD_START"

        return {
            "vector": triaxial_vector,
            "projection": point.project_to_base(),
            "bundle_state": diag,
            "stability": {
                "magnitude": float(integrated_magnitude),
                "coherence": float(coherence),
                "ere": ere_score,
                "rbu": rbu_score,
                "es": es_score,
                "tensor_axes": {"t_r": t_r_score, "t_e": t_e_score, "t_m": t_m_score},
            },
            "status": status,
            "distance": float(1.0 - integrated_magnitude / np.sqrt(3))
        }
    
    def shutdown(self):
        """Clean up resources."""
        if self._executor is not None:
            self._executor.shutdown(wait=True)
        logger.info("TriaxialField shutdown complete")


# ================================================================
# TRIAXIAL BACKBONE: MAIN ORCHESTRATOR
# ================================================================

class TriaxialBackbone:
    """
    Main triaxial backbone orchestrator.
    
    Integrates:
    - TriaxialField for parallel axis computation
    - BayesianConfigurationOrchestrator for adaptive parameter evolution
    - EigenrecursionStabilizer for fixed-point detection and stability
    
    This is the primary interface for triaxial computation.
    """
    
    def __init__(self, config: Optional[TriaxialConfig] = None):
        """
        Initialize the triaxial backbone.
        
        Args:
            config: Optional TriaxialConfig. Uses defaults if not provided.
        """
        self.config = config or TriaxialConfig()
        self.uuid = str(uuid.uuid4())[:8]
        
        # Initialize core field
        self.field = TriaxialField(self.config)
        logger.info(f"TriaxialBackbone[{self.uuid}]: Field initialized")
        
        # Eigenrecursion fixed-point tracking (state history in recursive_dim space)
        # plus triaxial decoherence diagnosis from corrective_stabilizers.
        self.state_history: deque = deque(maxlen=self.config.max_iterations)
        self.stabilizer = TriaxialIntegrationStabilizer(coherence_threshold=self.config.identity_threshold)
        self._last_decoherence: Dict[str, Any] = {}
        logger.info(f"TriaxialBackbone[{self.uuid}]: Stabilizer initialized")
        
        # Initialize Bayesian orchestrator (optional)
        self._bayesian_orchestrator = None
        if self.config.bayesian_enabled and not BAYESIAN_AVAILABLE:
            logger.warning(f"TriaxialBackbone[{self.uuid}]: bayesian_enabled but orchestrator module unavailable")
        if self.config.bayesian_enabled and BAYESIAN_AVAILABLE:
            try:
                self._bayesian_orchestrator = BayesianConfigurationOrchestrator(
                    security_enabled=self.config.security_enabled,
                    max_memory_gb=self.config.max_memory_gb
                )
                logger.info(f"TriaxialBackbone[{self.uuid}]: Bayesian orchestrator initialized")
            except Exception as e:
                logger.warning(f"Could not initialize Bayesian orchestrator: {e}")
        
        # State tracking
        self._state_history: List[TriaxialState] = []
        self._fixed_points: List[np.ndarray] = []
        self._forward_count = 0
    
    def forward(self, 
                input_data: Union[str, torch.Tensor, np.ndarray],
                breath_phase: Optional[BreathPhase] = None,
                check_stability: bool = True) -> TriaxialState:
        """
        Forward pass through the triaxial backbone.
        
        This is the main computation entry point. All three axes compute
        simultaneously and integrate via fiber bundle projection.
        
        Args:
            input_data: Input to process
            breath_phase: Optional breath phase modulation
            check_stability: Whether to run stability analysis
            
        Returns:
            TriaxialState with full computation results
        """
        self._forward_count += 1
        logger.info(f"TriaxialBackbone.forward #{self._forward_count}")
        
        # Compute triaxial state
        state = self.field.compute(input_data, breath_phase)
        
        # Check stability if requested
        if check_stability and state.integrated_vector is not None:
            self._analyze_stability(state)
        
        # Track state history
        self._state_history.append(state)
        if len(self._state_history) > 100:
            self._state_history = self._state_history[-100:]
        
        return state
    
    def _analyze_stability(self, state: TriaxialState):
        """Analyze stability of current state using eigenrecursion."""
        if state.integrated_vector is None:
            return
        
        # Pad to stabilizer dimension if needed
        vec = state.integrated_vector
        if len(vec) < self.config.recursive_dim:
            padded = np.zeros(self.config.recursive_dim)
            padded[:len(vec)] = vec
            vec = padded
        elif len(vec) > self.config.recursive_dim:
            vec = vec[:self.config.recursive_dim]
        
        # Update stabilizer history
        self.state_history.append(vec.copy())

        # Triaxial decoherence over the three Psi contributions (same width)
        if state.axis_contributions:
            diag = self.stabilizer.diagnose_triaxial_decoherence(
                state.axis_contributions,
                {"ere": state.stability_metrics.get("ere", 0.0),
                 "rbu": state.stability_metrics.get("rbu", 0.0),
                 "es": state.stability_metrics.get("es", 0.0)},
            )
            self._last_decoherence = diag
            state.stability_metrics["decoherence_severity"] = diag.get("decoherence_severity")
            state.stability_metrics["requires_intervention"] = diag.get("requires_intervention")
        
        # Check for fixed-point convergence
        if len(self.state_history) >= 2:
            prev = list(self.state_history)[-2]
            distance = np.linalg.norm(vec - prev)
            
            state.convergence_distance = float(distance)
            
            if distance < self.config.epsilon:
                state.convergence_status = "FIXED_POINT"
                self._fixed_points.append(vec.copy())
                logger.info(f"Fixed point detected with distance {distance:.6e}")
    
    def evolve(self, evidence: Dict[str, float]):
        """
        Evolve backbone parameters using Bayesian updating.
        
        Args:
            evidence: Dictionary of parameter evidence
        """
        if self._bayesian_orchestrator is None:
            logger.warning("Bayesian orchestrator not available")
            return
        
        for param_name, value in evidence.items():
            try:
                self._bayesian_orchestrator.evidence_collector.collect_evidence(
                    parameter_name=param_name,
                    raw_evidence=value,
                    evidence_type="performance"
                )
            except Exception as e:
                logger.error(f"Error collecting evidence for {param_name}: {e}")
    
    def get_metrics(self) -> Dict[str, Any]:
        """Get current backbone metrics."""
        return {
            "backbone_id": self.uuid,
            "forward_count": self._forward_count,
            "state_history_len": len(self._state_history),
            "fixed_points_found": len(self._fixed_points),
            "stabilizer_metrics": {
                "state_history_len": len(self.state_history),
                "last_decoherence": self._last_decoherence,
            },
            "lqt": {"backend": self.field.lqt.name, "weights": self.field.weight_store.summary()},
            "config": {
                "recursive_dim": self.config.recursive_dim,
                "ethical_dim": self.config.ethical_dim,
                "metacog_dim": self.config.metacog_state_dim,
                "parallel": self.config.parallel_computation
            },
            "last_state": self._state_history[-1].to_dict() if self._state_history else None
        }
    
    def shutdown(self):
        """Clean up resources."""
        self.field.shutdown()
        if self._bayesian_orchestrator is not None:
            try:
                self._bayesian_orchestrator.shutdown()
            except Exception as exc:
                logger.warning(f"Bayesian orchestrator shutdown error: {exc}")
        logger.info(f"TriaxialBackbone[{self.uuid}] shutdown complete")


# ================================================================
# MODULE INTERFACE
# ================================================================

def create_backbone(config: Optional[TriaxialConfig] = None) -> TriaxialBackbone:
    """Factory function to create a triaxial backbone."""
    return TriaxialBackbone(config)


if __name__ == "__main__":
    # Quick sanity check
    print("=" * 70)
    print("TRIAXIAL BACKBONE - Sanity Check")
    print("=" * 70)
    
    config = TriaxialConfig(
        recursive_dim=32,
        metacog_state_dim=256,
        parallel_computation=True
    )
    
    backbone = create_backbone(config)
    
    # Test with text input
    state = backbone.forward("I think therefore I am.")
    
    print(f"\nConv Status: {state.convergence_status}")
    print(f"Computation: {state.computation_time_ms:.2f}ms")
    print(f"Integrated Vector: {state.integrated_vector}")
    print(f"Stability: {state.stability_metrics}")
    
    # Print metrics
    metrics = backbone.get_metrics()
    print(f"\nBackbone Metrics:")
    print(json.dumps(metrics, indent=2, default=str))
    
    backbone.shutdown()
    print("\n" + "=" * 70)
    print("SANITY CHECK COMPLETE")
    print("=" * 70)
