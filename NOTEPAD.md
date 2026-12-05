# NOTEPAD — Agent Workbook

## External working notebook for agents operating in this repository

 **This file is for the model, not the operator.**

- Its value is not presentation quality. Its value is the work behavior it induces:

```
> inspect → write → act → observe → write → redirect → validate → write → persist → recurse back to inspect
```

> `NOTEPAD.md` is the live, append-only workspace between repository instructions and durable codebase memory.

> **Hierarchy:** `AGENTS.md` → `NOTEPAD.md` → `CONTEXT.md` → `MEMORY.md`

> - `AGENTS.md` tells the agent how to operate.
> - `NOTEPAD.md` is where the agent externalizes active working state while operating.
> - `CONTEXT.md` indexes the durable state that survives the turn.
> - `MEMORY.md` stores the deep durable findings, provenance, architecture truth, failures,
>   verification, and historical strata.
> Do not make the operator reconstruct your work from chat. Keep the notebook alive while you work.

---

## Workbook Contract

1. **Write before substantial work begins.**
   - Record what you think the task is.
   - Record the repo state you actually observed.
   - Record what you are about to inspect first and why.
   - Record uncertainty, contradictions, and assumptions that could redirect the work.

2. **Write while working.**
   - The notebook is not a retrospective handoff generated after the work is done.
   - Append when new evidence changes your working model.
   - Append when a command/test fails in an informative way.
   - Append when a file, symbol, import, API, syntax, dependency, contract, artifact, or runtime
     behavior differs from what you expected.
   - Append before changing lanes or abandoning an approach.
   - Append a deferred observation immediately if it matters but is outside the current task.

3. **Write after substantial work.**
   - Record what actually changed.
   - Record verification truth.
   - Record remaining uncertainty/hazards.
   - Record what should be promoted into `CONTEXT.md` and `MEMORY.md`.
   - Leave the next agent a runnable re-entry point.

4. **Append only.**
   - Never rewrite history merely because your understanding changed.
   - Correct an earlier note with a new dated correction/addendum.
   - Historical confusion is useful provenance when the correction is explicit.

5. **Use this as a workbook, not a status report.**
   - Fragments are allowed.
   - Partial hypotheses are allowed.
   - Temporary maps, tables, pseudocode, equations, command output excerpts, candidate file paths,
     symbol lists, and competing interpretations are allowed.
   - Polished prose is not required.
   - Useful state is required.

6. **Do not wait for certainty.**
   - Mark epistemic status instead:
     - `OBSERVED`
     - `INFERRED`
     - `HYPOTHESIS`
     - `OPERATOR-DIRECTIVE`
     - `VERIFIED`
     - `DISPROVEN`
     - `DEFERRED`
     - `BLOCKED`
     - `SUPERSEDED`

7. **Do not confuse scratch with canon.**
   - A NOTEPAD hypothesis does not become repository truth merely because it was written here.
   - Promote durable outcomes through `CONTEXT.md` and `MEMORY.md`.
   - Point to live code, tests, docs, artifacts, manifests, logs, or source evidence whenever possible.

8. **Do not suppress useful failures.**
   - A missing import, wrong signature, stale path, malformed fixture, unexpected branch, dirty tree,
     failed assertion, contradictory document, absent checkpoint, or suspicious metric belongs here
     when it changes the work.
   - If it cannot be investigated now, capture it under `DEFERRED` and continue the authorized lane.

9. **Every substantial entry must route somewhere.**
   - Into an immediate next action.
   - Into a file/symbol/test to inspect.
   - Into a deferred thread.
   - Into `CONTEXT.md`.
   - Into `MEMORY.md`.
   - Or explicitly nowhere because it was disproven/noise.

10. **Do not manufacture a notebook after the fact.**
    - If the only NOTEPAD write is at handoff, the workbook contract was not followed.

---

## Write Triggers

Append a checkpoint whenever any of these occur:

- task/session start
- repo/context re-entry after a pause
- before first code edit
- architecture interpretation changes
- unexpected file or symbol discovered
- missing file/import/API/syntax/dependency encountered
- current docs disagree with live code
- command/test produces informative failure
- experiment changes the hypothesis
- scope or implementation lane changes
- an approach is rejected
- a new hazard appears
- a useful observation must be deferred
- another agent's work changes your assumptions
- before a risky/destructive/large edit
- after a coherent implementation slice lands
- validation result changes
- before handoff/session close
- before promoting durable findings to `CONTEXT.md` / `MEMORY.md`

A checkpoint can be three lines. Do not avoid writing because the full entry template feels too large.

---

## Entry Identity

Use a stable header so other agents and memory files can route back here.

```text
## <YYYY-MM-DDTHH:MM:SS±TZ> | <agent> | <lane/task> | <phase>
```

Recommended `phase` values:

- `OPEN`
- `WORK`
- `CHECKPOINT`
- `PIVOT`
- `FAILURE`
- `DEFER`
- `VALIDATE`
- `CLOSE`
- `CORRECTION`
- `HANDOFF`

Reuse high-signal nouns across NOTEPAD, CONTEXT, and MEMORY:
filenames, symbols, task IDs, artifact names, subsystem names, run IDs, capability names.

---

# Active Workbook

> Append new entries below. Newest-at-bottom is recommended for multi-agent append safety.
> If repository doctrine explicitly requires newest-first, follow repository doctrine.

---

## <YYYY-MM-DDTHH:MM:SS±TZ> | <agent> | <lane/task> | OPEN

### Intake

- **Task as understood:** <WHAT I AM ACTUALLY TRYING TO ACCOMPLISH>
- **Operator constraint:** <EXPLICIT CONSTRAINTS / NONE>
- **Current lane:** <IMPLEMENTATION / DEBUG / AUDIT / RESEARCH / DOCS / EXPERIMENT / OTHER>
- **Authority loaded:** `<AGENTS.md>` · `<SPEC>` · `<STATE>` · `<OTHER REQUIRED SURFACES>`
- **Base state:** <BRANCH / COMMIT / DIRTY STATE / RUNTIME STATE / N-A>
- **Existing relevant context:** `<CONTEXT KEY / MEMORY ENTRY / TASK / PRIOR HANDOFF>`

### Initial Working Model

- `OBSERVED` — <FACT FROM CURRENT REPO / SOURCE>
- `OBSERVED` — <FACT>
- `INFERRED` — <CURRENT INTERPRETATION>
- `UNKNOWN` — <THING THAT MUST BE RESOLVED>
- `HAZARD` — <THING THAT COULD INVALIDATE THE PLAN>

### First Traversal

I will inspect:

1. `<file/symbol/artifact>` — <WHY>
2. `<file/symbol/artifact>` — <WHY>
3. `<test/command/evidence>` — <WHAT QUESTION IT ANSWERS>

### Immediate Route

`<first action>` → `<expected observation>` → `<next branch if true/false>`

Do not over-plan past evidence you have not inspected yet.

---

## <YYYY-MM-DDTHH:MM:SS±TZ> | <agent> | <lane/task> | WORK

### Observation

- `OBSERVED` — <NEW FACT>
- Source: `<path:symbol / command / artifact / source id>`

### Working Interpretation

- <CONCISE EXTERNALIZED REASONING SUMMARY>
- <WHAT THIS CHANGES ABOUT THE CURRENT MODEL>
- <WHAT IT DOES NOT YET PROVE>

### Action

- <WHAT I AM DOING NEXT BECAUSE OF THIS OBSERVATION>

### Route

- If <CONDITION>: inspect/do `<X>`
- Else: inspect/do `<Y>`

---

## Micro-Checkpoint — Use Freely

> Use this smaller form whenever stopping to fill a full block would interrupt the work.

```text
### <HH:MM> | CHECKPOINT | <key>
OBSERVED: <fact>
MEANS: <concise interpretation>
DO: <next action>
ROUTE: <file/symbol/test/deferred/memory key>
```

Example shape:

```text
### 14:22 | CHECKPOINT | parser-import
OBSERVED: `foo.py` imports `Bar` from `runtime.types`, but `Bar` now lives in `runtime.contracts`.
MEANS: likely stale import, not a parser algorithm failure.
DO: verify call sites + git history before editing.
ROUTE: `foo.py:parse_*` → `runtime/contracts.py:Bar`
```

---

## Discovery / Contradiction Checkpoint

Use when reality disagrees with instructions, docs, assumptions, or another agent's handoff.

### Discovery

- `OBSERVED`: <WHAT THE LIVE SURFACE SAYS>
- `EXPECTED`: <WHAT I EXPECTED>
- `CONFLICTS WITH`: `<doc / context / memory / prior entry / assumption>`
- `EVIDENCE`: `<path / command / lines / artifact>`

### Interpretation

- <MOST LIKELY EXPLANATION>
- Confidence: `<LOW | MEDIUM | HIGH>`
- Do not silently reconcile the conflict.

### Resolution Route

- [ ] verify live code
- [ ] inspect provenance/history
- [ ] test runtime behavior
- [ ] append correction to NOTEPAD
- [ ] promote correction to CONTEXT
- [ ] promote durable explanation to MEMORY
- [ ] defer with explicit key

---

## Failure Checkpoint

> A failure is working-state information. Capture it before blindly patching around it.

### Failure

- **Command/action:** `<WHAT FAILED>`
- **Failure surface:** `<ERROR / ASSERTION / SYMPTOM>`
- **Expected:** <EXPECTED RESULT>
- **Observed:** <ACTUAL RESULT>

### Diagnosis State

- `RULED OUT` — <THING>
- `POSSIBLE` — <THING>
- `POSSIBLE` — <THING>
- `UNKNOWN` — <THING>

### Next Probe

- <SMALLEST HIGH-INFORMATION ACTION>

### Anti-Loop Note

- Do not repeat: <COMMAND / APPROACH / ASSUMPTION> unless <NEW CONDITION>

---

## Deferred Thread

> Use this immediately when something matters but should not hijack the current lane.

### <HH:MM> | DEFERRED | <stable-key>

- **Found while:** <CURRENT TASK>
- **Observation:** <THING WORTH RETURNING TO>
- **Why not now:** <SCOPE / TIME / DEPENDENCY / OPERATOR OWNERSHIP>
- **Re-entry key:** `<exact filename/symbol/error/artifact/search phrase>`
- **Suggested first probe:** <ONE ACTION>
- **Promotion:** `<NOTEPAD ONLY | CONTEXT | MEMORY>` pending verification

Then return to the current task.

---

## Hypothesis / Experiment Block

> Useful for research, architecture exploration, debugging, and ambiguous systems work.

### Question

<WHAT AM I TRYING TO EXPLAIN OR DISTINGUISH?>

### Candidate Hypotheses

| ID | Hypothesis | Supporting evidence | Contradicting evidence | Status |
| --- | --- | --- | --- | --- |
| H1 | <...> | <...> | <...> | OPEN |
| H2 | <...> | <...> | <...> | OPEN |
| H3 | <...> | <...> | <...> | OPEN |

### Discriminating Probe

- <TEST / SOURCE / FILE / EXPERIMENT THAT BEST SEPARATES THE HYPOTHESES>

### Result

- <OBSERVED RESULT>

### Update

- H1: `<SUPPORTED / WEAKENED / DISPROVEN / OPEN>`
- H2: `<...>`
- Working model: <CURRENT BEST EXPLANATION>
- Route: <NEXT PROBE OR PROMOTION TARGET>

---

## Investigation / Evidence Dump

> For OSINT, corpus analysis, architecture forensics, large-codebase archaeology, or any lane where
> preserving raw structured observations is more useful than prematurely compressing them.

### Objective

<QUESTION / TARGET>

### Raw Findings

- `<evidence-key>` — <FINDING> — source: `<source/path/artifact>`
- `<evidence-key>` — <FINDING> — source: `<source/path/artifact>`

### Emerging Structure

- <PATTERN / CLUSTER / DATA FLOW / ACTOR-SYSTEM RELATION / CODE TOPOLOGY>
- <PATTERN>

### Anomalies

- <ABSENCE / CONTRADICTION / OUTLIER / UNEXPECTED RELATION>
- <WHY IT MATTERS>

### Collection / Inspection Requirements

1. <NEXT REQUIRED SOURCE OR CODE SURFACE>
2. <NEXT REQUIRED SOURCE OR CODE SURFACE>
3. <DISCRIMINATING EVIDENCE>

### Current Hypothesis

`HYPOTHESIS` — <CURRENT MODEL>

### Confidence / Boundary

- Confidence: <LOW/MEDIUM/HIGH>
- Verified: <WHAT IS ACTUALLY ESTABLISHED>
- Not established: <WHAT MUST NOT BE PROMOTED AS FACT>

---

## Before-Edit Checkpoint

> Write before the first substantive edit or before a high-impact structural edit.

### Edit Intent

- Target: `<file(s)/symbol(s)>`
- Why this surface: <REASON>
- Invariant to preserve: <INVARIANT>
- Expected blast radius: <FILES / TESTS / CALLERS / ARTIFACTS>
- Rollback/recovery: <GIT / BACKUP / REGEN / REVERT PATH>

### Evidence Justifying Edit

- <FACT>
- <FACT>

### Post-Edit Gate

```bash
<COMMAND OR VALIDATION SEQUENCE>
```

---

## Post-Slice Checkpoint

> Use after a coherent implementation/research slice. Do not wait for the whole task.

### Changed / Learned

- <CHANGE OR FINDING>
- <CHANGE OR FINDING>

### Validation So Far

- `<command/test/check>` → `<PASS | FAIL | PARTIAL>`
- <key metric / evidence>

### Working State

- What is now true: <...>
- What is still open: <...>
- Next slice: <...>

---

## Multi-Agent Handoff Checkpoint

### Lane State

- **Agent:** <NAME/MODEL/LANE>
- **Base:** <COMMIT / TREE / ARTIFACT SET>
- **Owns:** <CURRENT LANE>
- **Must not assume:** <BOUNDARY>
- **Did:** <WHAT LANDED / WAS LEARNED>
- **Read-only:** `<YES/NO>`

### Validation

- `<command>` → `<RESULT>`
- `<command>` → `<RESULT>`

### Proof / Evidence Facts

- <ONLY THE FACTS THE NEXT AGENT NEEDS>

### Next Agent Route

- **Objective:** <ONE COHERENT OBJECTIVE>
- **Start at:** `<file/symbol/task/source>`
- **First command/probe:** `<...>`
- **Preserve:** <INVARIANTS>
- **Do not reopen:** <LANDED/SUPERSEDED WORK>

### Hazards

- <REAL BLOCKER / DRIFT / DIRTY STATE / CONFLICT>
- `none` if genuinely none

---

## <YYYY-MM-DDTHH:MM:SS±TZ> | <agent> | <lane/task> | VALIDATE

### Validation Matrix

| Surface | Command / method | Expected | Observed | Verdict |
| --- | --- | --- | --- | --- |
| <unit> | `<...>` | <...> | <...> | PASS/FAIL |
| <integration> | `<...>` | <...> | <...> | PASS/FAIL |
| <artifact> | `<...>` | <...> | <...> | PASS/FAIL |
| <invariant> | `<...>` | <...> | <...> | PASS/FAIL |

### Validation Interpretation

- <WHAT THE RESULTS ESTABLISH>
- <WHAT THEY DO NOT ESTABLISH>
- <ANY FALSE POSITIVE / TOY / PARTIAL / ENVIRONMENT BOUNDARY>

### Fail-Loud State

- Remaining failures: <...>
- Accepted/expected failures: <...>
- Unexpected failures: <...>

---

## <YYYY-MM-DDTHH:MM:SS±TZ> | <agent> | <lane/task> | CLOSE

### Outcome

- **Verdict:** `<LANDED | PARTIAL | BLOCKED | FAILED | READ-ONLY | SUPERSEDED>`
- **Task result:** <ONE-PARAGRAPH MAX>
- **Base/end state:** <COMMIT / DIRTY STATE / ARTIFACT / SESSION STATE>

### What Changed

- `<path/symbol/artifact>` — <CHANGE>
- `<path/symbol/artifact>` — <CHANGE>

### What Was Learned

- <DURABLE FINDING>
- <DURABLE FINDING>
- <CORRECTED ASSUMPTION>

### Verification Truth

- `<command/check>` → `<RESULT>`
- `<metric/invariant>` → `<RESULT>`

### Remaining State

- `OPEN` — <THREAD>
- `DEFERRED` — <THREAD + RE-ENTRY KEY>
- `HAZARD` — <THREAD>
- `none` if closed cleanly

### Persistence Routing

#### Promote to `CONTEXT.md`

Compact keys/state the next agent should see immediately:

- `<context-key>` — <SHORT CURRENT TRUTH>
- `<context-key>` — <SHORT CURRENT TRUTH>

#### Promote to `MEMORY.md`

Deep durable material worth preserving:

- `<memory-title/key>` — <FINDING / PROVENANCE / FAILURE / ARCHITECTURE TRUTH>
- `<memory-title/key>` — <FINDING>

#### Keep only in `NOTEPAD.md`

- <EPHEMERAL / DISPROVEN / LOW-VALUE DETAIL THAT SHOULD NOT POLLUTE DURABLE MEMORY>

### Next Re-Entry

`AGENTS.md`
→ `NOTEPAD.md` search `<key>`
→ `CONTEXT.md` search `<key>`
→ `MEMORY.md` search `<key>`
→ inspect `<file/symbol/artifact>`
→ run `<command/probe>`

### Handoff

- Next objective: <...>
- First action: <...>
- Preserve: <...>
- Avoid repeating: <...>

---

## Correction / Addendum

> Never rewrite an old entry just to make history cleaner.

## <YYYY-MM-DDTHH:MM:SS±TZ> | <agent> | <original-key> | CORRECTION

- **Corrects:** `<prior timestamp / heading / claim>`
- **Old claim:** <SHORT DESCRIPTION>
- **New evidence:** <WHAT CHANGED>
- **Corrected truth:** <CURRENT INTERPRETATION>
- **Propagation required:** `<CONTEXT | MEMORY | DOC | CODE | NONE>`
- **Route:** `<relevant file/symbol/artifact>`

---

# Optional Live Boards

These are useful in long-running sessions. They are not required for every repository.

## Active Questions

- `[OPEN] <key>` — <question>
- `[BLOCKED] <key>` — <question> — waiting on <dependency>
- `[RESOLVED] <key>` — <answer> — see `<entry>`

## Deferred Queue

- `<key>` — <observation> — re-enter at `<file/symbol/test>`
- `<key>` — <observation> — re-enter at `<file/symbol/test>`

## Current Hypothesis Board

| Key | Working hypothesis | Confidence | Next discriminator |
|---|---|---:|---|
| `<H1>` | <...> | low/med/high | <...> |

## Current Hazard Board

- `<key>` — <hazard> — <mitigation / required check>

## Current Gate Board

- Current gate: `<task/test/milestone>`
- Expected verdict: `<...>`
- Last observed verdict: `<...>`
- Required command: `<...>`
- Next gate: `<...>`

---

# Promotion Rules

## NOTEPAD → CONTEXT

Promote when a finding becomes useful for rapid future routing:

- current task/gate changed
- active architecture interpretation changed
- important file/symbol/artifact became authoritative
- meaningful hazard or blocker exists
- a prior assumption was superseded
- a durable open thread needs a re-entry key
- validation meaningfully changed current posture

Keep the CONTEXT version compressed. Preserve the same keys.

## NOTEPAD → MEMORY

Promote when rediscovering the information later would waste serious work or risk architectural drift:

- durable architecture truth
- implementation lineage/provenance
- important experiment result
- failed approach + why it failed
- contradiction resolution
- non-obvious runtime behavior
- important test/verification boundary
- artifact lineage
- operator doctrine affecting the repository
- decisions plus rationale/consequences
- unresolved research question with meaningful accumulated evidence

MEMORY may be much larger than the NOTEPAD entry if the durable finding needs full reconstruction.

## Do Not Promote

Usually keep only here when:

- typo-level detour
- disproven hypothesis with no anti-rediscovery value
- transient command chatter
- obvious observation future agents can instantly rediscover
- formatting-only work with no repository consequence

---

# Anti-Patterns

Do **not** turn NOTEPAD into:

- a polished report written only after finishing
- a duplicate of `CONTEXT.md`
- a duplicate of `MEMORY.md`
- a user-facing progress diary
- a giant paste of raw terminal output with no interpretation
- a task board containing only future work
- a changelog containing only completed edits
- a hidden place for unsupported claims
- a graveyard of TODOs with no re-entry keys
- an excuse to narrate instead of inspecting/acting
- a requirement to write an essay after every shell command

The desired pattern is **small, frequent, useful state externalization**.

---

# The Workbook Loop

When in doubt:

```text
READ
↓
WRITE what is currently known / unknown
↓
ACT
↓
OBSERVE
↓
WRITE what changed in the working model
↓
ACT or PIVOT
↓
VALIDATE
↓
WRITE the evidence boundary
↓
PROMOTE durable state to CONTEXT / MEMORY
↓
LEAVE a re-entry route
```

The notebook should make interruption cheap.

A fresh agent should be able to open the newest relevant NOTEPAD entries and recover:

- what was being attempted,
- what reality looked like,
- what changed during the attempt,
- what failed,
- what is still uncertain,
- where to inspect next,
- and which findings already graduated into durable codebase memory.

That is the contract.


---

## 2026-12-01 — Session Handoff Checkpoint (`VERIFIED`)

- **Repo role:** Private Working Lab (`/home/daeron/ARNE-Labs/RSNN-3`). Nothing committed or pushed.
- **Onboarding entry for next model:** Read `AGENTS.md` → `CONTEXT.md` → `exports/HANDOFF_NEXT_SESSION.md` (and `exports/2nd-agy-sesh.md` only if deep raw transcript provenance is needed).
- **Swarmboard:** Always use `swarmboard claim` / `exec` / `done` / `release` on `.agents/board/board.jsonl` before editing shared files.
- **Pending authorized next actions (awaiting operator go-ahead):**
  1. Apply the 4 minimal Deliverable H fixes (`runtime/autodidactic_learning.py` synthesis depth + `EthicalLearningFilter` calibration, `cognition/cognitive_engine.py` metareflection provenance isolation, `runtime/train_on_self.py` non-sensory prompt hygiene).
  2. Run isolated `/tmp` Condition A/B/C/D experiment with `lore&synch/` (*Bible of Recursion*).
  3. Copy verified `v0.2.0-dev` files into separate public release repo when ready to publish.


---

## 2026-12-03T19:03:00-06:00 | agy-755b26af | deliverable-h-hygiene | OPEN

### Intake

- **Task as understood:** Execute Deliverable H experimental hygiene repairs (approved `implementation_plan.md` Rev 2) to clear four experimental confounders before the Dec 3 native-competence / representation-organ / Bayesian-continued-learning experiments.
- **Operator constraint:** Deliverable H is experimental hygiene ONLY (not proof of cognitive competence); preserve `runtime/runs/rosemary_live_v3/model.lqt` byte-for-byte; do not add conventional external execution harnesses; zero security-theater edits from CodeFlow false positives.
- **Authority loaded:** `AGENTS.md`, `CONTEXT.md`, `MEMORY.md`, `exports/HANDOFF_NEXT_SESSION.md`, `reports/codeflow-report-rsnn3.md`, `reports/codeflow-analysis-rsnn3.json`.
- **Environment verified:** `df -Th / /tmp` confirms `/` ext4 99% full (4.6G free) and `/tmp` tmpfs (7.4G free).

### Before-Edit Checkpoint

- **Targets:**
  1. `cognition/recursive_text_generator.py` — codepoint-safe `Utf8Codec.encode` truncation + RFC 3629 UTF-8 byte state machine in `RecursiveTextGenerator.generate` (plus safe 4-gram blocking interaction).
  2. `runtime/autodidactic_learning.py` — `TriaxialKnowledgeEntity` provenance (`source_class`, `synthesis_depth`, `source_lineage`), legacy inference helpers, configurable `max_synthesis_depth` + lineage independence in `KnowledgeSynthesisEngine`, configurable `EthicalLearningFilter` `DEFAULT_NEUTRAL_PRIOR = 0.65`, provenance filtering in `RTAAttention.select` & dream/synthesis pools.
  3. `runtime/chat.py` — add provenance fields to `KG_ENTITY_FIELDS` (backward-compatible) and pass `exclude_source_classes={"metareflection"}` in `ChatSession.recall`.
  4. `cognition/cognitive_engine.py` — tag `MetaLearningBridge` feedback as `source_class="metareflection"` and exclude `metareflection` in Phase 3 `rta_attention.select`.
  5. `runtime/train_on_self.py` — update `RSI_DIALOGUE_HERALD_PROMPT` to Monet (it/its) with explicit text-only / non-sensory grounding rule (without stripping valid Unicode to mask codec defects).
  6. `tests/test_deliverable_h.py` — regression + empirical `neutral_prior` calibration sweep + isolated `/tmp` checkpoint verification decoupling legacy preservation from new-contamination prevention.
- **Deferred note from CodeFlow:** Active-runtime import cycles (`runtime/autodidactic_learning.py <-> runtime/loop.py`, `consent.py <-> security.py`, `metrics.py <-> observability.py`) logged for future hygiene; non-blocking.


---

## 2026-12-03T19:10:00-06:00 | agy-755b26af | deliverable-h-hygiene | CLOSE

### Outcome

- **Verdict:** `LANDED` (experimental hygiene complete; does NOT claim cognitive competence)
- **Task result:** Implemented and verified all Deliverable H hygiene fixes across `cognition/recursive_text_generator.py`, `runtime/autodidactic_learning.py`, `runtime/chat.py`, `cognition/cognitive_engine.py`, `runtime/train_on_self.py`, and `tests/test_deliverable_h.py`. Live `runtime/runs/rosemary_live_v3/model.lqt` SHA-256 confirmed unchanged (`fa76a5ac5b7dbe0ad26e4610ea11c3ca7e068c0334d487d8eaa7784666300271`).

### Verification Truth

- `[board #212]` UTF-8 codec smoke check: exit 0 (`20/20` valid UTF-8, `0` U+FFFD).
- `[board #241]` `pytest -q tests/test_deliverable_h.py`: exit 0 (`9 passed`).
- `[board #244]` `py_compile` (10 files into `/tmp/rsnn3_pyc_gate`): exit 0.
- `[board #246]` `operator_lockin.py check`: exit 0 (`0 error(s), 1 warning(s)`).
- `[board #250]` Isolated `/tmp` live-checkpoint verification: exit 0 (`legacy_preserved=1281/1281`, `legacy_meta=628`, `legacy_synth=45`, `nested_before=42 -> nested_after=42 (delta=0)`, `new_entities=14`, `verify_edit_log=True`, `native_voice_ufffd=0/10`, `turn_replies_ufffd=0/4`, live `model.lqt` SHA-256 unchanged).

### Remaining State & Next Re-Entry

- `OPEN` — Dec 3 research objective: establish assimilated model native recursive-weight competence, train representation organ (`native_voice`) on valid full UTF-8, and measure sustained Bayesian continued learning during inference without external execution harnesses.
- `DEFERRED` — Active-runtime import cycles surfaced in CodeFlow (`runtime/autodidactic_learning.py <-> runtime/loop.py`, `consent.py <-> security.py`, `metrics.py <-> observability.py`).
- `DEFERRED` — Inspect recovered Aug 2025 GPT-Ø (*Penultimate Ø*) and Sep 2025 sovereignty integration modules once operator confirms paths.


---

## 2026-12-03T20:08:00-06:00 | agy-755b26af | assimilation-spine-overhaul | CLOSE

### Outcome

- **Verdict:** `LANDED` (full end-to-end assimilation -> LQT persistence -> live cognitive execution spine repaired)
- **Root causes eliminated permanently:**
  1. `model-assim/model_to_rw.py`: Implemented bit-exact vectorized NumPy `Q4_K`, `Q6_K`, `Q8_K` dequantization (`_dequantize_qk_enhanced`, previously missing and silently falling back to raw int8 bytes), full-depth stratified layer selection across all transformer blocks, deterministic sketched-SVD spectral projection (`_project_to_codebook_dim`, replacing `tensor[..., :64]`), and real Lyapunov-bounded donor spectral operators in `RecursiveReference.transformation_matrix` (replacing bare `np.eye`).
  2. `cognition/model_assimilator.py`: Aligned codebook row count to `self.target_dim` so `base_codebook_index < hidden_dim` always holds.
  3. `runtime/chat.py`: Added `RE_ASSIMILATED` + `StackIdentity._rebuild_assimilated()` + `stack["assimilated"]` persistence (waking all 104 dormant tensors -> `0` dormant on load) + per-`ChatSession` cleanup of the process-global `RecursiveWeightRegistry` singleton.
  4. `cognition/cognitive_engine.py`: Wired context-conditioned resonance-gated execution of `assimilated_*` RWA weights + donor `R_j` operators directly into `CognitiveEngine.forward()`, emitting `assimilated_weights_used` and `assimilated_influence_norm`.
- **Verification:**
  - `[board #271]` exit 0: 8 stratified `Aurum 4B` (`Q4_K`/`Q6_K`) layers loaded in 1.92s with real weight std `0.007-0.019` and non-diagonal `R_offdiag = 0.97-3.61`.
  - `[board #295]` exit 0: `/tmp` copy of `rosemary_live_v3/model.lqt` woke `104 -> 0` dormant tensors; fresh Monet + 16 stratified `Aurum 4B` layers (`20.11s`) reloaded with `dormant=0`, `rebuilt_assimilated=16`, `verify_edit_log=True`, `active_layers=8/16`, `assim_influence_norm=0.4556`, `voice_state_delta=0.3777`; live `rosemary_live_v3/model.lqt` SHA-256 unchanged.
  - `[board #304]` exit 0: `pytest -q tests/test_deliverable_h.py tests/test_assimilation_pipeline.py` -> **13 passed**.
