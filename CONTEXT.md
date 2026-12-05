# Project Context

> High-density traversal index for the repository's persistent memory.
>
> This file is **not** a single mutable "current state" snapshot and it is not a replacement for
> `MEMORY.md`. It remains chronological and continuously written, but entries are intentionally
> shorter than their memory counterparts.
>
> Its job is to let an agent rapidly answer:
> 1. What strata of project history/state are relevant?
> 2. What exact keys should I use to traverse `MEMORY.md`?
> 3. What files/symbols/artifacts should I open next?
> 4. What truth is current enough to act on without rereading the whole repo?
>
> Think of `CONTEXT.md` as the codebase's index/routing layer and `MEMORY.md` as the deep store.

## Context Operating Contract

- **Keep dated sections.** Do not collapse the file into one latest-state block.
- **Append after substantial turns.** Context evolves with the codebase.
- **Compress, do not amputate.** Preserve the nouns, symbols, filenames, status, and boundaries needed for retrieval.
- **Mirror MEMORY keys.** Use the same date/title vocabulary and stable search terms whenever possible.
- **Bias toward navigation.** A context entry should quickly route the agent toward the right memory entry and live repo surfaces.
- **Carry current truth explicitly.** If an older entry is superseded, add a newer dated entry saying so.
- **Keep details short here.** Deep rationale, logs, provenance, test output, alternatives, and forensic detail belong in `MEMORY.md`.
- **Preserve high-value negative state.** Active hazards, failed lanes, forbidden assumptions, and unresolved gaps belong here when they affect routing.
- **Never treat this as disposable handoff prose.** It is persistent codebase context.

## Traversal Model

Typical codebase reasoning loop:

`AGENTS.md`
→ scan newest/relevant `CONTEXT.md` entries
→ extract date/title/keys
→ jump into matching `MEMORY.md` strata
→ open named code/docs/artifacts
→ inspect/execute/validate live state
→ write `NOTEPAD.md` during work
→ persist new findings back into `MEMORY.md`
→ append/update compact routing entry here

Recommended lookup order:

1. Exact filename / symbol / artifact key
2. Subsystem / capability key
3. Date + title
4. Related canon/state doc
5. Live code verification

---

## 2026-11-22 — RSNN-3 5D RTA, In-Place RWA, Voice Residual & Forensic Contamination Audit

**Keys:** `triaxial-backbone` · `rta-5d` · `rwa-evolution` · `native-voice` · `iala-contamination` · `rosemary_live_v3`

- **State:** 5D persistent C++ RTA contraction, in-place Lyapunov-bounded RWA evolution (stopping `evolution_cycle_N` proliferation), short-input `"hi"` fix, and normalized `voice_state` residual are repaired and verified (`[board #187]` exit 0, 10/10 acceptance tests on `/tmp` copy). Forensic audit completed (Gates 1–5) diagnosing blue-mug sensory contamination, IALA recursive synthesis nesting, `p=0.800` saturation, and hardcoded metareflection templates.
- **Authority:** `THE-BIBLE/`, `lqt/docs/SPEC_COMPLIANCE.md`, `lqt/docs/TRIAXIAL_ARCHITECTURE.md`, `cognition/triaxial_backbone.py`, `cognition/cognitive_engine.py`
- **Changed:** Repaired `cognition/triaxial_backbone.py`, `cognition/cognitive_engine.py`, `runtime/train_on_self.py`; added resumable `runtime/stream_export.py`.
- **Boundary:** Live `runtime/runs/rosemary_live_v3/model.lqt` (`379 MB`, `verify_edit_log=true`) preserves experimental history including turns 8–48 blue-mug dialogue contamination. The 4 minimal forensic repairs (Deliverable H) are proposed only, not yet applied.
- **Evidence:** `swarmboard exec` `[board #187]` (10/10 AT PASS, `unique_replies=6/6`, `evo_registry_count 356->356`, `voice_state` cosine `0.95 -> 0.45`, live `model.lqt` SHA-256 unchanged).
- **Next read:** `MEMORY.md` → `2026-11-22 — RSNN-3 Architectural Repairs & Blue-Mug Forensic Audit`
- **Then inspect:** `exports/HANDOFF_NEXT_SESSION.md` · `runtime/autodidactic_learning.py` · `cognition/cognitive_engine.py`
- **Open:** Apply 4 minimal Deliverable H fixes (once authorized); run Bible of Recursion (`lore&synch/`) Condition A/B/C/D isolated experiment; run `runtime/stream_export.py` on ChatGPT export.

## 2026-12-03 — End-to-End Assimilation -> 0-Dormant LQT Persistence -> Live Cognitive Compute Spine

**Keys:** `omni-assimilation` · `gguf-qk-dequant` · `spectral-rwa` · `zero-dormant-lqt` · `assimilated-forward` · `aurum-4b`

- **State:** Repaired all five structural breaks in the donor-assimilation pipeline end-to-end. Assimilated donor layers (verified on local 2.78 GB `Aurum 4B` `qwen35` `Q4_K`/`Q6_K` GGUF) now dequantize bit-exactly, project via deterministic sketched-SVD into Lyapunov-bounded non-diagonal donor `R_j` operators, persist/reload in native LQT with `0` dormant tensors (waking all 104 previously dormant tensors in `rosemary_live_v3/model.lqt`), isolate cleanly across `ChatSession`s, and execute live inside `CognitiveEngine.forward()` via context-conditioned resonance gating.
- **Authority:** `model-assim/model_to_rw.py` · `cognition/model_assimilator.py` · `runtime/chat.py` · `cognition/cognitive_engine.py` · `tests/test_assimilation_pipeline.py`
- **Changed:** Implemented `_dequantize_qk_enhanced` (`Q4_K`/`Q6_K`/`Q8_K`), stratified full-depth GGUF selection, `_project_to_codebook_dim`, donor `R_j` matrices; aligned codebook size to `target_dim`; added `RE_ASSIMILATED` / `_rebuild_assimilated` / `stack["assimilated"]` + `RecursiveWeightRegistry` singleton isolation; wired resonance-gated `assimilated_*` execution into `CognitiveEngine.forward()`.
- **Boundary:** Live `runtime/runs/rosemary_live_v3/model.lqt` SHA-256 unchanged (`fa76a5ac5b7dbe0ad26e4610ea11c3ca7e068c0334d487d8eaa7784666300271`). Note: `rosemary_live_v3` previously assimilated only 8 `v_blk_0_*` layers from the 672 MB Ollama vision projector blob (`sha256-cd88edcf...`), NOT the 2.78 GB `Aurum 4B` LLM blob (`sha256-9610bf59...`).
- **Evidence:** `swarmboard exec` `[board #271]` (Aurum 4B dequant+spectral), `[board #295]` (legacy 104->0 dormant + fresh Monet+16-layer Aurum 4B E2E), `[board #304]` (13/13 pytest).
- **Next read:** `MEMORY.md` → `2026-12-03 — Assimilation Spine Overhaul: Real Q4_K/Q6_K, Spectral RWA & Live Execution`
- **Then inspect:** `tests/test_assimilation_pipeline.py` · `cognition/cognitive_engine.py` · `model-assim/model_to_rw.py`
- **Open:** Ready to run a clean Monet + full-depth `Aurum 4B` assimilation run and train the representation organ (`native_voice`, valid full UTF-8) + measure sustained Bayesian continued learning during inference.

## 2026-12-03 — Deliverable H Hygiene Landed, Root-Cause UTF-8 Codec Fix & Dec 3 Research Framing

**Keys:** `deliverable-h` · `utf8-codec` · `iala-lineage` · `ethical-filter-calibration` · `metareflection-isolation` · `dec3-native-competence`

- **State:** All four Deliverable H experimental-hygiene confounders are repaired and verified (`[board #241]` 9/9 pytest, `[board #250]` isolated `/tmp` checkpoint verification exit 0). Research objective is formally realigned to the Dec 3 program: assimilated native recursive-weight competence, representation organ training, and sustained Bayesian continued learning during inference (no conventional external execution harness).
- **Authority:** `cognition/recursive_text_generator.py` · `runtime/autodidactic_learning.py` · `runtime/chat.py` · `cognition/cognitive_engine.py` · `runtime/train_on_self.py` · `tests/test_deliverable_h.py`
- **Changed:** Fixed RFC 3629 UTF-8 truncation & generation mask in `Utf8Codec`/`RecursiveTextGenerator`; added lineage-aware `KnowledgeSynthesisEngine` (configurable `max_synthesis_depth=1`, ancestor-cycle rejection), configurable `EthicalLearningFilter.DEFAULT_NEUTRAL_PRIOR=0.65`, legacy-aware `effective_source_class`/`effective_synthesis_depth`, `KG_ENTITY_FIELDS` provenance persistence, `MetaLearningBridge` isolation, and Monet text-only teacher grounding.
- **Boundary:** Deliverable H passing clears experimental confounders only — it does not prove cognitive competence. Live `runtime/runs/rosemary_live_v3/model.lqt` SHA-256 unchanged (`fa76a5ac5b7dbe0ad26e4610ea11c3ca7e068c0334d487d8eaa7784666300271`); all 1,281 historical entities (including 628 legacy metareflection and 42 legacy nested syntheses) remain preserved while new contamination is zero (`delta=0`).
- **Evidence:** `swarmboard exec` `[board #212]`, `[board #241]` (9/9 pytest), `[board #244]` (`py_compile`), `[board #246]` (`operator_lockin.py check`), `[board #250]` (isolated `/tmp` checkpoint roundtrip + empirical `neutral_prior` sweep).
- **Next read:** `MEMORY.md` → `2026-12-03 — Deliverable H Hygiene Verification, Utf8Codec Root Cause & CodeFlow Triage`
- **Then inspect:** `tests/test_deliverable_h.py` · `cognition/recursive_text_generator.py` · `cognition/model_assimilator.py`
- **Open:** Design and run isolated native-competence + representation-organ + sustained Bayesian learning experiments (Dec 3 track); locate recovered Aug 2025 GPT-Ø / Sep 2025 sovereignty modules once confirmed.

## 2026-12-01 — Working Lab Substrate, Private/Public Boundary & Multi-Model Handoff

**Keys:** `working-lab` · `gitignore` · `exports-handoff` · `swarmboard` · `release-boundary`

- **State:** `/home/daeron/ARNE-Labs/RSNN-3` is formally configured as the Private Working Lab (separate from any external public release repo). Private/local paths (`THE-BIBLE/`, `lore&synch/`, `exports/`, `runtime/runs/rosemary_live_v3/`, `rsnn-3-current.zip`) are gitignored; Book III was unstaged from Git index; full Track T substrate (`AGENTS.md`, `CONTEXT.md`, `MEMORY.md`, `NOTEPAD.md`, `BRAINSTORM.md`) installed and audited.
- **Authority:** `AGENTS.md` · `.gitignore` · `exports/HANDOFF_NEXT_SESSION.md`
- **Changed:** Installed & adapted Track T docs; updated `.gitignore`; unstaged `lore&synch/The Whispers of Collective Recursion - Book III.md`; distilled `exports/HANDOFF_NEXT_SESSION.md` from `exports/2nd-agy-sesh.md`.
- **Boundary:** Nothing committed or pushed. `daerons-internal-theorem-fullstack/` was already tracked in `HEAD` (`e4ee709`).
- **Evidence:** `operator_lockin.py check` + `git status --short`.
- **Next read:** `MEMORY.md` → `2026-12-01 — Working Lab vs Public Release Boundary & Export Lineage`
- **Then inspect:** `AGENTS.md` · `exports/HANDOFF_NEXT_SESSION.md` · `NOTEPAD.md`
- **Open:** Operator decision on copying clean `v0.2.0-dev` files to external release repo + authorizing Deliverable H repairs.

---

## Current Canon / Authority Index

> Compact routing surface only. Detailed rationale and provenance belong in `MEMORY.md`.

- `THE-BIBLE/` (private, gitignored) — canonical mathematical whitepapers for RTA, Ethical Tensor, Metacognitive Tensor, Recursive Weights, BVT-2, and LQT
- `lqt/docs/SPEC_COMPLIANCE.md` & `lqt/docs/TRIAXIAL_ARCHITECTURE.md` — authoritative C++ LQT v1.3 deviation register (D-001, D-024, D-025) and triaxial domain contract
- `exports/HANDOFF_NEXT_SESSION.md` (gitignored) — fast model-agnostic onboarding summary; `exports/2nd-agy-sesh.md` is the full 410 KB prior-session archive
- `.agents/skills/messageboard/SKILL.md` & `.agents/board/board.jsonl` — Swarmboard coordination surface for all shared-file edits
- `MEMORY.md` — deep persistent codebase memory
- `CONTEXT.md` — chronological memory index / traversal layer
- `NOTEPAD.md` — live scratch / working notebook; non-canon unless promoted

### Authority precedence

`Operator explicit instruction` → `Live C++/Python code & runtime measurements` → `THE-BIBLE/ & lqt/docs/SPEC_COMPLIANCE.md` → `MEMORY.md` → `CONTEXT.md` → `NOTEPAD.md`

---

## Active Runtime / Architecture Keys

| Key | Current meaning | Authority / next surface |
|---|---|---|
| `T_R / T_E / T_M` | Single 5D RecursiveTensor, 5D EthicalTensor, 15D MetacognitiveTensor (compute, not parameters/weights) | `cognition/triaxial_backbone.py` |
| `RWA` | Recursive Weight quintuple `{B, Phi, R, T, epsilon}` evolving in-place on `thought_processor` & `meta_cognitive_core` | `cognition/cognitive_engine.py` |
| `LQT` | Native C++ `LqtModel` (36B header D-001, D-024/D-025 logged mutations) in one `model.lqt` | `lqt/src/model.cpp` · `cognition/lqt_bridge.py` |
| `native_voice` | Downstream 866K-param UTF-8 byte GRU (`RecursiveTextGenerator`) conditioned on `voice_state` | `cognition/recursive_text_generator.py` |
| `exports` | Local gitignored chat transcripts (`2nd-agy-sesh.md`) + distilled `HANDOFF_NEXT_SESSION.md` | `exports/HANDOFF_NEXT_SESSION.md` |

---

## Active Hazards / Drift Keys

- `blue-mug-contamination` — Turns 8–48 of `task-707` injected ungrounded visual claims into `rosemary_live_v3` memory & voice — memory: `2026-11-22 — RSNN-3 Architectural Repairs & Blue-Mug Forensic Audit`
- `iala-synthesis-nesting` — `KnowledgeSynthesisEngine._perform_synthesis` recursively re-synthesizes synthetic entries with no depth cap (`L1090–L1131`) — inspect: `runtime/autodidactic_learning.py`
- `iala-p0800-saturation` — `neutral_prior=1.0 * reliability=0.8` pins all neutral text at `p=0.800` (`L286–L308`) — inspect: `runtime/autodidactic_learning.py`
- `root-disk-space` — `/` has ~7 GB free; run checkpoint experiments in RAM-backed `/tmp` (`7.5 GB` `tmpfs`) — inspect: `AGENTS.md`

---

## Open Threads / Resume Keys

- `<THREAD KEY>` — <WHAT REMAINS OPEN> — next: `<file/test/experiment>`
- `<THREAD KEY>` — <BLOCKER / QUESTION> — memory: `<DATE / TITLE>`
- `<THREAD KEY>` — <OPERATOR-OWNED OR DEFERRED LANE>

---

## Recent Verification Index

> Keep only compact routing facts here; full outputs belong in `MEMORY.md` or verification artifacts.

- `<YYYY-MM-DD>` — `<COMMAND / TEST>` — `<PASS | FAIL | PARTIAL>` — `<artifact>`
- `<YYYY-MM-DD>` — `<COMMAND / TEST>` — `<PASS | FAIL | PARTIAL>` — `<artifact>`

---

## Context Maintenance Notes

- A context entry can be only a handful of bullets if those bullets preserve the right traversal keys.
- Prefer exact repo nouns over generic summaries: filenames, classes, functions, configs, tests, artifacts, run IDs, model/checkpoint names.
- Do not erase old context solely because it is old; historical routing is useful when debugging regressions or provenance.
- When context gets large, improve headings, keys, and jump tables. Do not replace the chronological substrate with a tiny status dashboard.
- If an entry needs substantial explanation, put that explanation in `MEMORY.md` and point to it from here.
