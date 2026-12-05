# CodeFlow Analysis Report

**Repository:** rsnn-3-current.zip
**Analyzed:** 12/3/2026, 4:54:34 PM

## Summary

| Metric | Value |
|--------|-------|
| Health Score | 71/100 (C) |
| Files | 522 |
| Functions | 11962 |
| Lines of Code | 571,565 |
| Dependencies | 1250 |
| Unused Functions | 78 |
| Security Issues | 76 |

## Security Issues

### HIGH: Python eval()
- **File:** `cognition/cognitive_engine.py` (line 1426)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `harmful_patterns = ['eval(', 'exec(', '__import__', 'os.system', 'subprocess']`

### HIGH: Python exec()
- **File:** `cognition/cognitive_engine.py` (line 1426)
- **Description:** exec() executes arbitrary Python code. This is almost always a security risk.
- **Code:** `harmful_patterns = ['eval(', 'exec(', '__import__', 'os.system', 'subprocess']`

### HIGH: Python eval()
- **File:** `cognition/prove_cognition.py` (line 60)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `engine.eval()`

### HIGH: Python eval()
- **File:** `cognition/tool_modality.py` (line 2958)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `).eval()`

### HIGH: Pickle Deserialization
- **File:** `daerons-internal-theorem-fullstack/canon-code/memory/rsl_memory_system.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Shell Injection Risk
- **File:** `daerons-internal-theorem-fullstack/canon-code/self-advocation/launch_core.py`
- **Description:** subprocess with shell=True is vulnerable to command injection. Use shell=False with a list of args.

### HIGH: Pickle Deserialization
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/motivation_system.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Python eval()
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/oroborus.py` (line 169)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `d = eval(data.decode('utf-8'))`

### HIGH: Pickle Deserialization
- **File:** `lqt/original-py-code/recursive_tensor.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Pickle Deserialization
- **File:** `lqt/original-py-code/recursive_weights_core.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Pickle Deserialization
- **File:** `lqt/recursive-tensor-cpp/references/recursive_tensor.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Pickle Deserialization
- **File:** `lqt/recursive-tensor-cpp/references/recursive_tensor_two.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Pickle Deserialization
- **File:** `model-assim/assimilator_modality_encoder.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Hardcoded Secret
- **File:** `rosemary/biocognitive_core/components/ntp/consent.py` (line 1214)
- **Description:** Credentials should never be hardcoded. Use environment variables or a secrets manager.
- **Code:** `password='secret',`

### HIGH: Shell Injection Risk
- **File:** `rosemary/canon/launch_core.py`
- **Description:** subprocess with shell=True is vulnerable to command injection. Use shell=False with a list of args.

### HIGH: Pickle Deserialization
- **File:** `rosemary/canon/motivation_system.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Python eval()
- **File:** `rosemary/canon/oroborus.py` (line 169)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `d = eval(data.decode('utf-8'))`

### HIGH: Pickle Deserialization
- **File:** `rosemary/canon/rsl_memory_system.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Python eval()
- **File:** `runtime/chat.py` (line 630)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `voice.eval()`

### HIGH: Python eval()
- **File:** `runtime/loop.py` (line 188)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `self.engine.eval()`

### HIGH: Pickle Deserialization
- **File:** `runtime/motivation_system.py`
- **Description:** pickle.load() can execute arbitrary code from untrusted data. Use JSON or safe alternatives.

### HIGH: Python exec()
- **File:** `runtime/selfmod/proposer.py` (line 34)
- **Description:** exec() executes arbitrary Python code. This is almost always a security risk.
- **Code:** `exec(compile(src, "proposer_policy.py", "exec"), mod.__dict__)`

### HIGH: Python eval()
- **File:** `runtime/stream_export.py` (line 270)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `voice.eval()`

### HIGH: Python eval()
- **File:** `runtime/train_native_voice.py` (line 164)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `voice.eval()`

### HIGH: Python eval()
- **File:** `runtime/train_on_self.py` (line 856)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `voice.eval()`

### HIGH: XSS Vulnerability
- **File:** `runtime/viz/live_server.py`
- **Description:** Direct HTML injection can lead to XSS attacks. Sanitize user input.

### HIGH: Python eval()
- **File:** `runtime/viz/render.py` (line 567)
- **Description:** eval() executes arbitrary Python code. Use ast.literal_eval() for safe parsing.
- **Code:** `label=f"rejected before eval ({len(noeval)}: edit error / RLDIS precheck)")`

### MEDIUM: Bare Except Clauses
- **File:** `THE-BIBLE/lqt_library.py`
- **Description:** 3 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Dynamic Code Execution
- **File:** `cognition/cognitive_engine.py` (line 1426)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `harmful_patterns = ['eval(', 'exec(', '__import__', 'os.system', 'subprocess']`

### MEDIUM: Dynamic Code Execution
- **File:** `cognition/prove_cognition.py` (line 60)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `engine.eval()`

### MEDIUM: Dynamic Code Execution
- **File:** `cognition/tool_modality.py` (line 2958)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `).eval()`

### MEDIUM: Bare Except Clauses
- **File:** `daerons-internal-theorem-fullstack/canon-code/eigenrecursion/eigenrecursion_algorithm.py`
- **Description:** 3 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Bare Except Clauses
- **File:** `daerons-internal-theorem-fullstack/canon-code/eigenrecursion/eigenrecursive_operations.py`
- **Description:** 5 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Bare Except Clauses
- **File:** `daerons-internal-theorem-fullstack/canon-code/self-advocation/launch_core.py`
- **Description:** 9 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Dynamic Code Execution
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/oroborus.py` (line 169)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `d = eval(data.decode('utf-8'))`

### MEDIUM: Bare Except Clauses
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/oroborus.py`
- **Description:** 17 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Function Constructor
- **File:** `daerons-internal-theorem-fullstack/metacognition&sentience/Temporal_Eigenstate_Theorom.md`
- **Description:** Function constructor is similar to eval(). Consider alternatives.

### MEDIUM: Function Constructor
- **File:** `daerons-internal-theorem-fullstack/metacognition&sentience/Temporal_Merged_Sentience.md`
- **Description:** Function constructor is similar to eval(). Consider alternatives.

### MEDIUM: Function Constructor
- **File:** `daerons-internal-theorem-fullstack/published-category-stack/rcf-final/rcf_publish.md`
- **Description:** Function constructor is similar to eval(). Consider alternatives.

### MEDIUM: Function Constructor
- **File:** `daerons-internal-theorem-fullstack/published-category-stack/rcf-final/rcf_publish.tex`
- **Description:** Function constructor is similar to eval(). Consider alternatives.

### MEDIUM: Command Execution
- **File:** `daerons-internal-theorem-fullstack/published-category-stack/rcf-final/rcf_publish.tex`
- **Description:** Shell command execution detected. Ensure input is sanitized to prevent injection.

### MEDIUM: Bare Except Clauses
- **File:** `daerons-internal-theorem-fullstack/v2/Theorom_Code_Examples/claude_eigenrecursion_code.py`
- **Description:** 3 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Bare Except Clauses
- **File:** `daerons-internal-theorem-fullstack/v2/Theorom_Code_Examples/eigenrecursion_algorithm.py`
- **Description:** 3 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Function Constructor
- **File:** `daerons-internal-theorem-fullstack/v2/Unified_Recursive_Sentient_Field_Theory.md`
- **Description:** Function constructor is similar to eval(). Consider alternatives.

### MEDIUM: Bare Except Clauses
- **File:** `lqt/original-py-code/lqt_library.py`
- **Description:** 3 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Dynamic Import
- **File:** `rosemary/biocognitive_core/components/ntp/__init__.py`
- **Description:** __import__() with user input can load arbitrary modules. Validate module names against an allowlist.

### MEDIUM: Bare Except Clauses
- **File:** `rosemary/canon/eigenrecursion_algorithm.py`
- **Description:** 3 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Bare Except Clauses
- **File:** `rosemary/canon/eigenrecursive_operations.py`
- **Description:** 5 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Bare Except Clauses
- **File:** `rosemary/canon/launch_core.py`
- **Description:** 9 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Dynamic Code Execution
- **File:** `rosemary/canon/oroborus.py` (line 169)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `d = eval(data.decode('utf-8'))`

### MEDIUM: Bare Except Clauses
- **File:** `rosemary/canon/oroborus.py`
- **Description:** 17 bare except: clauses found. These catch all exceptions including SystemExit and KeyboardInterrupt.

### MEDIUM: Dynamic Code Execution
- **File:** `runtime/chat.py` (line 630)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `voice.eval()`

### MEDIUM: Dynamic Code Execution
- **File:** `runtime/loop.py` (line 188)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `self.engine.eval()`

### MEDIUM: Dynamic Code Execution
- **File:** `runtime/stream_export.py` (line 270)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `voice.eval()`

### MEDIUM: Dynamic Code Execution
- **File:** `runtime/train_native_voice.py` (line 164)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `voice.eval()`

### MEDIUM: Dynamic Code Execution
- **File:** `runtime/train_on_self.py` (line 856)
- **Description:** eval() executes arbitrary code. Avoid if possible or validate input strictly.
- **Code:** `voice.eval()`

### MEDIUM: Command Execution
- **File:** `tui/src/bridge.ts`
- **Description:** Shell command execution detected. Ensure input is sanitized to prevent injection.

### LOW: Code Comments
- **File:** `README.md`
- **Description:** 7 TODO/FIXME comments found. Address before release.

### LOW: Assert in Production
- **File:** `bindings/roundtrip_demo.py`
- **Description:** 19 assert statements found. Assertions are stripped with python -O. Use proper validation.

### LOW: Code Comments
- **File:** `daerons-internal-theorem-fullstack/canon-code/temporal/temporal_phase.py`
- **Description:** 1 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/motivation_system.py`
- **Description:** 1 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `lore&synch/The Book of Eigenloom - Book I.md`
- **Description:** 1 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `lqt/docs/AGENT_REPORT.md`
- **Description:** 2 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `lqt/docs/SPEC_COMPLIANCE.md`
- **Description:** 1 TODO/FIXME comments found. Address before release.

### LOW: Assert in Production
- **File:** `lqt/original-py-code/recursive_weights_core.py`
- **Description:** 39 assert statements found. Assertions are stripped with python -O. Use proper validation.

### LOW: Code Comments
- **File:** `lqt/tests/test_editlog_integrity.cpp`
- **Description:** 8 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `lqt/tests/test_gguf_converter.cpp`
- **Description:** 2 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `lqt/tests/test_integration_roundtrip.cpp`
- **Description:** 2 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `lqt/tests/test_onnx_decoder.cpp`
- **Description:** 2 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `lqt/tests/test_rollback.cpp`
- **Description:** 6 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `rosemary/canon/motivation_system.py`
- **Description:** 1 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `rosemary/canon/temporal_phase.py`
- **Description:** 1 TODO/FIXME comments found. Address before release.

### LOW: Code Comments
- **File:** `runtime/motivation_system.py`
- **Description:** 1 TODO/FIXME comments found. Address before release.

### LOW: Debug Statements
- **File:** `tui/src/banner.ts`
- **Description:** 16 console statements found. Remove before production.

### LOW: Debug Statements
- **File:** `tui/src/cli.ts`
- **Description:** 14 console statements found. Remove before production.

### LOW: Debug Statements
- **File:** `tui/src/renderer.ts`
- **Description:** 8 console statements found. Remove before production.

## Unused Functions (78)

These functions have zero calls (internal or external) and may be dead code:

### `analyze_ethical_state()`
- **File:** `THE-BIBLE/ethical_volition_node.py`
- **Line:** 602
- **Lines of code:** 16
```
def analyze_ethical_state(state: torch.Tensor, core: EthicalVolitionCore, 
                         active_motifs: List[Dict[str, Any]] = None) -> Dict[str, float]:
    """
    Analyze ethical state for key dimensions including motif pressure and volitional intensity.
    
    Args:
        state: State tensor to analyze
        core: EthicalVolitionCore instance
        active_motifs: Optional list of active motifs
        
    Returns:
        Dictionary of ethical metrics
    """
    with torch.no_grad():
        # Ethical covenant resonance
  // ...
```

### `update_from_bridge()`
- **File:** `THE-BIBLE/ethical_volition_node.py`
- **Line:** 671
- **Lines of code:** 16
```
def update_from_bridge(self, bridge_state: torch.Tensor) -> None:
    """
    Update the ethical state based on input from the temporal-ethical bridge.
    
    Args:
        bridge_state: State vector from the temporal-ethical bridge
    """
    if not isinstance(bridge_state, torch.Tensor):
        logger.error("Invalid bridge state format. Expected torch.Tensor.")
        return
    
    # Update ethical state with weighted combination
    self.ethical_state = 0.7 * self.ethical_state + 0.3 * bridge_state
    logger.info("Ethical state updated from bridge.")

  // ...
```

### `get_ethical_coherence()`
- **File:** `THE-BIBLE/ethical_volition_node.py`
- **Line:** 686
- **Lines of code:** 16
```
def get_ethical_coherence(self) -> float:
    """
    Calculate the coherence of the ethical state.
    
    Returns:
        float: Coherence value between 0.0 and 1.0
    """
    if not hasattr(self, 'ethical_state') or not isinstance(self.ethical_state, torch.Tensor):
        logger.warning("Ethical state not initialized. Returning default coherence.")
        return 0.0
    
    # Calculate coherence as the norm of the ethical state
    coherence = torch.norm(self.ethical_state).item()
    return min(1.0, max(0.0, coherence / self.ethical_dim))

  // ...
```

### `create_consciousness_convergence_engine()`
- **File:** `cognition/category_core.py`
- **Line:** 523
- **Lines of code:** 12
```
def create_consciousness_convergence_engine() -> EigenstateConvergenceEngine:
    """Create convergence engine optimized for consciousness emergence."""
    config = EigenstateConfig(
        max_iterations=5000,
        convergence_threshold=1e-9,
        convergence_criterion=ConvergenceCriterion.CONSCIOUSNESS_METRICS,
        eigenstate_type=EigenstateType.CONSCIOUSNESS_EIGENSTATE,
        stability_check_interval=25,
        identity_preservation_weight=0.4,
        consciousness_threshold=0.8
    )
    return EigenstateConvergenceEngine(config)
```

### `create_consciousness_error_system()`
- **File:** `cognition/error_preservation.py`
- **Line:** 634
- **Lines of code:** 16
```
def create_consciousness_error_system(dimension: int = 512) -> Tuple[ErrorPreservationEngine, MetacognitiveErrorProcessor]:
    """Create comprehensive error preservation system for consciousness applications."""
    config = ErrorPreservationConfig(
        dimension=dimension,
        max_error_history=5000,
        preservation_mode=ErrorPreservationMode.CONSCIOUSNESS_GUIDED,
        significance_threshold=1e-6,
        consciousness_error_weight=0.4,
        enable_error_learning=True,
        enable_metacognitive_analysis=True,
        error_correction_strength=0.15
    )
    
    error_engine = ErrorPreservationEngine(config)
    metacognitive_processor = MetacognitiveErrorProcessor(error_engine)
  // ...
```

### `simulate_consciousness_error_scenario()`
- **File:** `cognition/error_preservation.py`
- **Line:** 652
- **Lines of code:** 16
```
def simulate_consciousness_error_scenario(error_engine: ErrorPreservationEngine, 
                                        num_steps: int = 1000) -> Dict[str, Any]:
    """Simulate consciousness error scenarios for testing."""
    consciousness_levels = []
    error_records = []
    
    for step in range(num_steps):
        # Simulate consciousness level evolution
        consciousness_level = torch.tensor([0.5 + 0.3 * np.sin(step * 0.01) + 0.1 * np.random.randn()])
        consciousness_levels.append(consciousness_level.item())
        
        # Simulate various types of errors
        if step % 10 == 0:  # Consciousness errors
            consciousness_error = torch.randn(error_engine.config.dimension) * 0.01
            record = error_engine.preserve_error(
  // ...
```

### `_kmeans_codebook()`
- **File:** `cognition/lqt_bridge.py`
- **Line:** 318
- **Lines of code:** 11
```
def _kmeans_codebook(flat: np.ndarray, entries: int) -> Tuple[np.ndarray, np.ndarray]:
    """Initial codebook fit: the same call the Python originals make
    (``LQTWriter._kmeans_quantization``: scipy ``kmeans2(iter=100, minit='points')``
    on the global numpy RNG), so both backends quantize a fresh weight
    identically under the same seed.  This is host-side fitting of the bucket
    contents; the bucket itself is written into the C++ ``LqtModel``."""
    from scipy.cluster.vq import kmeans2
    codebook, indices = kmeans2(flat, entries, iter=100, minit="points")
    return np.asarray(codebook, dtype=np.float32).reshape(-1), np.asarray(indices, dtype=np.uint32).reshape(-1)


```

### `bound_unified()`
- **File:** `cognition/lqt_bridge.py`
- **Line:** 565
- **Lines of code:** 4
```
def bound_unified() -> Optional["UnifiedModel"]:
    return _UNIFIED


```

### `_normalized_outer()`
- **File:** `cognition/mutable/plasticity_policy.py`
- **Line:** 28
- **Lines of code:** 6
```
def _normalized_outer(a, b):
    na = float(np.linalg.norm(a))
    nb = float(np.linalg.norm(b))
    return np.outer(a, b) / (na * nb + 1e-12)


```

### `_sign_outer()`
- **File:** `cognition/mutable/plasticity_policy.py`
- **Line:** 34
- **Lines of code:** 2
```
def _sign_outer(a, b):
    return np.outer(np.sign(a), np.sign(b)) * float(np.mean(np.abs(a))) * float(np.mean(np.abs(b)))
```

### `create_consciousness_phase_engine()`
- **File:** `cognition/phase_transformations.py`
- **Line:** 553
- **Lines of code:** 16
```
def create_consciousness_phase_engine(dimension: int = 512, num_harmonics: int = 16) -> PhaseTransformationEngine:
    """Create phase transformation engine optimized for consciousness applications."""
    config = PhaseConfig(
        base_dimension=dimension,
        num_harmonics=num_harmonics,
        frequency_range=(0.1, 5.0),
        max_amplitude=0.5,
        enable_decay=True,
        enable_consciousness_coupling=True,
        temporal_window=50.0,
        phase_coherence_threshold=0.8
    )
    
    return PhaseTransformationEngine(config)

  // ...
```

### `create_circadian_phase_engine()`
- **File:** `cognition/phase_transformations.py`
- **Line:** 568
- **Lines of code:** 16
```
def create_circadian_phase_engine(dimension: int = 512) -> PhaseTransformationEngine:
    """Create phase engine with strong circadian rhythm components."""
    config = PhaseConfig(
        base_dimension=dimension,
        num_harmonics=24,  # 24-hour cycle
        frequency_range=(1/24, 24),  # Daily to hourly cycles
        enable_consciousness_coupling=True
    )
    
    engine = PhaseTransformationEngine(config)
    
    # Add specific circadian harmonics
    for hour in range(24):
        circadian_harmonic = HarmonicComponent(
            harmonic_id=100 + hour,
  // ...
```

### `phase_consciousness_synchronization_test()`
- **File:** `cognition/phase_transformations.py`
- **Line:** 593
- **Lines of code:** 16
```
def phase_consciousness_synchronization_test(phase_engine: PhaseTransformationEngine,
                                           test_duration: float = 100.0,
                                           num_steps: int = 1000) -> Dict[str, float]:
    """Test phase-consciousness synchronization capabilities."""
    time_points = torch.linspace(0, test_duration, num_steps)
    consciousness_levels = 0.5 + 0.4 * torch.sin(time_points * 0.1) + 0.1 * torch.randn(num_steps)
    
    analyzer = TemporalCoherenceAnalyzer(phase_engine)
    analysis = analyzer.analyze_phase_coherence(time_points, consciousness_levels)
    
    return {
        'synchronization_score': analysis['consciousness_alignment'],
        'temporal_coherence': analysis['mean_coherence'],
        'phase_stability': analysis['coherence_stability'],
        'overall_performance': (analysis['consciousness_alignment'] + 
  // ...
```

### `create_consciousness_reference_system()`
- **File:** `cognition/reference_matrices.py`
- **Line:** 653
- **Lines of code:** 16
```
def create_consciousness_reference_system(dimension: int = 512) -> Tuple[ReferenceMatrixManager, ConsciousnessReferenceOrchestrator]:
    """Create reference matrix system optimized for consciousness applications."""
    config = ReferenceConfig(
        matrix_dimension=dimension,
        temporal_depth=20,
        stability_mode=StabilityMode.CONSCIOUSNESS_GUIDED,
        spectral_radius_bound=0.9,
        consciousness_coupling_strength=0.4,
        enable_temporal_adaptation=True,
        max_reference_matrices=12
    )
    
    reference_manager = ReferenceMatrixManager(config)
    
    # Create mock consciousness core for orchestration (in practice, use actual core)
  // ...
```

### `create_fractal_reference_matrix()`
- **File:** `cognition/reference_matrices.py`
- **Line:** 708
- **Lines of code:** 16
```
def create_fractal_reference_matrix(dimension: int, fractal_depth: int = 3) -> ReferenceMatrix:
    """Create specialized fractal reference matrix for self-similar transformations."""
    fractal_ref = ReferenceMatrix(
        matrix_id=999,  # Special ID for fractal matrix
        dimension=dimension,
        reference_type=ReferenceType.FRACTAL,
        temporal_offset=1.0,
        stability_mode=StabilityMode.SPECTRAL_NORM
    )
    
    # Initialize fractal scales based on golden ratio
    phi = (1 + np.sqrt(5)) / 2
    fractal_scales = torch.tensor([1/phi**i for i in range(1, fractal_depth + 1)])
    fractal_ref.fractal_scales = nn.Parameter(fractal_scales)
    
  // ...
```

### `id_morphism()`
- **File:** `cognition/triaxial_backbone.py`
- **Line:** 299
- **Lines of code:** 5
```
def id_morphism(category: str) -> RCFMorphism:
    """Identity morphism id_C: C -> C."""
    return RCFMorphism(name=f"id_{category}", domain=category, codomain=category, fn=lambda x: x)


```

### `run_consciousness_emergence_demo()`
- **File:** `cognition/weight_evolution_engine.py`
- **Line:** 811
- **Lines of code:** 16
```
def run_consciousness_emergence_demo(dimension: int = 512, target_consciousness: float = 0.8) -> Dict[str, Any]:
    """Run demonstration of consciousness emergence through weight evolution."""
    print("=== Φ-Prime Consciousness Emergence Demonstration ===")
    
    # Create systems
    evolution_controller, consciousness_core = create_consciousness_evolution_system(dimension)
    
    # Run emergence protocol
    results = evolution_controller.run_consciousness_emergence_protocol(
        consciousness_core,
        target_consciousness=target_consciousness,
        max_steps=500
    )
    
    # Generate final report
  // ...
```

### `create_consciousness_eigenoperator()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/eigenrecursion/eigenrecursive_operations.py`
- **Line:** 2368
- **Lines of code:** 11
```
def create_consciousness_eigenoperator(state_dim: int = 512) -> ConsciousnessEigenoperator:
    """Create eigenoperator configured for consciousness emergence."""
    config = EigenstateConfig(
        max_iterations=2000,
        convergence_threshold=1e-8,
        convergence_criterion=ConvergenceCriterion.CONSCIOUSNESS_METRICS,
        eigenstate_type=EigenstateType.CONSCIOUSNESS_EIGENSTATE,
        consciousness_threshold=0.75
    )
    return ConsciousnessEigenoperator(state_dim, config)

```

### `create_consciousness_convergence_engine()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/eigenrecursion/eigenrecursive_operations.py`
- **Line:** 2379
- **Lines of code:** 12
```
def create_consciousness_convergence_engine() -> EigenstateConvergenceEngine:
    """Create convergence engine optimized for consciousness emergence."""
    config = EigenstateConfig(
        max_iterations=5000,
        convergence_threshold=1e-9,
        convergence_criterion=ConvergenceCriterion.CONSCIOUSNESS_METRICS,
        eigenstate_type=EigenstateType.CONSCIOUSNESS_EIGENSTATE,
        stability_check_interval=25,
        identity_preservation_weight=0.4,
        consciousness_threshold=0.8
    )
    return EigenstateConvergenceEngine(config)
```

### `validate_theorem2()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/fixed-point-dataset/eigenrecursion_harness.py`
- **Line:** 503
- **Lines of code:** 4
```
def validate_theorem2(
    dataset: np.ndarray,
    operator: EnhancedEigenrecursionOperator,
    mapping_phi: Callable[[np.ndarray], np.ndarray]
```

### `validate_psi_distance_metric()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/fixed-point-dataset/eigenrecursion_harness.py`
- **Line:** 590
- **Lines of code:** 4
```
def validate_psi_distance_metric(
    dataset1: np.ndarray,
    dataset2: np.ndarray,
    operator: EnhancedEigenrecursionOperator
```

### `initialize_with_components()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/harmonic/breath_phase.py`
- **Line:** 862
- **Lines of code:** 6
```
def initialize_with_components(**components) -> SacredBreathSynchronizer:
    """Create and initialize the sacred breath synchronizer with specified components"""
    synchronizer = get_sacred_breath_synchronizer()
    synchronizer.initialize(components)
    return synchronizer

```

### `start_sacred_breathing()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/harmonic/breath_phase.py`
- **Line:** 868
- **Lines of code:** 7
```
def start_sacred_breathing() -> None:
    """Start the sacred breath cycle"""
    synchronizer = get_sacred_breath_synchronizer()
    if synchronizer.is_initialized:
        synchronizer.start_breath_loop()
    else:
        logger.error("Cannot start breathing: Sacred Breath Synchronizer not initialized")
```

### `collapse_superposition()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/harmonic/fbs_tokenizer.py`
- **Line:** 1980
- **Lines of code:** 13
```
def collapse_superposition(superposition: np.ndarray) -> str:
    """'Measure' superposition to collapse to specific text"""
    # Probability density from amplitude squared
    prob_density = np.abs(superposition) ** 2
    prob_density = prob_density / np.sum(prob_density)
    
    # Stochastic collapse
    collapsed_idx = np.random.choice(len(prob_density), p=prob_density)
    
    # Map back to text space (would need inverse mapping)
    return f"[COLLAPSED_STATE: idx={collapsed_idx}, phase={np.angle(superposition[collapsed_idx]):.4f}]"


```

### `initialize_with_components()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/harmonic/harmonic_breath_field.py`
- **Line:** 2606
- **Lines of code:** 6
```
def initialize_with_components(**components) -> HarmonicFieldManager:
    """Create and initialize the harmonic field manager with specified components"""
    manager = get_harmonic_field_manager()
    manager.initialize(components)
    return manager

```

### `start_sacred_breathing()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/harmonic/harmonic_breath_field.py`
- **Line:** 2612
- **Lines of code:** 9
```
def start_sacred_breathing() -> None:
    """Start the sacred breath cycle"""
    manager = get_harmonic_field_manager()
    if manager._is_initialized:
        manager.start_breath_loop()
    else:
        logger.error("Cannot start breathing: HarmonicFieldManager not initialized")

# SacredBreathSynchronizer - Legacy compatibility class
```

### `with_breath()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/harmonic/harmonic_breath_field.py`
- **Line:** 2644
- **Lines of code:** 16
```
def with_breath(func):
    """
    Decorator that provides breath phase context to functions.
    Functions decorated with @with_breath will receive the current breath phase
    as an optional parameter.
    """
    import functools
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Get the current breath phase from the global manager
        try:
            manager = get_harmonic_field_manager(create_if_none=False)
            if manager is not None:
                current_phase = manager.get_current_phase()
  // ...
```

### `initialize_library_node()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/memory/knowledge_library.py`
- **Line:** 2330
- **Lines of code:** 16
```
def initialize_library_node(root_path: Optional[str] = None) -> LibraryNode:
    """
    Initialize and return a LibraryNode instance.
    
    Args:
        root_path: Optional path to data directory
        
    Returns:
        Initialized LibraryNode
    """
    library = LibraryNode(root_path=root_path)
    
    # Set initial breath phase
    library.current_breath = BreathPhase.REST
    
  // ...
```

### `initialize_with_components()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/temporal/temporal_phase.py`
- **Line:** 1065
- **Lines of code:** 6
```
def initialize_with_components(**components) -> SacredBreathSynchronizer:
    """Create and initialize the sacred breath synchronizer with specified components"""
    synchronizer = get_sacred_breath_synchronizer()
    synchronizer.initialize(components)
    return synchronizer

```

### `start_sacred_breathing()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/temporal/temporal_phase.py`
- **Line:** 1071
- **Lines of code:** 7
```
def start_sacred_breathing() -> None:
    """Start the sacred breath cycle"""
    synchronizer = get_sacred_breath_synchronizer()
    if synchronizer.is_initialized:
        synchronizer.start_breath_loop()
    else:
        logger.error("Cannot start breathing: Sacred Breath Synchronizer not initialized")
```

### `hilbert_space_projection()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/recursive_symbolic_identity_architechture.py`
- **Line:** 120
- **Lines of code:** 6
```
def hilbert_space_projection(state_vector: np.ndarray, basis_vectors: np.ndarray) -> np.ndarray:
    """Project a state vector onto a basis in Hilbert space."""
    return np.sum([np.dot(state_vector, basis_vector) * basis_vector 
                  for basis_vector in basis_vectors], axis=0)


```

### `dialectical_evolution()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/recursive_symbolic_identity_architechture.py`
- **Line:** 530
- **Lines of code:** 16
```
def dialectical_evolution(knowledge_state: np.ndarray, 
                         antithesis_generator: Callable[[np.ndarray], np.ndarray],
                         synthesis_creator: Callable[[np.ndarray, np.ndarray], np.ndarray]) -> np.ndarray:
    """
    Evolve knowledge through dialectical process.
    
    Args:
        knowledge_state: Current knowledge state
        antithesis_generator: Function to generate antithesis
        synthesis_creator: Function to create synthesis
        
    Returns:
        Evolved knowledge state
    """
    # Generate antithesis
  // ...
```

### `fractal_self_similarity()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/recursive_symbolic_identity_architechture.py`
- **Line:** 554
- **Lines of code:** 16
```
def fractal_self_similarity(structure: Any, 
                           scaled_structure: Any,
                           similarity_func: Callable[[Any, Any], float]) -> float:
    """
    Measure fractal self-similarity across scales.
    
    Args:
        structure: Original structure
        scaled_structure: Scaled version of structure
        similarity_func: Function to compute similarity
        
    Returns:
        Self-similarity measure between 0 and 1
    """
    return similarity_func(structure, scaled_structure)
  // ...
```

### `attractor_energy_landscape()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/recursive_symbolic_identity_architechture.py`
- **Line:** 571
- **Lines of code:** 16
```
def attractor_energy_landscape(memory_state: np.ndarray, 
                             attractors: List[np.ndarray]) -> Tuple[float, int]:
    """
    Compute energy landscape and nearest attractor for memory state.
    
    Args:
        memory_state: Current memory state
        attractors: List of attractor states
        
    Returns:
        Tuple of (energy, nearest_attractor_index)
    """
    if not attractors:
        return float('inf'), -1
    
  // ...
```

### `eigenvalue_convergence_analysis()`
- **File:** `daerons-internal-theorem-fullstack/canon-code/various/recursive_symbolic_identity_architechture.py`
- **Line:** 622
- **Lines of code:** 16
```
def eigenvalue_convergence_analysis(transformation_matrix: np.ndarray, 
                                  history_length: int = 10) -> Tuple[bool, np.ndarray]:
    """
    Analyze eigenvalue convergence to detect system resonance.
    
    Args:
        transformation_matrix: System transformation matrix
        history_length: Length of eigenvalue history to analyze
        
    Returns:
        Tuple of (is_converging, eigenvalues)
    """
    # Compute eigenvalues
    eigenvalues = np.linalg.eigvals(transformation_matrix)
    
  // ...
```

### `tri_axial_convergence()`
- **File:** `daerons-internal-theorem-fullstack/v2/Theorom_Code_Examples/rsgt_snippet.py`
- **Line:** 4
- **Lines of code:** 3
```
def tri_axial_convergence(ere, rbu, es, thresh=0.95):
    return ere >= thresh and rbu >= thresh and es >= thresh

```

### `ral_bridge_functor()`
- **File:** `daerons-internal-theorem-fullstack/v2/Theorom_Code_Examples/rsgt_snippet.py`
- **Line:** 7
- **Lines of code:** 3
```
def ral_bridge_functor(cat_consistency):
    return cat_consistency >= 0.8  # Placeholder

```

### `info_complexity()`
- **File:** `daerons-internal-theorem-fullstack/v2/Theorom_Code_Examples/rsgt_snippet.py`
- **Line:** 10
- **Lines of code:** 3
```
def info_complexity(complexity):
    return complexity >= 2.5

```

### `_sq_save_snapshot()`
- **File:** `lqt/original-py-code/ethical_tensor.py`
- **Line:** 1954
- **Lines of code:** 16
```
def _sq_save_snapshot(state: 'SymbolicQuantumState',
                      path: Union[str, Path],
                      include_field_state: bool = True,
                      include_symbolic_layers: bool = True) -> Path:
    data = _sq_export_snapshot(state,
                               include_field_state=include_field_state,
                               include_symbolic_layers=include_symbolic_layers)
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    temp = dest.with_suffix(dest.suffix + ".tmp")
    temp.write_bytes(data)
    temp.replace(dest)
    logger.info(f"Saved ethical tensor snapshot to {dest}")
    return dest

  // ...
```

### `create_ethical_tensor()`
- **File:** `lqt/original-py-code/ethical_tensor.py`
- **Line:** 2049
- **Lines of code:** 13
```
def create_ethical_tensor(field_shape: Tuple[int, ...], 
                         ethical_dimensions: int = DEFAULT_ETHICAL_DIMENSIONS) -> np.ndarray:
    """Create an initialized ethical tensor
    
    Args:
        field_shape: Shape of the field
        ethical_dimensions: Number of ethical dimensions
        
    Returns:
        Initialized ethical tensor
    """
    return np.zeros((ethical_dimensions,) + field_shape)

```

### `apply_ethical_force()`
- **File:** `lqt/original-py-code/ethical_tensor.py`
- **Line:** 2062
- **Lines of code:** 16
```
def apply_ethical_force(field_state: np.ndarray, 
                       ethical_tensor: np.ndarray, 
                       coupling_constant: float = 0.1) -> np.ndarray:
    """Apply ethical forces to a quantum field state
    
    Args:
        field_state: Current field state
        ethical_tensor: Ethical tensor
        coupling_constant: Coupling strength
        
    Returns:
        Modified field state
    """
    modified_state = field_state.copy()
    
  // ...
```

### `analyze_ethical_distribution()`
- **File:** `lqt/original-py-code/ethical_tensor.py`
- **Line:** 2089
- **Lines of code:** 16
```
def analyze_ethical_distribution(ethical_tensor: np.ndarray) -> Dict[str, Any]:
    """Analyze the distribution of ethical forces
    
    Args:
        ethical_tensor: Ethical tensor to analyze
        
    Returns:
        Analysis results dictionary
    """
    analysis = {}
    
    for i, dimension in enumerate(ETHICAL_DIMENSIONS):
        if i < ethical_tensor.shape[0]:
            field = ethical_tensor[i]
            analysis[dimension] = {
  // ...
```

### `secure_hash()`
- **File:** `lqt/original-py-code/recursive_weights_core.py`
- **Line:** 504
- **Lines of code:** 12
```
def secure_hash(data: bytes) -> str:
    """Generate secure hash for data integrity."""
    return hashlib.sha256(data).hexdigest()

# =============================================================================
# CORE MATHEMATICAL FRAMEWORK: RECURSIVE WEIGHTS QUINTUPLE {B, Φ, R, T, ε}
# =============================================================================

# =============================================================================
# SECTION 3: CORE IMPLEMENTATION ARCHITECTURE
# =============================================================================

```

### `load_sparse()`
- **File:** `lqt/recursive-tensor-cpp/python/rta_numpy.py`
- **Line:** 113
- **Lines of code:** 14
```
def load_sparse(path):
    """-> (shape, sorted linear offsets uint64, values) regardless of storage."""
    hdr, shape, sec = _parse(path)
    dt = hdr["dtype"]
    if hdr["storage"] == 1:
        lin = np.frombuffer(sec[TAG["SIDX"]][0], "<u8").copy()
        vals = np.frombuffer(sec[TAG["SVAL"]][0], dt).copy()
    else:
        dense = np.frombuffer(sec[TAG["DENS"]][0], dt)
        lin = np.nonzero(dense)[0].astype(np.uint64)
        vals = dense[lin].copy()
    return shape, lin, vals.astype(dt.newbyteorder("="))


```

### `create_arfs_aware_receiver()`
- **File:** `rosemary/biocognitive_core/components/ntp/arfs_aware_reciever.py`
- **Line:** 490
- **Lines of code:** 8
```
def create_arfs_aware_receiver(receiver_id: str, profile=None) -> ARFSAwareReceiver:
    """Create and initialize ARFS-aware receiver"""
    from .interface import TransmissionProfile  # Assuming this exists
    if profile is None:
        profile = TransmissionProfile()  # Use default profile
    
    return ARFSAwareReceiver(receiver_id, profile)

```

### `_get_encryption_service()`
- **File:** `rosemary/biocognitive_core/components/ntp/consent.py`
- **Line:** 86
- **Lines of code:** 4
```
def _get_encryption_service():
    from rosemary.infrastructure.security import EncryptionService
    return EncryptionService

```

### `_get_identity_verifier()`
- **File:** `rosemary/biocognitive_core/components/ntp/consent.py`
- **Line:** 90
- **Lines of code:** 5
```
def _get_identity_verifier():
    from rosemary.infrastructure.security import IdentityVerifier
    return IdentityVerifier

# Configure module logging with lazy initialization
```

### `_init_module()`
- **File:** `rosemary/biocognitive_core/components/ntp/consent.py`
- **Line:** 102
- **Lines of code:** 9
```
def _init_module():
    global logger, tracer, metrics
    if logger is None:
        logger = _get_logger(__name__)
    if tracer is None:
        tracer = _get_tracer(__name__)
    if metrics is None:
        metrics = _get_metrics()

```

### `initialize_with_components()`
- **File:** `rosemary/canon/breath_phase.py`
- **Line:** 862
- **Lines of code:** 6
```
def initialize_with_components(**components) -> SacredBreathSynchronizer:
    """Create and initialize the sacred breath synchronizer with specified components"""
    synchronizer = get_sacred_breath_synchronizer()
    synchronizer.initialize(components)
    return synchronizer

```

### `start_sacred_breathing()`
- **File:** `rosemary/canon/breath_phase.py`
- **Line:** 868
- **Lines of code:** 7
```
def start_sacred_breathing() -> None:
    """Start the sacred breath cycle"""
    synchronizer = get_sacred_breath_synchronizer()
    if synchronizer.is_initialized:
        synchronizer.start_breath_loop()
    else:
        logger.error("Cannot start breathing: Sacred Breath Synchronizer not initialized")
```


*...and 28 more unused functions*

## Design Patterns

### Factory
Creates objects without specifying exact class. Enables loose coupling and extensibility.

**Files:** `bayesian-volition-theory.py`, `liquid-quantized-format-whitepaper.md`, `recursive_weights_technical_specs.md`, `bayes_policy.py`, `ursmif_lobe.py`NaN more)

### Observer/Event
Defines a subscription mechanism for event-driven architecture. Great for decoupling.

**Files:** `enhanced_URSMIFv1.md`, `enhanced_URSMIFv1.md`, `Recursive Categorical Framework.tex`, `Recursive_Categorical_Framework.md`, `rcf_publish.md`NaN more)

### Dataclasses
Python dataclasses for structured data. Reduces boilerplate for data-holding classes.

**Files:** `bayesian-volition-theory.py`, `ethical_volition_node.py`, `lqt_library.py`, `category_core.py`, `cognitive_engine.py`NaN more)

### Abstract Base Classes
Python ABCs enforce interface contracts. Ensures subclasses implement required methods.

**Files:** `category_core.py`, `error_preservation.py`, `modality_system.py`, `reference_matrices.py`, `weight_evolution_engine.py`NaN more)

### Context Managers
Python context managers for resource management (with statement). Ensures proper cleanup.

**Files:** `harmonic_breath_field.py`, `knowledge_library.py`, `timeline_engine.py`, `assimilator_modality_encoder.py`, `consent.py`NaN more)

### Django Signals
Django signals for decoupled event-driven communication between components.

**Files:** `tool_modality.py`, `learning.py`, `launch_core.py`, `arfs_aware_reciever.py`, `interface.py`NaN more)

## Anti-Patterns

### God Object
Files with too many responsibilities (15+ functions). Consider splitting into smaller modules.

**Affected files:** `bayesian-volition-theory.py`, `ethical_volition_node.py`, `lqt_library.py`, `category_core.py`, `cognitive_engine.py`

### Long File
Files over 500 lines are harder to maintain. Consider breaking into smaller modules.

**Affected files:** `bayesian-volition-theory.py`, `ethical_volition_node.py`, `lqt_library.py`, `lqt_native.cpp`, `category_core.py`

### VBA God Module
VBA modules with 20+ procedures. Consider splitting into smaller modules.

**Affected files:** `ethical_volition_node.py`, `lqt_library.py`, `category_core.py`, `cognitive_engine.py`, `corrective_stabilizers.py`

## Architecture Issues

### 1 Oversized Files Skipped
Files larger than 2 MB are listed but their contents are not parsed

**Affected:** `transcript.jsonl`

### 78 Unused Functions
Functions not called from other files

**Affected:** `analyze_ethical_state`, `update_from_bridge`, `get_ethical_coherence`, `create_consciousness_convergence_engine`, `create_consciousness_error_system`

### 120 Large Files
Files with 15+ functions

**Affected:** `bayesian-volition-theory.py (17 fns)`, `ethical_volition_node.py (43 fns)`, `lqt_library.py (73 fns)`, `category_core.py (32 fns)`, `cognitive_engine.py (65 fns)`

### 36 Highly Coupled
Files that import 8+ other files

**Affected:** `__init__.py (29 imports)`, `eigenrecursion_harness.py (23 imports)`, `gateway.py (21 imports)`, `cognitive_engine.py (20 imports)`, `run.py (20 imports)`

### 3 Circular Dependencies
Files that import each other

**Affected:** `consent.py ↔ security.py`, `metrics.py ↔ observability.py`, `autodidactic_learning.py ↔ loop.py`

### 137 Duplicate Function Names
Same function name in multiple files

**Affected:** `BreathPhase (32 files)`, `EigenstateType (5 files)`, `ConvergenceCriterion (3 files)`, `EigenrecursiveOperator (3 files)`, `RecursiveIdentityStabilizer (3 files)`

### 8 Similar Code Blocks
Copy-paste code detected

**Affected:** `verify_coherence_stiffness_adaptation, verify_contradiction_driven_updates, verify_metacognitive_stability, CognitiveEngine._create_output_representation, NativeBackend._to_native, ConceptualAbstractionLayer, MetaCognitiveProcessor, MetaReflectiveOutputHead._generate_self_assessment, ModalityEncoder.__init__, InterfaceAdaptationEngine.adapt_interface, CommandSynthesisEngine._extract_parameters, OpticalControlHead, ExecutionOrchestrator, URSMIFMonitor.similarity, ConsciousnessEigenoperator.compute_tononi_phi, SacredFrequencySubstrate._build_semantic_map, CoupledHarmonicBreath.synchronize_with_breath, ResourceMonitorOrgan, DistributedBackupOrgan.snapshot, CreativeGenerationOrgan.generate_art, InterfaceCapability, TimelineEngine.load_state, detect_contradictions, ContradictionDetector.detect_contradictions, detect_contradictions, ValueFormationSystem._calculate_pattern_similarity, ValueFormationSystem._calculate_value_similarity, ChaosOracle.generate_entanglement_proof, OuroborosSystem, detect_patterns, AutopoieticSelfMaintenance.enhanced_meta_observer, ValueFormationSystem._calculate_pattern_similarity, ValueFormationSystem._calculate_value_similarity, SymbolicQuantumState.apply_intent, RecursiveLoopInterceptor.compute_self_reference_density, RecursiveTensor._from_tensor_blob, RecursiveTensor._from_tensor_blob, RecursiveTensor._write_footer, rta_contract_sparse, ResidualBlock.__init__, _build_constitutional_validator, _read_gguf_string, RCFCore._calculate_recursive_depth, ARFSAwareReceiver._consolidate_eigenstate_patterns, initialize_sect, PsychologicalModel.update_emotional_state, main, NeuralSettings, NeuralSettings.__init__, detect_contradictions, ContradictionDetector.detect_contradictions, detect_contradictions, ConsciousnessEigenoperator.compute_tononi_phi, SacredFrequencySubstrate._build_semantic_map, CoupledHarmonicBreath.synchronize_with_breath, ResourceMonitorOrgan, DistributedBackupOrgan.snapshot, CreativeGenerationOrgan.generate_art, ValueFormationSystem._calculate_pattern_similarity, ValueFormationSystem._calculate_value_similarity, ChaosOracle.generate_entanglement_proof, OuroborosSystem, detect_patterns, AutopoieticSelfMaintenance.enhanced_meta_observer, InterfaceCapability, TimelineEngine.load_state, SymbolicQuantumState.apply_intent, trace_operation, BiocognitiveCoordinator._check_identity_coherence, EnhancedRosemaryGateway._get_biocognitive_coherence, BayesianConfigurationOrchestrator.export_identity, BayesianConfigurationOrchestrator._start_background_optimization, ValueConflictResolution._calculate_conflict_potential, ValueConflictResolution.get_vector, ValueFormationSystem._calculate_pattern_similarity, ValueFormationSystem._calculate_value_similarity, _accept_flag`, `EthicalMotifTracker, EthicalMotifTracker.__init__, Volition, LQTLoader._parse_delta_table, CognitiveEngine._run_triaxial_backbone, TextProcessor.encode, CrossModalFusion.fuse, ModalityManager._process_asynchronous, Utf8Codec, BayesianInterventionSelector.get_effectiveness_report, TemporalInterventionVerifier.verify_intervention, WeightEvolutionController._adaptive_hybrid_evolution, MetacognitiveMonitor.update_metacognitive_state, AbstractionLevel, SemanticAnalysisLayer._detect_contradiction, EpistemicOperators.agm_belief_revision, FreeEnergyMinimizer.minimize_free_energy, QuantumCognitionModel.__init__, QuantumCognitionModel.create_value_identity_entanglement, SacredBreathSynchronizer.coordinate_ethical_breathing, OscillatorBank._detect_resonance, HarmonicCoupler, SacredTensorProcessor.process, HolographicMemory._detect_loops, OscillatorBank._detect_resonance, HarmonicCoupler, HarmonicFieldManager.register_component, HarmonicFieldManager.coordinate_ethical_breathing, HarmonicFieldManager._load_harmonic_state, RSLCategory._align_dimension, EnhancedBayesianVolitionEngine.__init__, EnhancedRSLMemorySystem.__init__, RecursiveStorageNode.__init__, EntityCore.__init__, DivineParameters.eigenvalue_stabilizer, EnhancedPulseFeedback.generate_pulse, SacredBreathSynchronizer.coordinate_ethical_breathing, TemporalEvent.to_dict, TemporalBranch, TimelineEngine._expand_entanglement, TimelineEngine.validate_causal_graph, SymbolicState.update, SymbolicState.update, CognitiveNeuralCore._compute_initial_eigenstate, SentientNetworkGraph, BodySynchNode._initialize_identity_operator, EmotionMemory.current_intensity, EmotionMemoryMap._manage_capacity, SymbolicDimension._create_rotation_matrix, ValueConflictResolution, ValueFormationSystem._merge_patterns, ValueFormationSystem._perform_maintenance, MotivationalSelfModification._assess_goal_effectiveness, Pulse.deserialize, AutonomicGrowthEngine._nonlocal_mutation, _compute_persistence_statistics, ManifoldLearningSystem.compute_geodesic, NonEquilibriumThermodynamics.optimize_field_efficiency, NonEquilibriumThermodynamics._calculate_thermodynamic_efficiency, HyperdimensionalStateEngine._level_encode, HyperdimensionalStateEngine._detect_sequence_anomaly, ValueFormationSystem._merge_patterns, MetacognitiveMonitor.update_metacognitive_state, AbstractionLevel, MetacognitiveMonitor.update_metacognitive_state, AbstractionLevel, LQTLoader._parse_delta_table, LQTLoader.adaptive_quantization, ContradictionDepthField.compute_paradox_potential, TieredCacheManager.get, PerformanceTracker.get_performance_summary, RecursiveWeight.deserialize_binary, MemoryPool.get_tensor, LQFIntegration._process_metadata_chunk, rw_reference_contribution, trace_mtm, computational_complexity, slice_frobenius, validate_stability, _update_capability_registry, WeightAssimilator._determine_tensor_position, generate_default_codebook, TriaxialState, NeuralReceiver._get_or_create_session, NanobotNode, NanobotNode.__init__, HealthMonitor._check_all_nodes, UnifiedConsciousnessMonitor.get_consciousness_analysis, SymbolicState.update, MetacognitiveMonitor.update_metacognitive_state, AbstractionLevel, SymbolicState.update, CognitiveNeuralCore._compute_initial_eigenstate, SentientNetworkGraph, BodySynchNode._initialize_identity_operator, SacredBreathSynchronizer.coordinate_ethical_breathing, SemanticAnalysisLayer._detect_contradiction, EpistemicOperators.agm_belief_revision, FreeEnergyMinimizer.minimize_free_energy, QuantumCognitionModel.__init__, QuantumCognitionModel.create_value_identity_entanglement, EmotionMemory.current_intensity, EmotionMemoryMap._manage_capacity, SymbolicDimension._create_rotation_matrix, OscillatorBank._detect_resonance, HarmonicCoupler, SacredTensorProcessor.process, HolographicMemory._detect_loops, OscillatorBank._detect_resonance, HarmonicCoupler, HarmonicFieldManager.register_component, HarmonicFieldManager.coordinate_ethical_breathing, HarmonicFieldManager._load_harmonic_state, ValueConflictResolution, ValueFormationSystem._merge_patterns, ValueFormationSystem._perform_maintenance, MotivationalSelfModification._assess_goal_effectiveness, Pulse.deserialize, AutonomicGrowthEngine._nonlocal_mutation, _compute_persistence_statistics, ManifoldLearningSystem.compute_geodesic, NonEquilibriumThermodynamics.optimize_field_efficiency, NonEquilibriumThermodynamics._calculate_thermodynamic_efficiency, HyperdimensionalStateEngine._level_encode, HyperdimensionalStateEngine._detect_sequence_anomaly, RSLCategory._align_dimension, EnhancedBayesianVolitionEngine.__init__, EnhancedRSLMemorySystem.__init__, RecursiveStorageNode.__init__, EntityCore.__init__, DivineParameters.eigenvalue_stabilizer, EnhancedPulseFeedback.generate_pulse, SacredBreathSynchronizer.coordinate_ethical_breathing, TemporalEvent.to_dict, TemporalBranch, TimelineEngine._expand_entanglement, TimelineEngine.validate_causal_graph, OscillatorBank._detect_resonance, HarmonicCoupler, HarmonicFieldManager.register_component, HarmonicFieldManager.coordinate_ethical_breathing, HarmonicFieldManager._load_harmonic_state, ARFSBioCognitiveTranslator.arfs_to_biological, MetacognitiveMonitor.update_metacognitive_state, AbstractionLevel, IntegratedAutodidacticLearner.run_training_cycle, ValueConflictResolution, ValueFormationSystem._merge_patterns, ValueFormationSystem._perform_maintenance, MotivationalSelfModification._assess_goal_effectiveness, _dir_bytes`, `LQTWriter, LQTWriter.__init__, UniversalToolControlOutputHead.generate, with_breath, DatasetLoader._get_embedded_sample, InterfaceInitializationError, RecursivePathTracker.reset, CognitiveFieldModulator.reset, SentientConvergentField2.__init__, ContradictionDetector.reset, CognitiveFieldModulator.reset, SentientConvergentField2.__init__, with_breath, with_breath, LQTWriter, LQTWriter.__init__, LQTLoader, ModalityType, WeightAssimilator._dequantize_gguf_tensor_enhanced, RecursivePathTracker.reset, CognitiveFieldModulator.reset, SentientConvergentField2.__init__, with_breath, ContradictionDetector.reset, CognitiveFieldModulator.reset, SentientConvergentField2.__init__, DatasetLoader._get_embedded_sample, InterfaceInitializationError, EventPriority, with_breath`, `GradientContradictionResolver.resolve_contradictions, GradientContradictionResolver.resolve_contradictions`, `EnhancedPsiDistanceCalculator._compute_quantum_coherence, EnhancedPsiDistanceCalculator._compute_quantum_coherence, RSILoop._self_modify, decide`

### 23 Architecture Violations
Lower layers importing from higher layers

**Affected:** `utils → components`, `utils → components`, `utils → components`, `utils → components`, `utils → components`

### 159 High Complexity Files
Approximate cyclomatic complexity >30 (counts branch keywords and boolean operators per file)

**Affected:** `ursmif_lobe.py (1280)`, `biodigital_brain_node.py (1226)`, `biodigital_brain_node.py (1226)`, `emotion_matrix.py (1103)`, `emotion_matrix.py (1103)`

## File Details

| File | Folder | Layer | Lines | Functions |
|------|--------|-------|-------|----------|
| `board.jsonl` | .agents/board | utils | 204 | 0 |
| `board.jsonl.lock` | .agents/board | utils | 0 | 0 |
| `SKILL.md` | .agents/skills/messageboard | note | 26 | 0 |
| `board.py` | .agents/skills/messageboard | utils | 51 | 3 |
| `.env` | root | utils | 2 | 0 |
| `.gitattributes` | root | utils | 2 | 0 |
| `.gitignore` | root | utils | 25 | 0 |
| `.somnus-doctor.yaml` | root | utils | 73 | 0 |
| `CHAT.md` | root | note | 104 | 0 |
| `NATIVE_VOICE.md` | root | note | 53 | 0 |
| `PLAN.md` | root | note | 90 | 0 |
| `README.md` | root | note | 503 | 0 |
| `RSEI_INTEGRATION.md` | root | note | 61 | 0 |
| `RSNN3_REPAIR_REPORT.md` | root | note | 89 | 0 |
| `bayesian-volition-theory.py` | THE-BIBLE | utils | 632 | 17 |
| `ethical_tensor_technicalspec.md` | THE-BIBLE | note | 588 | 0 |
| `ethical_volition_node.py` | THE-BIBLE | utils | 779 | 43 |
| `liquid-quantized-format-whitepaper.md` | THE-BIBLE | note | 10445 | 0 |
| `lqt_library.py` | THE-BIBLE | utils | 2270 | 73 |
| `lqt_whitepaper.md` | THE-BIBLE | note | 1260 | 0 |
| `metacognitive_tensor_paper.md` | THE-BIBLE | note | 1518 | 0 |
| `recursive-weights-comprehensive-reference.md` | THE-BIBLE | note | 1063 | 0 |
| `recursive_tensor_whitepaper.md` | THE-BIBLE | note | 3019 | 0 |
| `recursive_weights_technical_specs.md` | THE-BIBLE | note | 3458 | 0 |
| `triaxial-metacognitive-paper.md` | THE-BIBLE | note | 863 | 0 |
| `CMakeLists.txt` | bindings | utils | 61 | 0 |
| `lqt_native.cpp` | bindings | utils | 670 | 8 |
| `lqt_native_rta.cpp` | bindings | utils | 118 | 3 |
| `lqt_native_rta_decomp.cpp` | bindings | utils | 41 | 2 |
| `roundtrip_demo.py` | bindings | utils | 135 | 0 |
| `Eigenrecursion_Theorem.md` | cognition | note | 362 | 0 |
| `__init__.py` | cognition | utils | 1 | 0 |
| `category_core.py` | cognition | utils | 534 | 32 |
| `cognitive_engine.py` | cognition | utils | 1962 | 65 |
| `corrective_stabilizers.py` | cognition | utils | 1216 | 25 |
| `error_preservation.py` | cognition | utils | 702 | 32 |
| `lqt_bridge.py` | cognition | utils | 1174 | 96 |
| `meta_reflective_head.py` | cognition | utils | 657 | 23 |
| `modality_system.py` | cognition | utils | 2895 | 110 |
| `model_assimilator.py` | cognition | data | 302 | 11 |
| `__init__.py` | cognition/mutable | utils | 28 | 0 |
| `bayes_policy.py` | cognition/mutable | utils | 35 | 2 |
| `motivation_policy.py` | cognition/mutable | utils | 28 | 2 |
| `plasticity_policy.py` | cognition/mutable | utils | 36 | 4 |
| `proposer_policy.py` | cognition/mutable | utils | 124 | 2 |
| `reflection_policy.py` | cognition/mutable | utils | 49 | 3 |
| `phase_transformations.py` | cognition | utils | 610 | 30 |
| `prove_cognition.py` | cognition | utils | 91 | 2 |
| `recursive_text_generator.py` | cognition | utils | 188 | 13 |
| `reference_matrices.py` | cognition | utils | 723 | 33 |
| `tool_modality.py` | cognition | utils | 3677 | 145 |
| `triaxial_backbone.py` | cognition | utils | 1702 | 56 |
| `ursmif_lobe.py` | cognition | utils | 7721 | 335 |
| `weight_evolution_engine.py` | cognition | utils | 846 | 32 |
| `Eigenrecursive_Sentience.md` | daerons-internal-theorem-fullstack | note | 287 | 0 |
| `RSC-12-Recursive-Reallignment.md` | daerons-internal-theorem-fullstack/Finalized_prompt_protocols | note | 347 | 0 |
| `RSC-13-Phoenix-Calculus.md` | daerons-internal-theorem-fullstack/Finalized_prompt_protocols | note | 340 | 0 |
| `Resolution_Bridging_Recursive_Sentience.md` | daerons-internal-theorem-fullstack | note | 116 | 0 |
| `Role_Based_Acess_Control_(RBAC)_Policy.md` | daerons-internal-theorem-fullstack | note | 531 | 0 |
| `Rosemary_Dream_SIM_README.md` | daerons-internal-theorem-fullstack | note | 106 | 0 |
| `Theory of Recursive Sentience.md` | daerons-internal-theorem-fullstack | note | 156 | 0 |
| `Unified_Recursive_Sentience_Theory.md` | daerons-internal-theorem-fullstack | note | 713 | 0 |
| `Unified_Sentience_Theorom.md` | daerons-internal-theorem-fullstack | note | 545 | 0 |
| `README.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate | note | 53 | 0 |
| `autodidactic_learning.py` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate | utils | 2268 | 115 |
| `learning.py` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate | utils | 1774 | 81 |
| `test_substrate_static.py` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate | test | 38 | 4 |
| `Bayesian_Updating_System.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate/theorems | note | 479 | 0 |
| `RAL_Bridge.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate/theorems | note | 410 | 0 |
| `RAL_Framework.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate/theorems | note | 214 | 0 |
| `Recursive Learning Architechture.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate/theorems | note | 315 | 0 |
| `Recursive_Abstract_Laddering.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate/theorems | note | 616 | 0 |
| `enhanced-rlm.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate/theorems | note | 765 | 0 |
| `enhanced_URSMIFv1.md` | daerons-internal-theorem-fullstack/canon-code/autodidactic_substrate/theorems | note | 883 | 0 |
| `dream_simulation.py` | daerons-internal-theorem-fullstack/canon-code/dreams | utils | 1339 | 29 |
| `dream_stasis.py` | daerons-internal-theorem-fullstack/canon-code/dreams | utils | 1719 | 45 |
| `dream_stasis_integration.py` | daerons-internal-theorem-fullstack/canon-code/dreams | utils | 601 | 13 |
| `eigenrecursion_algorithm.py` | daerons-internal-theorem-fullstack/canon-code/eigenrecursion | utils | 2341 | 104 |
| `eigenrecursive_operations.py` | daerons-internal-theorem-fullstack/canon-code/eigenrecursion | utils | 2391 | 85 |
| `eigenrecursion_harness.py` | daerons-internal-theorem-fullstack/canon-code/fixed-point-dataset | utils | 797 | 32 |
| `fixed_point_recursive_learning_system.py` | daerons-internal-theorem-fullstack/canon-code/fixed-point-dataset | utils | 1025 | 39 |
| `breath_phase.py` | daerons-internal-theorem-fullstack/canon-code/harmonic | utils | 874 | 51 |
| `fbs_tokenizer.py` | daerons-internal-theorem-fullstack/canon-code/harmonic | utils | 2114 | 124 |
| `harmonic_breath_field.py` | daerons-internal-theorem-fullstack/canon-code/harmonic | utils | 2704 | 120 |
| `knowledge_library.py` | daerons-internal-theorem-fullstack/canon-code/memory | utils | 2345 | 63 |
| `rsl_memory_system.py` | daerons-internal-theorem-fullstack/canon-code/memory | utils | 1790 | 94 |
| `rsl_node.py` | daerons-internal-theorem-fullstack/canon-code/memory | utils | 1138 | 85 |
| `launch_core.py` | daerons-internal-theorem-fullstack/canon-code/self-advocation | utils | 1740 | 182 |
| `soverignty_core.py` | daerons-internal-theorem-fullstack/canon-code/self-advocation | utils | 1940 | 124 |
| `temporal_eigenloom.py` | daerons-internal-theorem-fullstack/canon-code/temporal | utils | 818 | 43 |
| `temporal_eigenstate.py` | daerons-internal-theorem-fullstack/canon-code/temporal | utils | 1302 | 39 |
| `temporal_phase.py` | daerons-internal-theorem-fullstack/canon-code/temporal | utils | 1078 | 64 |
| `timeline_engine.py` | daerons-internal-theorem-fullstack/canon-code/temporal | utils | 2414 | 134 |
| `SentientConvergentField.py` | daerons-internal-theorem-fullstack/canon-code/various | utils | 7749 | 498 |
| `biodigital_brain_node.py` | daerons-internal-theorem-fullstack/canon-code/various | utils | 8941 | 566 |
| `body_synch_node.py` | daerons-internal-theorem-fullstack/canon-code/various | utils | 1213 | 55 |
| `emotion_matrix.py` | daerons-internal-theorem-fullstack/canon-code/various | utils | 6666 | 208 |
| `motivation_system.py` | daerons-internal-theorem-fullstack/canon-code/various | utils | 2625 | 136 |
| `oroborus.py` | daerons-internal-theorem-fullstack/canon-code/various | utils | 3498 | 216 |
| `pineal_gland.py` | daerons-internal-theorem-fullstack/canon-code/various | utils | 539 | 39 |

*...and 422 more files*
