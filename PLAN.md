# RSNN-3 RCF-to-Sentience Reconciliation Plan

## Mission

Prepare and execute a category-theory-first reconciliation of the Recursive Categorical Framework (RCF) with the working RSNN-3 system. The intended trajectory is AI toward sentience through recursive categorical organization and its ethical, epistemic, metacognitive, and stability realizations. Do not reframe the work around AGI/ASI, collapse consciousness into sentience, or treat LQT as the theory itself.

**License direction: GPL-3.0-only (GPL v3), not a sovereign/SOV license.** Preserve existing license notices and provenance. Before adding or redistributing code, inspect the repository's actual license state and compatibility obligations; do not assert that every inherited artifact is relicensed merely because this plan states the intended license. Any license file/header/metadata update requires explicit scope review and must use GPL-3.0-only wording, not SOV.

This plan authorizes the bounded implementation described below, not unrelated cleanup, broad staging, checkpoint rewriting, or history rewriting. Preserve in-flight operator/Gemini work.

## Authority and conceptual ordering

1. **RCF publication is the conceptual lead.** Read `daerons-internal-theorem-fullstack/published-category-stack/rcf-final/rcf_publish.md`, especially §§1–3 (triaxial recursion, fiber bundle, meta-recursive consciousness), §§6–7 (categorical alignment/runtime integration), and the relevant definitions, equations, propositions, and assumptions. Use its categorical structure as the architecture. Do not silently strengthen a claim beyond its stated assumptions.
2. **Multiple implementation versions are intentional.** Inspect root `rcf_core.py` and other RCF realizations in context. Identify versions, provenance, maturity, and active callers. Do not collapse them into one implementation or overwrite an existing version merely because another exists.
3. **Ethics/stability/RSEI sources inform specific mechanisms.** Read `daerons-internal-theorem-fullstack/ethics&stability/RSEI_INTEGRATION.md`, relevant files in `daerons-internal-theorem-fullstack/ethics&stability/recursive learning/` and `.../governing ethics systems/`, and `inspiration-docs/RSEI_v0.1_0_2970.md`. RSEI runtime capability evidence is distinct from RCF category theory and does not itself prove sentience.
4. **LQT is Liquid Quantized Format.** Read `lqt/AGENTS.md`, `lqt/docs/TRIAXIAL_ARCHITECTURE.md`, relevant C++ under `lqt/` and `lqt/recursive-tensor-cpp/`, `bindings/`, `lqt_py/`, and `cognition/lqt_bridge.py`. LQT stores recursive weights (B, 5D T, Phi/epsilon buckets); recursive tensors/RTA use lattice positions for compute. `T_R`, `T_E`, `T_M` are storage/compute domain axes. Ethical tensor and metacognitive tensor are distinct implementations that also realize aspects of RCF. None are interchangeable labels for RCF semantic axes ERE, RBU, ES. Derive any mapping from source; never infer it from names.
5. **Runtime integration boundary.** Trace `cognition/triaxial_backbone.py` through `cognition/cognitive_engine.py`, `runtime/loop.py`, `runtime/rosemary_full.py`, and unified `model.lqt` persistence. Verify actual imports and calls; report file/symbol evidence.

## Entry state and preservation

- This is the repository's active `PLAN.md` for this bounded reconciliation.
- Observed HEAD at plan creation: `94c2c17`; re-check before implementation.
- Before plan creation the worktree contained untracked operator work: `README.md`, `inspiration-docs/`, `rcf_core.py`, and `wiki/`. These were not created by this plan. Preserve them; do not stage, rewrite, delete, or claim their provenance.
- Messageboard records LFS repair complete (seq 111–112). Historical claims may be stale; re-read board and current claims at execution start. Gemini is coding: coordinate exact file ownership via board before any edits; do not duplicate or overwrite its work.
- Earlier suggested RBU posterior weighting, discrete curvature, and scalar contraction formulas are hypotheses, not approved mathematics. Derive before implementation or leave explicitly unresolved.

## Intended outcome

Integrate categorical RCF relationships with the existing LQT-backed triaxial runtime while preserving the system's authored mechanisms. Do not replace working architecture with a generic abstraction. The implementation should close only verified source-to-runtime seams and:

- make the categorical objects, morphisms, composition, and relevant functors/natural transformations/adjunction explicit where the source and runtime warrant it;
- keep RCF semantic roles distinct from LQT tensor axes and establish only source-grounded mappings;
- connect ethical tensor state, recursive Bayesian state, and metacognitive/eigenrecursive stability through documented RCF relationships;
- distinguish formal claims from discrete runtime approximations and telemetry;
- preserve the unified LQT model's identity, tensor contract, edit-log integrity, reload, and rollback behavior;
- retain RSEI's external-evidence boundary and make no claim that code-level metrics prove phenomenal sentience.

## Execution phases

### Phase 1 — Re-entry and baseline

1. Read repository `AGENTS.md` if present, this plan, relevant subsystem instructions (especially `lqt/AGENTS.md`), and `.agents/skills/messageboard/SKILL.md`. Read the board and active claims immediately before touching files.
2. Inspect status, HEAD, branch/remotes, and relevant history. Protect all modified/untracked state. Never use broad `git add .`.
3. Record source hashes/status and a baseline inventory from an untouched copy of a real unified `model.lqt`: tensor names/shapes, stack identity, edit-log validity, and existing save/reload/rollback evidence. Do not mutate release checkpoints; test on copies and fresh `/tmp` runs.
4. Map source provenance and real execution: RCF publication -> `rcf_core.py` and other versions -> ethical/metacognitive implementations -> triaxial backbone -> cognitive engine -> runtime -> unified LQT -> RSEI evidence. Classify each relevant implementation as active, called, optional, reference, or dormant based on inspection.

### Phase 2 — Category-first reconciliation

1. Build a compact source ledger: categorical objects/states, morphisms, identities/composition, functors/adjunctions/naturality, invariants/metrics, propositions, assumptions, and runtime obligations. Cite section/equation identifiers and read relevant passages in full.
2. Compare that ledger to `rcf_core.py`, ethical/metacognitive tensor originals, `cognition/triaxial_backbone.py`, `cognition/cognitive_engine.py`, and active runtime callers. Mark each as implemented, partial, inconsistent, absent, or formally unresolved; distinguish source fact from inference.
3. Define any typed boundary mapping between `T_R/T_E/T_M` and ERE/RBU/ES only when supported by source and caller semantics. Preserve existing shapes/public interfaces by default; justify any change with complete caller and persistence impact.
4. Specify the smallest categorical bridge needed to close demonstrated seams. Define state/object spaces, morphism signatures, composition/identity, functor action, naturality/adjunction checks, and undefined/error cases. State which laws are executable checks versus mathematical assumptions. Avoid framework code without a real call path.
5. For fiber/bundle/connection mechanisms, define base and fiber, projection, transport, update order, distributions/domains, and measurable invariants before coding. A proxy is named a proxy. Do not identify a matrix-difference/commutator statistic with differential-geometric curvature absent derivation. A damped update alone does not establish a Jacobian spectral-radius bound. Do not claim REP or other theorem guarantees unless assumptions are verified.
6. Trace ethical dialectic/breath modulation, Bayesian belief, metacognitive self-model, and eigenstate/fixed-point behavior to actual files and calls. The systems' implementations can be different realizations of RCF; preserve their distinctions.
7. Before implementation, produce a short design decision table: decision, source evidence, owning file/caller, compatibility impact, falsifiable check. If the source leaves a consequential choice open, record it as unresolved rather than inventing authorial canon.

### Phase 3 — Bounded integration

1. Claim exact files/dirs on messageboard before edits; reread board since last sequence. Coordinate with Gemini; do not take another lane's claimed files.
2. Implement one coherent, source-supported unit at a time. Preserve existing mechanisms and close its caller/state/persistence/output path before moving to the next.
3. Preserve unified model constraints absent explicit migration rationale: `W_R` `(psi_dim,16)`, `W_E` `(psi_dim,5)`, `W_M` `(psi_dim,8)`, `unified_state` partition, stack/model identity, and edit-log semantics. Verify any new numeric state does not silently enter `collect_live_tensors` or alter checkpoint inventory.
4. Keep RSEI outside cognitive forward path unless architecture requires otherwise. Internal reflection, self-description, generated text, and internal scores cannot certify an external competence.
5. Do not fix adjacent discoveries opportunistically. Record them with exact path/symbol/evidence/severity as deferred findings; preserve current live code.
6. GPL direction: inspect existing license files and provenance before changing headers or metadata. Use GPL v3 / GPL-3.0-only, never SOV. Do not make unsupported claims about relicensing third-party or inherited content.

## Verification and acceptance

Record command, exit code, observed values, and failures for each applicable gate. A skipped gate is not passed.

1. **Source/call-path:** show each changed operation is actually reached through intended runtime; identify shadowed or optional versions.
2. **Categorical behavior:** exercise real implemented maps on real fixture states; verify only claimed identity/composition/naturality/adjunction laws with explicit tolerances and counterexamples. No mocks/stubs.
3. **Semantic behavior:** confirm source-grounded axis meaning, finite outputs, and update ordering; vary ethical and epistemic evidence independently and together, observing only justified effects.
4. **LQT preservation:** on a copy of a real model, compare complete tensor inventory/shapes, identity, valid edit log, save/reload, and rollback against baseline. Explain any intended delta and migration.
5. **Runtime:** run actual backbone/engine/runtime paths using fresh `/tmp` output. Do not overwrite release model/runs. Verify telemetry against persisted state and preserve RSEI external verification.
6. **Regression:** run existing relevant checks and short runtime paths supported by current source/board. Confirm an entrypoint exists before invoking it. Separate pre-existing failures from regressions.
7. **Workspace/coordination:** inspect final diff/status; ensure unrelated files remain untouched/unstaged and checkpoints unchanged. Re-read board, post exact done evidence, release claims.
8. **License:** report inspected license state and exact scope of any GPL-3.0-only change; no SOV licensing language introduced.

Acceptance is all applicable gates passing, or an exact blocker identifying unresolved source authority/assumptions and leaving the repository safe. Parsing, compilation, or a scalar smoke test is not mathematical reconciliation.

## Required handoff report

- Source ledger and authority boundaries (RCF, multiple implementations, LQT, RSEI, license).
- Before/after execution graph and changed files with ownership rationale.
- Categorical structure implemented, laws actually tested, and approximations/unresolved mathematics explicitly named.
- LQT inventory, identity, edit-log, save/reload/rollback evidence.
- Runtime commands/results; failures, skipped gates, and proof debt.
- Deferred discoveries with path/symbol/evidence/severity and no speculative rewrites.
- Messageboard claim/done/release sequence, final Git diff/status, and GPL-3.0-only scope. Do not claim these engineering tests prove sentience.
