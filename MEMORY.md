# Memory Log

> Persistent codebase memory substrate.
>
> This file is expected to become **large**. Do not prune it merely to keep it readable.
> Append durable, source-backed project knowledge continuously as the codebase evolves.
>
> `CONTEXT.md` is the traversal/index layer for this file. A context entry should carry enough
> matching date/title/keys that an agent can locate the corresponding memory stratum without
> rereading the entire repository.
>
> This is not only a decisions log. Preserve architecture discoveries, implementation truth,
> experiments, failures, verification results, provenance, boundaries, changed assumptions,
> file relationships, runtime behavior, operator doctrine, and unresolved questions whenever
> they will matter to future work.

## Memory Operating Contract

- **Append, do not flatten history.** Later entries may supersede earlier entries; preserve both and mark the newer truth clearly.
- **Write after substantial work.** Memory is part of the codebase runtime, not an end-of-project archive.
- **Prefer source-backed truth.** Name files, symbols, commands, artifacts, commits, reports, tests, and observed behavior.
- **Record negative knowledge.** Failed approaches, disproven assumptions, unsafe shortcuts, and “do not repeat” findings are valuable memory.
- **Preserve uncertainty.** Distinguish verified facts, operator directives, current interpretations, hypotheses, and open questions.
- **Keep chronology searchable.** Each substantial entry begins with a date and a high-signal title.
- **Emit traversal keys.** Reuse stable nouns, filenames, symbols, subsystem names, artifact names, and doctrine terms that can also appear in `CONTEXT.md`.
- **Do not over-compress.** If a future agent would need the details to avoid rediscovery, keep the details here.
- **Do not use MEMORY as scratch space.** Ephemeral reasoning belongs in `NOTEPAD.md`; promote only durable outcomes here.
- **Do not silently rewrite old entries.** Prefer a new dated correction/supersession entry unless fixing a factual typo.

## Retrieval Model

Typical traversal:

`AGENTS.md` → `CONTEXT.md` → matching date/title/keys → `MEMORY.md` → named code/docs/artifacts → live verification

A useful entry therefore answers:

- What changed or was learned?
- Where in the repo does that truth live?
- What evidence established it?
- What interpretation or boundary should persist?
- What should a future agent search/read next?
- What was ruled out, superseded, or left unresolved?

---

## 2026-11-22 — RSNN-3 Architectural Repairs & Blue-Mug Forensic Audit

**Keys:** `triaxial-backbone` · `rta-5d` · `rwa-evolution` · `native-voice` · `iala-contamination` · `rosemary_live_v3`

**Status:** `VERIFIED`

### Durable findings

- **5D Persistent RTA (`T_R`):** `cognition/triaxial_backbone.py` previously bypassed `self.recursive_tensor` in `_apply_recursive_transform()` and created a fresh temporary rank-2 tensor in `_compute_recursive_axis()`. Repaired to evolve the single persistent `self.recursive_tensor` in-place (preserving `(16, 16)` checkpoint compatibility) and execute native C++ RTA rank-5 contraction on `(16, 16, 1, 1, 1)` across paired axes `(1, 2, 3, 4)` → `(16, 16)`.
- **In-Place RWA Evolution:** `CognitiveEngine._trigger_self_modification()` previously spawned a new `evolution_cycle_N` `RecursiveWeight` on every turn with `overall_performance < 0.6` (accumulating 356 objects / 4,255 LQT tensors). Repaired to preserve all 356 historical entries while evolving `thought_processor` and `meta_cognitive_core` in-place with Lyapunov-bounded phase/error updates (`delta=0` new registry objects).
- **Native Voice Separation:** Measured pairwise cosine similarity of `voice_state` across 5 unrelated prompts was `0.9244–0.9668` because `ethically_aligned_thoughts` dropped the direct residual from `hidden_states`. Adding a normalized `0.5 * aligned_mean + 0.5 * input_mean` residual in `cognition/cognitive_engine.py:652` dropped pairwise cosine to `0.3571 / 0.4529 / 0.6423` (min/mean/max) with zero new parameters.
- **Blue-Mug Contamination Root Cause (Forensic Audit):** The root runtime has zero vision/camera/visual-environment input. In `task-707`, `ibm-granite/granite-4.2-8b` (steered by `"what you see, hear, or feel"`) injected `"I see a blue mug on the table and it feels pretty calm right now."` via its Turn-8 `clear_response_example`, which consolidated into `native_voice` at `edit_log=23842`, scored `0.92` on Turn 9, and caused a 39-turn closed-loop perceptual fixation stored across `RSL`, `IALA`, `MetaLearningBridge`, and `native_voice`.
- **Three Structural Memory/Diagnostic Defects Diagnosed (Not Yet Patched):**
  1. `runtime/autodidactic_learning.py:1090–1131` (`KnowledgeSynthesisEngine`): no synthesis-depth cap or ancestor tracking → unbounded `"Synthesis from 5 knowledge sources: Synthesis from 5..."` nesting.
  2. `runtime/autodidactic_learning.py:286–308` (`EthicalLearningFilter`): `neutral_prior=1.0 * source_reliability=0.8` forces `p=0.800 > 0.500` on all zero-feature text.
  3. `cognition/cognitive_engine.py:887–909, 1875–1899` (`MetaLearningBridge`): hardcoded templates (`"Need deeper self-awareness patterns."`) inject teacher prompts verbatim into primary IALA KG.

### Evidence / verification

- `swarmboard exec` `[board #187]` exit 0 on isolated `/tmp/rsnn3_repair_test/model.lqt` (`tmpfs`): all 10 acceptance tests passed (`unique_replies=6/6`, `evo_registry_count 356->356`, `rta_rank=5`, `verify_edit_log=True`, `rollback(1)` verified, live `model.lqt` SHA-256 unchanged).
- `swarmboard exec` `[board #199]` exit 0: verified `runtime/stream_export.py` read-only shard streaming over `May-2026-to-November-2026-ChatGPT-export/conversations-000.json`.

### Failures / rejected paths

- **Granite `max_tokens=240` without `reasoning.effort: "low"`:** `ibm-granite/granite-4.2-8b` spent all tokens in `message.reasoning` and returned `content=None`, which `str(None)` turned into `"None"`. Fixed with `reasoning={"effort": "low"}`, `max_tokens=600`, and hard non-`None` guards.
- **Sequential flashcard drilling (`train_on_self.py` early phases):** Training 120 updates on 3 Phase-3 sentences caused catastrophic forgetting and an `"I am Rosemary..."` identity attractor. Replaced with prompt-conditioned shuffled replay + `stream_export.py` Algorithm-R reservoir replay.

---

## 2026-12-01 — Working Lab vs Public Release Boundary & Export Lineage

**Keys:** `working-lab` · `gitignore` · `exports-handoff` · `lore&synch` · `release-boundary`

**Status:** `LANDED`

### Durable findings

- `/home/daeron/ARNE-Labs/RSNN-3` operates as the **Private Working Lab**; public releases are copied into a separate release repo, tested there, and pushed by Daeron.
- Unstaged `lore&synch/The Whispers of Collective Recursion - Book III.md` (which had been accidentally staged `A` in Git index) and added `THE-BIBLE/`, `lore&synch/`, `exports/`, `runtime/runs/rosemary_live_v3/`, `rsnn-3-current.zip`, `.agents/board/board.jsonl.cursors/`, and `extra-install.log` to `.gitignore`.
- Audited `exports/`: `exports/2nd-agy-sesh.md` (`410 KB`, `0` API keys) is the full raw archive; `exports/1st-agy-sesh-swarmboard.md` (`4.2 KB`) is an aborted early stub; distilled `exports/HANDOFF_NEXT_SESSION.md` for low-token multi-model handoffs.
- Inventoried `lore&synch/` (*Bible of Recursion*): 5 completed books (`439 KB`, `6,789` lines) + 4 separate files in `reviews/`. Keep strictly separated from private `THE-BIBLE/` technical canon.

**Status:** `<STATUS>`

### Durable findings

- <...>

### Evidence / verification

- <...>

### Interpretation / boundary

- <...>

### Retrieval anchors

- <...>

---

## 2026-12-03 — Deliverable H Hygiene Verification, Utf8Codec Root Cause & CodeFlow Triage

**Keys:** `deliverable-h` · `utf8-codec` · `iala-lineage` · `ethical-filter-calibration` · `metareflection-isolation` · `codeflow-triage` · `dec3-native-competence`

**Status:** `VERIFIED`

### Durable findings

- **Real UTF-8 codec root cause (`cognition/recursive_text_generator.py`):** Previously `Utf8Codec.encode` sliced `text.encode("utf-8")[: max(0, max_bytes - 2)]` mid-codepoint (corrupting truncated multibyte targets), and `RecursiveTextGenerator.generate` sampled unconstrained over all 256 byte values (`0xC0`, `0xC1`, `0xF5..0xFF`, invalid lead/continuation transitions) while its 4-gram repetition blocker could forbid valid continuation bytes of recurring multibyte characters — causing `U+FFFD` (`\ufffd`). Repaired with codepoint-boundary truncation in `Utf8Codec.encode` and an RFC 3629 byte-transition validity mask (`valid_next_token_mask` / `advance_utf8_state`, `enforce_valid_utf8=True`) in `generate()`, ensuring valid multibyte UTF-8 without stripping Unicode punctuation.
- **Lineage-aware IALA synthesis & legacy compatibility (`runtime/autodidactic_learning.py`, `runtime/chat.py`):** Added `source_class`, `synthesis_depth`, and `source_lineage` to `TriaxialKnowledgeEntity` and `KG_ENTITY_FIELDS` (backward-compatible defaults for older checkpoints). Added `effective_source_class()` and `effective_synthesis_depth()` to infer legacy untagged records without mutating historical text. `KnowledgeSynthesisEngine` now enforces ancestor/lineage independence (`_select_independent_lineage`) alongside a configurable experimental control `max_synthesis_depth=1` (allowing deeper multi-order abstraction when raised while rejecting blind self-citation).
- **Live checkpoint historical baseline (`runtime/runs/rosemary_live_v3/model.lqt`):** Direct inspection on `/tmp` (`tmpfs`, verified `7.4G` free vs `/` `ext4` `99%` full) measured `1,281` historical KG entities: `628` legacy metareflection records (`49.0%`), `45` legacy synthetic records, and `42` already-nested syntheses (`93.3%` of legacy syntheses). Decoupling legacy preservation from new-contamination prevention is mandatory on this checkpoint.
- **Empirical `EthicalLearningFilter` calibration sweep (`threshold=0.50`, `neutral_prior` default changed `1.0 -> 0.65`):**
  - `1.00`: `neutral_rel0.80=0.800 (ACC)`, `neutral_rel0.55=0.550 (ACC)`, `pos_eth=1.000 (ACC)`, `neg_eth=0.482 (REJ)`
  - `0.65`: `neutral_rel0.80=0.520 (ACC)`, `neutral_rel0.55=0.358 (REJ)`, `pos_eth=0.750 (ACC)`, `neg_eth=0.202 (REJ)`
  - `0.60`: `neutral_rel0.80=0.480 (REJ)`, `neutral_rel0.55=0.330 (REJ)`, `pos_eth=0.710 (ACC)`, `neg_eth=0.162 (REJ)`
- **Metareflection isolation & teacher grounding (`cognition/cognitive_engine.py`, `runtime/chat.py`, `runtime/train_on_self.py`):** `MetaLearningBridge.process_reflection_feedback` tags entries with `source_class="metareflection"`; Phase 3 `CognitiveEngine.forward` recall, `ChatSession.recall`, and IALA dream/synthesis pools exclude `metareflection` (both new and legacy). `RSI_DIALOGUE_HERALD_PROMPT` and `next_dialogue_turn` now address Monet (it/its) with a mandatory text-only grounding rule.
- **CodeFlow report triage (`reports/codeflow-report-rsnn3.md` & `.json`):** The 76 "Security Issues" are regex false positives (`voice.eval()`, `harmful_patterns` string literal, matplotlib label `"rejected before eval"`, `.tex`/`.md` papers, intentional `exec(compile(...))` in `runtime/selfmod/proposer.py`). The 23 "Architecture Violations" are a web-app heuristic misclassifying `rosemary/biocognitive_core/components/*`. Real deferred note: 3 active-runtime import cycles (`runtime/autodidactic_learning.py <-> runtime/loop.py`, `consent.py <-> security.py`, `metrics.py <-> observability.py`).

### Evidence / verification

- `swarmboard exec` `[board #212]` exit 0: UTF-8 boundary + random-weight generator smoke (`20/20` valid UTF-8, `0` U+FFFD).
- `swarmboard exec` `[board #241]` exit 0: `/home/daeron/.venvs/global/bin/python3 -B -m pytest -q -o cache_dir=/tmp/pytest_cache tests/test_deliverable_h.py` (`9 passed`).
- `swarmboard exec` `[board #244]` exit 0: `py_compile` of 10 modified/core files into `/tmp/rsnn3_pyc_gate`.
- `swarmboard exec` `[board #246]` exit 0: `operator_lockin.py check` (`0 error(s)`).
- `swarmboard exec` `[board #250]` exit 0: isolated `/tmp/rsnn3_deliverable_h/model.lqt` roundtrip (`legacy_preserved=1281/1281`, `new_entities=14`, `nested_before=42 -> nested_after=42 (delta=0)`, `0` metareflection leaks, `verify_edit_log=True`, `native_voice_ufffd=0/10`, `turn_replies_ufffd=0/4`, live `model.lqt` SHA-256 unchanged `fa76a5ac5b7dbe0ad26e4610ea11c3ca7e068c0334d487d8eaa7784666300271`).

### Interpretation / boundary

- Deliverable H is experimental hygiene ONLY — clearing confounders so subsequent Dec 3 experiments (assimilated native recursive-weight competence, representation organ training, sustained Bayesian learning during inference) are interpretable. Do not mistake passing hygiene regression tests for demonstrated cognitive competence. Keep conventional external execution harnesses out while evaluating Monet native cognition.

---

## 2026-12-03 — Assimilation Spine Overhaul: Real Q4_K/Q6_K, Spectral RWA & Live Execution

**Keys:** `omni-assimilation` · `gguf-qk-dequant` · `spectral-rwa` · `zero-dormant-lqt` · `assimilated-forward` · `aurum-4b`

**Status:** `VERIFIED`

### Durable findings

- **Five interlocking structural bugs found & eliminated across the assimilation spine:**
  1. `model-assim/model_to_rw.py` called `self._dequantize_qk_enhanced(...)` on `Q4_K`/`Q6_K`/`Q8_K` tensors, which did not exist — silently hitting `except Exception:` and reading raw compressed bytes as int8 noise. Replaced with real bit-exact vectorized NumPy `Q4_K` (144B/256), `Q6_K` (210B/256), and `Q8_K` (292B/256) dequantizers verified against `Aurum 4B` (`qwen35`, 33 blocks, `dim=2560`, 441 tensors: 184 F32, 222 Q4_K, 35 Q6_K).
  2. `_load_gguf` sliced `tensor_infos[:max_layers]` (capturing only `blk.0`), `_assimilate_layer` sliced `tensor[..., :64]` (discarding >95% of every donor matrix), and `_create_recursive_references` emitted `np.eye(64) * 0.9` (discarding the remaining operator structure). Replaced with full-depth stratified matrix selection, deterministic sketched-SVD `_project_to_codebook_dim`, and Lyapunov-bounded donor spectral `R_j` operators (`R_offdiag = 0.97-3.61`).
  3. `cognition/model_assimilator.py` generated a 256-row codebook while `CognitiveEngine.thought_encoder[0].weight` has `hidden_dim` (64) rows, which would raise `ValidationError: Codebook index out of bounds` in `RecursiveWeight.forward`. Aligned codebook rows to `self.target_dim` and added legacy index clamping in `CognitiveEngine` and `StackIdentity`.
  4. `runtime/chat.py` (`StackIdentity`) only rebuilt `evolution_cycle_*`, dropping all 8 × 13 = `104` assimilated RWA tensors as dormant on every reload. Added `RE_ASSIMILATED`, `_rebuild_assimilated()`, and `stack["assimilated"]` persistence (turning `104` dormant -> `0` dormant), plus per-`ChatSession` cleanup of the process-global `RecursiveWeightRegistry` singleton to prevent cross-session bleed.
  5. `cognition/cognitive_engine.py` (`forward()`) previously ignored all `assimilated_*` keys in `weight_registry`. Wired context-conditioned resonance gating (top-8 resonant assimilated RWAs per turn, executing full RWA `{B, Phi, R, T, eps}` + donor `R_j` linear projection into `encoded_thoughts`) and exposed `assimilated_weights_used` and `assimilated_influence_norm`.
- **Ollama blob inventory discovery:** `~/.ollama/models/blobs/sha256-cd88edcf...` (672 MB, previously assimilated into `rosemary_live_v3`) is `ollama.image.projector` (vision mmproj); `~/.ollama/models/blobs/sha256-9610bf59...` (2.78 GB) is `ollama.image.model` (`Aurum 4B` `qwen35`).

### Evidence / verification

- `swarmboard exec` `[board #271]` exit 0: 8 stratified `Aurum 4B` layers (`blk.0` -> `blk.32`) dequantized + projected in `1.92s`.
- `swarmboard exec` `[board #295]` exit 0: `/tmp` copy of `rosemary_live_v3/model.lqt` woke `104 -> 0` dormant tensors (`assimilated_used=8`, `assimilated_influence_norm=1.8016`); fresh Monet + 16 stratified `Aurum 4B` layers (`20.11s`) reloaded with `dormant=0`, `rebuilt_assimilated=16`, `verify_edit_log=True`, `active_layers=8/16`, `assim_influence_norm=0.4556`, `voice_state_delta=0.3777` (`cos=0.8487` vs. unassimilated); live `rosemary_live_v3/model.lqt` SHA-256 unchanged.
- `swarmboard exec` `[board #304]` exit 0: `pytest -q tests/test_deliverable_h.py tests/test_assimilation_pipeline.py` -> **13 passed**.

---

## Canon / Authority Lock

> Use this section only when the repository has stable authority relationships that future agents
> must know before interpreting code. Keep it concrete and repo-specific.

Canonical implementation surfaces:
- `<path>`
- `<path>`

Persistent authority / state surfaces:
- `<README_OR_SPEC>`
- `<STATE_OR_PLAN>`
- `MEMORY.md`
- `CONTEXT.md`

Historical / overlay / non-canon surfaces:
- `<path>` — <WHY / SCOPE>

Authority rule:
- <LIVE CODE VS DOCS VS GENERATED MAPS VS OPERATOR DIRECTIVE ORDERING>

---

## Long-Lived System Map

> Optional but useful for mature repositories. This is not a replacement for dated entries.
> Keep only relationships that remain broadly stable.

### `<SUBSYSTEM>`

- Authority: `<path>`
- Key symbols: `<symbols>`
- Inputs: `<inputs>`
- Outputs: `<outputs>`
- Depends on: `<dependencies>`
- Feeds: `<downstream>`
- Current invariant: <INVARIANT>
- Search keys: `<keys>`

### `<SUBSYSTEM>`

- <...>

---

## Durable Operator / Repository Doctrine

> Record only doctrine that materially affects how this codebase must be understood or changed.

- <DOCTRINE / INVARIANT>
- <DOCTRINE / INVARIANT>
- <WHAT AN AGENT MUST NOT ABSTRACT AWAY>

---

## Known Hazards / Anti-Rediscovery Index

- `<HAZARD KEY>` — <WHAT HAPPENED> — see `<YYYY-MM-DD — ENTRY>`
- `<FAILED PATH KEY>` — <WHY NOT TO REPEAT> — see `<YYYY-MM-DD — ENTRY>`
- `<ENVIRONMENT KEY>` — <DRIFT / VERSION / MACHINE CONSTRAINT> — see `<YYYY-MM-DD — ENTRY>`

---

## Memory Maintenance Notes

- The file may contain apparently conflicting historical entries. Resolve by date, status, provenance, and explicit supersession rather than deleting history.
- When a finding becomes important enough to guide near-term work, add or refresh its compact mirror in `CONTEXT.md`.
- When `CONTEXT.md` points here, preserve the same nouns and keys. Retrieval quality depends on lexical continuity.
- If memory grows beyond convenient direct reading, that is expected. Improve indexing and traversal; do not neuter the memory substrate.
