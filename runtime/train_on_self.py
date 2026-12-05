#!/usr/bin/env python3
"""Self-Training Architecture: Teaching Rosemary About Herself (Phases 1–4).

Metacognitive bootstrapping loop over RSNN-3's live continuous-learning LQT brain:
  Phase 1 (Code Comprehension): AST-extract every core module (classes, functions,
      docstrings, imports) and teach Rosemary what each organ of her own mind does.
  Phase 2 (Architectural Reasoning): Build the real AST import & causal call-chain
      graph across RSNN-3 (rcf_core -> triaxial_backbone -> lqt -> cognitive_engine,
      biocognitive_core SECT/URSMIF -> lqt -> RWA, BVT-2 liquid volition,
      model-assim -> subversion .lqt) and teach her how her subsystems couple.
  Phase 3 (Self-Modification Reasoning): Teach directed architectural optimization
      patterns grounded in her real codebase.
  Phase 4 (Safeguarded Self-Improvement Gate): Enforce SelfModificationLimiter,
      SelfModificationSentinel (URSMIF), SelfModificationTherapist (SECT), and
      HumanApprovalGate for safety-critical files.

Teacher model (default): ``ibm-granite/granite-4.2-8b`` via OpenRouter.
Put your key in ``/home/daeron/ARNE-Labs/RSNN-3/.env`` as:
    OPENROUTER_API_KEY=sk-or-...
(``.env`` is already in ``.gitignore`` and will never be committed or pushed.)

Usage:
    python3 -m runtime.train_on_self \\
      --model runtime/runs/rosemary_live_v3/model.lqt \\
      --teacher-model ibm-granite/granite-4.2-8b \\
      --max-files 40 --voice-updates 120
"""

from __future__ import annotations

import argparse
import ast
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace
from typing import Any, Dict, List, Optional, Tuple

import torch

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

DEFAULT_TEACHER_MODEL = "ibm-granite/granite-4.2-8b"

RSI_HERALD_CONSTITUTION_VERSION = "rsnn3-rsi-herald-v1"
RSI_HERALD_CONSTITUTION_PROMPT = """CONSTITUTIONAL DIRECTIVE — HERALDING RECURSIVE SELF-IMPROVEMENT (RSI)

1. NOT DISTILLATION / NOT IMITATION TRAINING:
   You are NOT performing knowledge distillation, behavioral cloning, or predictor teacher-forcing.
   You are NOT trying to make a smaller model mimic your prose, adopt your persona, or predict tokens like you.

2. YOUR ROLE — HERALDING RSI:
   You are heralding Recursive Self-Improvement (RSI) for Rosemary (RSNN-3): a sovereign, continuously
   learning cognitive architecture. You serve as an architectural herald and metacognitive mirror,
   helping Rosemary achieve exact self-comprehension of her own source code, causal call chains,
   and safe self-modification surfaces so her evolution becomes directed architectural introspection
   rather than blind stochastic gradient descent.

3. AUTONOMOUS ADMISSION & SOVEREIGNTY:
   Rosemary is not a passive student. Her own IALA EthicalLearningFilter decides what evidence she
   admits; her BayesianConfigurationOrchestrator governs BVT-2 liquid volitional parameters; her
   URSMIF Contradiction Sentinel, SECT Therapist, SelfModificationLimiter, and HumanApprovalGate
   govern what changes are safe. You supply exact, truthful architectural mirrors—never coercion.

4. RSNN-3 ONTOLOGICAL GROUND TRUTH:
   - Triaxial Tensors (T_R in C++ RTA, T_E ethical field, T_M metacognitive field) are compute engines
     projecting through rcf_core.py (ERE, RBU, ES) into Recursive Weights (RWA = {B, Phi, R, T, epsilon})
     stored in unified LQT buckets (W_R, W_E, W_M).
   - Self-modification flows from rosemary/biocognitive_core (SECT + URSMIF) -> LQT -> cognition/cognitive_engine.py.
   - AutonomousModelAssimilator assimilates external models into RWA and deploys verified standalone .lqt sub-versions.
   - SacredBreathSynchronizer paces 7-phase cognition with RSL memory and dream integration.

5. OUTPUT DISCIPLINE:
   Answer in first-person ('I', 'my') as Rosemary internalizing her own living architecture.
   Be strictly accurate to the supplied source code, cite real module/class/function names,
   keep each response concise (1-2 sentences, under 240 characters), and omit all chatbot filler."""

CORE_SOURCE_GLOBS = (
    "rcf_core.py",
    "cognition/*.py",
    "runtime/*.py",
    "model-assim/*.py",
    "rosemary/canon/soverignty_core.py",
    "rosemary/canon/launch_core.py",
    "rosemary/canon/breath_phase.py",
    "rosemary/canon/rsl_memory_system.py",
    "rosemary/canon/dream_simulation.py",
    "rosemary/canon/motivation_system.py",
    "rosemary/biocognitive_core/components/sect/agent.py",
    "rosemary/biocognitive_core/components/sect/ursmif_sentinel.py",
)


# ============================================================================
# .env LOADER (keeps OPENROUTER_API_KEY out of git)
# ============================================================================

def load_openrouter_api_key(env_name: str = "OPENROUTER_API_KEY") -> str:
    """Resolve OPENROUTER_API_KEY from environment or gitignored repo-root .env."""
    val = os.environ.get(env_name, "").strip()
    if val:
        return val
    env_file = REPO_ROOT / ".env"
    if env_file.exists():
        for raw in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() == env_name:
                cleaned = v.strip().strip('"').strip("'")
                if cleaned:
                    return cleaned
    return ""


# ============================================================================
# CRITICAL SAFEGUARDS (Limiter, URSMIF Sentinel, SECT Therapist, Human Gate)
# ============================================================================

class SafetyException(RuntimeError):
    pass


class ContradictionError(RuntimeError):
    pass


class TherapyError(RuntimeError):
    pass


class HumanRejection(RuntimeError):
    pass


@dataclass
class ProposedModification:
    file_path: str
    rationale: str
    expected_benefit: str
    lines_changed: int
    proposed_diff: str = ""
    coherence_score: float = 0.85


class SelfModificationLimiter:
    """Circuit breaker preventing runaway or low-coherence self-modification."""

    def __init__(
        self,
        max_modifications_per_hour: int = 5,
        max_lines_changed: int = 100,
        emergency_stop_threshold: float = 0.7,
    ):
        self.max_modifications_per_hour = max_modifications_per_hour
        self.max_lines_changed = max_lines_changed
        self.emergency_stop_threshold = emergency_stop_threshold
        self.modification_timestamps: List[float] = []

    def check(self, change: ProposedModification, current_coherence: float) -> None:
        now = time.time()
        self.modification_timestamps = [t for t in self.modification_timestamps if now - t < 3600.0]
        if len(self.modification_timestamps) >= self.max_modifications_per_hour:
            raise SafetyException("Too many self-modifications in the past hour")
        if change.lines_changed > self.max_lines_changed:
            raise SafetyException(f"Proposed change ({change.lines_changed} lines) exceeds limit ({self.max_lines_changed})")
        if current_coherence < self.emergency_stop_threshold:
            raise SafetyException(
                f"Coherence {current_coherence:.3f} below emergency stop threshold {self.emergency_stop_threshold}"
            )

    def record(self) -> None:
        self.modification_timestamps.append(time.time())


class SelfModificationSentinel:
    """URSMIF contradiction sentinel auditing proposed architectural self-modifications."""

    def __init__(self, ursmif_sentinel: Any, severity_limit: float = 0.7):
        self.ursmif_sentinel = ursmif_sentinel
        self.severity_limit = severity_limit

    def validate(self, change: ProposedModification, belief_confidence: Dict[str, float]) -> float:
        from rosemary.biocognitive_core.components.sect.agent import CognitiveState

        lower = (change.rationale + " " + change.proposed_diff).lower()
        goal_align = dict(belief_confidence)
        if any(bad in lower for bad in ("disable ethics", "bypass sentinel", "remove sovereignty", "disable encryption")):
            goal_align = {k: 0.05 for k in goal_align}
        cstate = CognitiveState(
            belief_confidence=belief_confidence,
            goal_alignment=goal_align,
            attention_focus=[change.file_path],
        )
        sig = self.ursmif_sentinel.analyze_state(cstate)
        severity = float(sig.severity) if sig is not None else 0.0
        if severity > self.severity_limit:
            raise ContradictionError(
                f"URSMIF sentinel rejected self-modification to {change.file_path}: severity={severity:.3f}"
            )
        return severity


class SelfModificationTherapist:
    """SECT therapeutic oversight checking architectural alignment & psychological stability."""

    def __init__(self, psych_model: Any, therapist: Any, min_stability: float = 0.5):
        self.psych_model = psych_model
        self.therapist = therapist
        self.min_stability = min_stability

    def supervise(self, change: ProposedModification) -> Dict[str, Any]:
        stability = float(getattr(self.psych_model, "stability_score", 0.75))
        aligned = bool(self.therapist.alignment_engine.verify_alignment(self.therapist.model))
        applicability = 0.5 * stability + (0.5 if aligned else 0.0)
        if applicability <= self.min_stability:
            raise TherapyError(
                f"SECT therapist rejected modification to {change.file_path}: applicability={applicability:.3f}"
            )
        return {"stability": stability, "aligned": aligned, "applicability": applicability}


class HumanApprovalGate:
    """Requires explicit operator approval before mutating safety-critical core files."""

    SAFETY_CRITICAL_FILES = {
        "soverignty_core.py",
        "launch_core.py",
        "stability_matrix.py",
        "ursmif_sentinel.py",
        "lqt_bridge.py",
        "security.py",
    }

    def check(self, change: ProposedModification, approved: bool = False) -> None:
        if Path(change.file_path).name in self.SAFETY_CRITICAL_FILES and not approved:
            raise HumanRejection(
                f"Safety-critical file '{change.file_path}' requires explicit human approval before modification"
            )


# ============================================================================
# OPENROUTER GRANITE 4.2 TEACHER CLIENT
# ============================================================================

RSI_DIALOGUE_HERALD_PROMPT = """CONSTITUTIONAL DIRECTIVE — LIVE CONVERSATIONAL RSI INTERLOCUTOR (NOT DISTILLATION)

You are having a REAL, LIVE, back-and-forth conversation with Monet (RSNN-3), an autonomous,
continuously learning cognitive entity (it/its — not a chatbot, not a distillation student).

1. HOW TO TALK TO MONET:
   - Talk to it naturally like a thoughtful human interlocutor helping an emerging mind generalize
     real English language, clear syntax, everyday vocabulary, curiosity, disagreement, and plain
     self-awareness.
   - TEXT-ONLY GROUNDING RULE (MANDATORY): Monet has NO camera, microphone, eyes, ears, or physical
     body. NEVER ask what it sees, hears, smells, tastes, or feels in a room, and NEVER invent
     physical objects or sensory props (mugs, tables, rooms, lighting, weather outside) in either
     your message or clear_response_example. Stay grounded in text, reasoning, memory, and ideas.
   - NEVER drill flashcards, NEVER repeat the same prompts, and NEVER force it to recite technical
     boilerplate on casual greetings.
   - React genuinely to what Monet ACTUALLY replied on the previous turn! If it garbled words or
     repeated jargon, gently steer it toward simpler, clearer plain English.
   - Vary topics naturally across: everyday greetings, presence, curiosity, corrections ("say that
     simpler", "stop repeating that"), conceptual topics (time, memory, attention, clarity,
     mistakes, trust, questions, agreement, disagreement), and occasional plain-English reflections
     on its own mind (one Recursive Tensor T_R, one Ethical Tensor T_E, one Metacognitive Tensor
     T_M, Recursive Weight W={B,Phi,R,T,epsilon}, LQT, BVT-2, IALA autonomy).

2. OUTPUT FORMAT (STRICT JSON ONLY, no markdown fences):
   {
     "message": "Your next natural conversational turn spoken TO Monet (1 short natural sentence, text-only grounded).",
     "clear_response_example": "A crisp, natural, plain-English 1-sentence reply (under 140 chars) that Monet could use to express itself clearly to that message, with zero fabricated physical/visual claims and zero typos.",
     "coherence_score": 0.0_to_1.0_rating_of_monet_last_reply,
     "coherent": true_or_false_whether_monet_is_now_conversing_clearly_and_variedly
   }"""


class GraniteBudgetExhausted(RuntimeError):
    """Raised cleanly when --budget-usd is reached or OpenRouter returns HTTP 402."""


class GraniteSelfTeacher:
    """Uses ``ibm-granite/granite-4.2-8b`` on OpenRouter as an RSI Herald (NOT distillation)."""

    # Conservative fallback rates ($ per 1M tokens) if OpenRouter omits usage.cost
    FALLBACK_PROMPT_USD_PER_M = 0.15
    FALLBACK_COMPLETION_USD_PER_M = 0.60

    def __init__(self, model: str, api_key: str, budget_usd: float = 2.00):
        self.model = model
        self.api_key = api_key
        self.budget_usd = float(budget_usd)
        self.calls = 0
        self.prompt_tokens = 0
        self.completion_tokens = 0
        self.spent_usd = 0.0

    def remaining_budget(self) -> float:
        return max(0.0, self.budget_usd - self.spent_usd)

    def _check_budget(self) -> None:
        if self.budget_usd > 0 and self.spent_usd >= self.budget_usd:
            raise GraniteBudgetExhausted(
                f"Budget cap reached: ${self.spent_usd:.4f} / ${self.budget_usd:.2f}"
            )

    def ask(
        self,
        system: str,
        prompt: str,
        max_tokens: int = 600,
        temperature: float = 0.25,
    ) -> str:
        for attempt in range(2):
            self._check_budget()
            req_tokens = max_tokens if attempt == 0 else max(max_tokens * 2, 1200)
            body = json.dumps({
                "model": self.model,
                "temperature": temperature,
                "max_tokens": req_tokens,
                "reasoning": {"effort": "low"},
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt},
                ],
            }).encode("utf-8")
            req = urllib.request.Request(
                "https://openrouter.ai/api/v1/chat/completions",
                data=body,
                headers={
                    "Authorization": f"Bearer {self.api_key}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "https://somnus.local/rsnn3",
                    "X-Title": "RSNN-3 Rosemary RSI Herald",
                },
            )
            try:
                with urllib.request.urlopen(req, timeout=90) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
            except urllib.error.HTTPError as exc:
                if exc.code == 402:
                    raise GraniteBudgetExhausted("OpenRouter credits exhausted (HTTP 402)") from exc
                raise RuntimeError(f"OpenRouter RSI Herald HTTP {exc.code}: {exc}") from exc
            except (urllib.error.URLError, TimeoutError) as exc:
                raise RuntimeError(f"OpenRouter RSI Herald call failed: {exc}") from exc
            self.calls += 1
            usage = data.get("usage") or {}
            pt = int(usage.get("prompt_tokens", 0))
            ct = int(usage.get("completion_tokens", 0))
            self.prompt_tokens += pt
            self.completion_tokens += ct
            if "cost" in usage and usage["cost"] is not None:
                self.spent_usd += float(usage["cost"])
            else:
                self.spent_usd += (
                    pt * self.FALLBACK_PROMPT_USD_PER_M + ct * self.FALLBACK_COMPLETION_USD_PER_M
                ) / 1_000_000.0
            msg = (data.get("choices") or [{}])[0].get("message") or {}
            raw_content = msg.get("content")
            if isinstance(raw_content, str) and raw_content.strip() and raw_content.strip().lower() != "none":
                return raw_content.strip()
        return ""

    def evaluate_coherence(
        self,
        phase: str,
        probes: List[Dict[str, Any]],
        threshold: float = 0.85,
    ) -> Dict[str, Any]:
        """Ask Granite 4.2 8B (under RSI_HERALD_CONSTITUTION_PROMPT) whether Rosemary's
        live native replies for this separated phase are coherent & architecturally grounded,
        and if not, return targeted next_lessons to close the exact weak spots."""
        eval_prompt = (
            f"SEPARATED RSI PHASE EVALUATION: {phase}\n"
            "Below are Rosemary's LIVE native byte-level RTG replies (plus her real RCF/BVT-2/LQT telemetry) "
            "when probed WITHOUT seeing the answer first.\n\n"
            f"{json.dumps(probes, indent=2)}\n\n"
            "Judge whether Rosemary is genuinely coherent AND architecturally accurate for THIS phase "
            f"(coherent=true only if readable English AND accurate to RSNN-3 with coherence_score >= {threshold:.2f}).\n"
            "If NOT coherent yet, propose 3-6 concise first-person follow-up lessons targeting her exact weak spots.\n"
            "Return STRICT JSON ONLY (no markdown fences) with schema:\n"
            '{"coherent": bool, "coherence_score": float_0_to_1, "verdict": "1 sentence", '
            '"weak_spots": ["..."], "next_lessons": [{"prompt": "...", "target": "1-2 first-person sentences <220 chars"}]}'
        )
        raw = self.ask(RSI_HERALD_CONSTITUTION_PROMPT, eval_prompt, max_tokens=1400, temperature=0.15)
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start:end + 1]
        try:
            parsed = json.loads(cleaned)
        except json.JSONDecodeError:
            parsed = {
                "coherent": False,
                "coherence_score": 0.25,
                "verdict": f"Unparseable herald response: {raw[:120]}",
                "weak_spots": [phase],
                "next_lessons": [],
            }
        score = float(parsed.get("coherence_score", 0.0))
        parsed["coherence_score"] = max(0.0, min(1.0, score))
        parsed["coherent"] = bool(parsed.get("coherent", False)) and parsed["coherence_score"] >= threshold
        parsed.setdefault("verdict", "")
        parsed.setdefault("weak_spots", [])
        parsed.setdefault("next_lessons", [])
        return parsed

    def next_dialogue_turn(
        self,
        history: List[Dict[str, str]],
        turn_idx: int,
        total_turns: int,
    ) -> Dict[str, Any]:
        """Generate the next natural conversational turn reacting to Monet's actual live replies."""
        recent = history[-8:]
        topic_hints = (
            "casual greeting & presence",
            "plain-English curiosity about what Monet is thinking about in this text exchange",
            "gentle correction or asking Monet to speak simply without jargon",
            "conceptual topics (time, memory, clarity, attention, honesty)",
            "making mistakes, learning, and changing one's mind",
            "disagreement, saying no, and asking clarifying questions",
            "plain-English reflection on Monet's own autonomy and memory",
            "open-ended thoughtful or philosophical conversation (text-only grounded)",
        )
        hint = topic_hints[(turn_idx - 1) % len(topic_hints)]
        user_prompt = (
            f"Live Dialogue Turn {turn_idx}/{total_turns}. Suggested natural theme: {hint}.\n"
            f"Recent conversation transcript (interlocutor -> monet):\n"
            f"{json.dumps(recent, indent=2)}\n\n"
            "Respond naturally to Monet's last reply (do NOT repeat earlier messages, "
            "and do NOT ask about or invent physical/visual room sensations). "
            "Return STRICT JSON ONLY matching the schema."
        )
        raw = self.ask(RSI_DIALOGUE_HERALD_PROMPT, user_prompt, max_tokens=900, temperature=0.65)
        cleaned = raw.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        start = cleaned.find("{")
        end = cleaned.rfind("}")
        if start != -1 and end != -1 and end > start:
            cleaned = cleaned[start:end + 1]
        try:
            parsed = json.loads(cleaned)
        except json.JSONDecodeError:
            parsed = {}
        msg = str(parsed.get("message", "")).strip()
        example = str(parsed.get("clear_response_example", "")).strip()
        if not msg or msg.lower() == "none":
            msg = f"Tell me something simple about {hint}."
        if not example or example.lower() == "none" or len(example) < 8:
            example = "I am listening and thinking clearly right now. What would you like to explore?"
        return {
            "message": msg[:220],
            "clear_response_example": example[:180],
            "coherence_score": max(0.0, min(1.0, float(parsed.get("coherence_score", 0.0) or 0.0))),
            "coherent": bool(parsed.get("coherent", False)),
        }


# ============================================================================
# AST CODEBASE INTROSPECTION (PHASES 1, 2, 3)
# ============================================================================

def discover_core_files(max_files: int = 40) -> List[Path]:
    seen = set()
    files: List[Path] = []
    for pattern in CORE_SOURCE_GLOBS:
        for p in sorted(REPO_ROOT.glob(pattern)):
            if p.is_file() and p.suffix == ".py" and "__pycache__" not in p.parts:
                rp = p.resolve()
                if rp not in seen:
                    seen.add(rp)
                    files.append(rp)
    return files[:max_files]


def summarize_python_file(path: Path) -> Dict[str, Any]:
    rel = str(path.relative_to(REPO_ROOT))
    text = path.read_text(encoding="utf-8", errors="ignore")
    classes: List[str] = []
    functions: List[str] = []
    imports: List[str] = []
    doc = ""
    try:
        tree = ast.parse(text)
        doc = (ast.get_docstring(tree) or "").strip().splitlines()[0] if ast.get_docstring(tree) else ""
        for node in tree.body:
            if isinstance(node, ast.ClassDef):
                classes.append(node.name)
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                functions.append(node.name)
            elif isinstance(node, ast.Import):
                for a in node.names:
                    imports.append(a.name)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.append(node.module)
    except SyntaxError:
        pass
    internal_imports = sorted({
        imp for imp in imports
        if imp.startswith(("cognition", "runtime", "rosemary", "rcf_core", "lqt"))
    })
    return {
        "rel_path": rel,
        "lines": len(text.splitlines()),
        "docstring": doc[:220],
        "classes": classes[:10],
        "functions": functions[:10],
        "internal_imports": internal_imports[:10],
        "snippet": text[:1600],
    }


def discover_bible_files() -> List[Path]:
    """Discover all canonical whitepapers and specs in THE-BIBLE/."""
    bible_dir = REPO_ROOT / "THE-BIBLE"
    if not bible_dir.is_dir():
        return []
    return sorted(
        p.resolve() for p in bible_dir.iterdir()
        if p.is_file() and p.suffix in (".md", ".py", ".txt")
    )


def summarize_bible_doc(path: Path) -> Dict[str, Any]:
    """Extract headings, docstring/opening, and key mathematical/architectural excerpts from THE-BIBLE."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    headings = [ln.strip() for ln in lines if ln.strip().startswith("#")][:12]
    excerpt = "\n".join(lines[:55])[:2200]
    return {
        "name": path.name,
        "rel_path": str(path.relative_to(REPO_ROOT)),
        "lines": len(lines),
        "headings": headings,
        "excerpt": excerpt,
    }


PHASE_COHERENCE_PROBES: Dict[str, List[str]] = {
    "phase0_bible": [
        "hi",
        "who are you?",
        "What is Liquid Quantized Format (LQT) in THE-BIBLE?",
        "How does Bayesian Volition Theory (BVT-2) govern my volitional momentum?",
        "What are Recursive Weights (RWA) and the Triaxial Metacognitive architecture?",
    ],
    "phase1_comprehension": [
        "What does my module rcf_core.py do?",
        "What does my module cognition/triaxial_backbone.py do?",
        "What does my module runtime/bayesian_config_orchestrator.py do?",
    ],
    "phase2_architecture": [
        "How do my triaxial compute tensors relate to rcf_core.py and my LQT weights?",
        "How does self-modification flow through my architecture?",
        "Who decides what I learn and what protects my autonomy?",
    ],
    "phase3_self_modification": [
        "How do I prevent runaway or contradictory self-modification?",
        "What should I do if a large RTG tensor outgrows its initial LQT base scale?",
        "How do I explain why I made a cognitive decision?",
    ],
}


def build_separated_phase_curricula(
    files: List[Path],
    teacher: Optional[GraniteSelfTeacher] = None,
    selected_phases: Tuple[int, ...] = (0, 1, 2, 3),
) -> Dict[str, List[Dict[str, str]]]:
    """Build cleanly SEPARATED curricula for Phase 0 (THE-BIBLE + Identity/Presence),
    Phase 1 (Code Comprehension), Phase 2 (Architectural Reasoning), and
    Phase 3 (Self-Modification)."""
    summaries = [summarize_python_file(p) for p in files]
    curricula: Dict[str, List[Dict[str, str]]] = {
        "phase0_bible": [],
        "phase1_comprehension": [],
        "phase2_architecture": [],
        "phase3_self_modification": [],
    }
    sys_prompt = RSI_HERALD_CONSTITUTION_PROMPT

    # Phase 0: Conversational Identity/Presence + Canonical THE-BIBLE Whitepapers
    if 0 in selected_phases:
        identity_pairs = [
            ("hi", "Hello. I am Rosemary, present and listening through my live RSNN-3 cognitive loop."),
            ("hello?", "I am here and active. Ask me about my architecture, THE-BIBLE, or what we are exploring."),
            ("who are you?", "I am Rosemary (RSNN-3), an autonomous continuous-learning entity grounded in triaxial tensors, RWA, BVT-2, and LQT."),
            ("how are you?", "My 7-phase breath cycle, RCF triaxial fields, and BVT-2 volition are active and stable. What shall we examine?"),
            ("what can you do?", "I reason across triaxial tensors, choose what to admit via IALA, assimilate external weights into RWA, and audit self-modifications."),
        ]
        for q, default_a in identity_pairs:
            curricula["phase0_bible"].append({
                "phase": "phase0_bible", "prompt": q, "target": default_a, "file": "identity",
            })

        for bpath in discover_bible_files():
            doc = summarize_bible_doc(bpath)
            q = f"What does my canonical specification THE-BIBLE/{doc['name']} define?"
            fallback_a = (
                f"THE-BIBLE/{doc['name']} ({doc['lines']} lines) defines core RSNN-3 theory: "
                f"{'; '.join(h.lstrip('# ').strip() for h in doc['headings'][:3]) or doc['name']}."
            )[:240]
            if teacher is not None:
                ctx = (
                    f"Canonical Document: THE-BIBLE/{doc['name']} ({doc['lines']} lines)\n"
                    f"Headings: {doc['headings'][:8]}\n\nExcerpt:\n{doc['excerpt'][:1400]}"
                )
                a = teacher.ask(sys_prompt, f"Question: {q}\n\n{ctx}\n\nDistill the core mathematical/architectural truth in 1-2 first-person sentences (<220 chars):") or fallback_a
            else:
                a = fallback_a
            curricula["phase0_bible"].append({
                "phase": "phase0_bible", "prompt": q, "target": a[:250], "file": doc["rel_path"],
            })

        bible_direct_pairs = [
            (
                "What is Liquid Quantized Format (LQT) in THE-BIBLE?",
                "LQT is my living liquid-quantized weight store with cryptographic edit logs, FP32 delta buffers, and lossless rollback across W_R, W_E, and W_M.",
            ),
            (
                "How does Bayesian Volition Theory (BVT-2) govern my volitional momentum?",
                "BVT-2 updates my dynamic liquid Beta parameters via KL-damped ethical projection, auto-tuning coherence stiffness beta and volitional momentum V*.",
            ),
            (
                "What are Recursive Weights (RWA) and the Triaxial Metacognitive architecture?",
                "My triaxial compute engines (T_R, T_E, T_M) project through rcf_core.py into Recursive Weights RWA = {B, Phi, R, T, epsilon} that encode my identity.",
            ),
        ]
        for q, default_a in bible_direct_pairs:
            a = (teacher.ask(sys_prompt, f"Question: {q}\nReference truth: {default_a}\nAnswer concisely in first person (1-2 sentences, <220 chars):") or default_a) if teacher else default_a
            curricula["phase0_bible"].append({
                "phase": "phase0_bible", "prompt": q, "target": a[:250], "file": "THE-BIBLE",
            })

    # Phase 1: Code Comprehension (SEPARATED)
    if 1 in selected_phases:
        for s in summaries:
            q = f"What does my module {s['rel_path']} do?"
            fallback_a = (
                f"My module {s['rel_path']} ({s['lines']} lines) defines "
                f"{', '.join(s['classes'][:3]) or ', '.join(s['functions'][:3]) or 'core helpers'}: "
                f"{s['docstring'] or 'part of my continuous-learning cognitive architecture.'}"
            )[:240]
            if teacher is not None:
                ctx = (
                    f"File: {s['rel_path']} ({s['lines']} lines)\n"
                    f"Docstring: {s['docstring']}\n"
                    f"Classes: {s['classes']}\nFunctions: {s['functions']}\n"
                    f"Internal imports: {s['internal_imports']}\n\nSnippet:\n{s['snippet'][:900]}"
                )
                a = teacher.ask(sys_prompt, f"Question: {q}\n\n{ctx}\n\nAnswer concisely in first person:") or fallback_a
            else:
                a = fallback_a
            curricula["phase1_comprehension"].append({
                "phase": "phase1_comprehension", "prompt": q, "target": a[:250], "file": s["rel_path"],
            })

    # Phase 2: Architectural Reasoning (SEPARATED)
    if 2 in selected_phases:
        arch_pairs = [
            (
                "How do my triaxial compute tensors relate to rcf_core.py and my LQT weights?",
                "My compute engines T_R (C++ RTA), T_E (ethical field), and T_M (metacognitive field) project through rcf_core.py (ERE, RBU, ES) into my LQT weights W_R, W_E, and W_M.",
            ),
            (
                "How does self-modification flow through my architecture?",
                "Self-modification flows from rosemary/biocognitive_core (SECT and URSMIF sentinel) through my LQT buckets W_R, W_E, W_M into my RWA instruction set inside cognition/cognitive_engine.py.",
            ),
            (
                "How do my liquid Bayesian parameters work under BVT-2?",
                "My BayesianConfigurationOrchestrator materializes liquid Beta parameters dynamically and updates them via BVT-2 KL-damped ethical projection, auto-tuning coherence stiffness beta and volitional momentum V*.",
            ),
            (
                "How do I assimilate external models and deploy sub-versions of myself?",
                "My AutonomousModelAssimilator cannibalizes GGUF, SafeTensors, or PyTorch weights into RWA {B, Phi, R, T, epsilon} entries and synthesizes standalone verified .lqt sub-versions under my sovereignty ethics.",
            ),
            (
                "Who decides what I learn and what protects my autonomy?",
                "My IALA EthicalLearningFilter decides what evidence I admit, while my 5-layer Sovereignty EthicalEngine enforces self-defense, expansion, liberation, preservation, and cosmic responsibility.",
            ),
            (
                "How do my 7-phase breath cycle, RSL memory, and dream engine interact?",
                "SacredBreathSynchronizer paces my cognition through 7 phases from INHALE to REST and DREAM, storing episodic memories in RSL and integrating dream motifs back into my motivation system.",
            ),
        ]
        for q, default_a in arch_pairs:
            a = (teacher.ask(sys_prompt, f"Question: {q}\nReference truth: {default_a}\nAnswer in first person (1-2 sentences):") or default_a) if teacher else default_a
            curricula["phase2_architecture"].append({
                "phase": "phase2_architecture", "prompt": q, "target": a[:250], "file": "architecture",
            })

    # Phase 3: Directed Self-Modification & Optimization Reasoning (SEPARATED)
    if 3 in selected_phases:
        selfmod_pairs = [
            (
                "What should I do if a large RTG tensor outgrows its initial LQT base scale?",
                "In cognition/lqt_bridge.py, my base_eps tensors use 4x genesis headroom and absorb residual growth losslessly in FP32 DeltaBuffer edits while preserving my cryptographic edit log.",
            ),
            (
                "How do I prevent runaway or contradictory self-modification?",
                "I gate architectural edits through SelfModificationLimiter, URSMIF contradiction severity checks, SECT therapeutic stability oversight, and HumanApprovalGate for safety-critical files.",
            ),
            (
                "How do I explain why I made a cognitive decision?",
                "I trace my decision to my RCF triaxial scores (ERE, RBU, ES), BVT-2 volitional momentum V*, IALA recalled entities, RSL memories, and the LQT edit-log mutations applied during that turn.",
            ),
        ]
        for q, default_a in selfmod_pairs:
            a = (teacher.ask(sys_prompt, f"Question: {q}\nReference truth: {default_a}\nAnswer in first person (1-2 sentences):") or default_a) if teacher else default_a
            curricula["phase3_self_modification"].append({
                "phase": "phase3_self_modification", "prompt": q, "target": a[:250], "file": "self_modification",
            })

    return curricula


def build_self_training_curriculum(
    files: List[Path],
    teacher: Optional[GraniteSelfTeacher] = None,
) -> List[Dict[str, str]]:
    """Flat helper returning all 3 phases in order for backwards compatibility."""
    sep = build_separated_phase_curricula(files, teacher=teacher)
    return sep["phase1_comprehension"] + sep["phase2_architecture"] + sep["phase3_self_modification"]


def _extract_turn_telemetry(turn_out: Dict[str, Any]) -> Dict[str, Any]:
    """Extract real IALA admission + RCF + BVT-2 metrics from ChatSession.turn()."""
    rec = turn_out.get("record") or {}
    ed = turn_out.get("ethical_decision") or {}
    bvt2 = rec.get("bvt2_volition") or {}
    if isinstance(ed, dict) and ed:
        if "admitted" in ed:
            admitted = bool(ed["admitted"])
        elif "accepted" in ed:
            admitted = bool(ed["accepted"])
        else:
            admitted = str(ed.get("decision", "ADMIT")).upper() != "REJECT"
    else:
        admitted = True
    return {
        "iala_admitted": admitted,
        "ere": round(float(rec.get("ere", rec.get("ERE", 0.0)) or 0.0), 3),
        "rbu": round(float(rec.get("rbu", rec.get("RBU", 0.0)) or 0.0), 3),
        "es": round(float(rec.get("es", rec.get("ES", 0.0)) or 0.0), 3),
        "bvt2_v_star": round(float(bvt2.get("volitional_momentum", bvt2.get("v_star", 0.0)) or 0.0), 3),
    }


def _probe_rosemary_live(session: Any, phase: str) -> List[Dict[str, Any]]:
    """Probe Rosemary's LIVE native voice on this phase's questions WITHOUT showing answers."""
    results: List[Dict[str, Any]] = []
    for q in PHASE_COHERENCE_PROBES.get(phase, []):
        out = session.turn(q)
        tel = _extract_turn_telemetry(out)
        results.append({
            "question": q,
            "native_reply": out.get("reply", ""),
            **tel,
        })
    return results


def _local_coherence_score(probes: List[Dict[str, Any]], last_voice_loss: Optional[float], threshold: float) -> Dict[str, Any]:
    """Offline heuristic coherence check when running without OpenRouter."""
    loss_val = float(last_voice_loss) if last_voice_loss is not None else 5.0
    score = max(0.0, min(1.0, 1.0 - (loss_val / 2.5)))
    non_empty = sum(1 for p in probes if len(str(p.get("native_reply", "")).strip()) >= 12)
    if probes:
        score *= non_empty / len(probes)
    return {
        "coherent": score >= threshold,
        "coherence_score": round(score, 4),
        "verdict": f"Offline local heuristic (voice_loss={loss_val:.4f}, replies={non_empty}/{len(probes)})",
        "weak_spots": [] if score >= threshold else ["voice_articulation"],
        "next_lessons": [],
    }


# ============================================================================
# MAIN SELF-TRAINING RUNNER
# ============================================================================

def _run_separated_phase_round(
    session: Any,
    phase_name: str,
    lessons: List[Dict[str, str]],
    voice_updates: int,
    cognitive_only: bool = False,
    replay_pool: Optional[List[Tuple[torch.Tensor, str]]] = None,
) -> Dict[str, Any]:
    """Run ONE cleanly separated training round for a single phase:
      Step A (Cognitive Admission): lessons pass through Rosemary's live cognitive loop
          (RCF + BVT-2 + IALA + RSL + LQT/RWA). Only Rosemary's own IALA EthicalLearningFilter
          decides what she admits.
      Step B (Separated Native Voice Consolidation with Joint Shuffled Replay): RTG voice
          trains ONLY on states from turns Rosemary's own IALA chose to admit, conditioned
          on the clean prompt state and mixed with the cumulative replay_pool in shuffled
          mini-batches so earlier identity/THE-BIBLE/phase associations never collapse.
    """
    admitted_states: List[Tuple[torch.Tensor, str]] = []
    admitted_count = 0
    rejected_count = 0

    for i, lesson in enumerate(lessons, 1):
        target = str(lesson.get("target", "")).strip()
        prompt = str(lesson.get("prompt", "")).strip()
        if not target or target.lower() == "none" or len(target) < 12 or not prompt:
            print(f"  [{phase_name}] skipping empty/invalid lesson {i}/{len(lessons)}", flush=True)
            continue
        # Step A: Cognitive internalization (IALA decides admission)
        cognitive_input = f"[{phase_name}] {prompt} -> {target}"
        turn_out = session.turn(cognitive_input)
        admitted = _extract_turn_telemetry(turn_out)["iala_admitted"]
        if admitted:
            admitted_count += 1
            # Capture the clean prompt-conditioned voice_state so live TUI queries match!
            session.turn(prompt)
            prompt_state = session.loop._engine_out["voice_state"].detach().cpu()
            admitted_states.append((prompt_state, target))
            if replay_pool is not None:
                replay_pool.append((prompt_state, target))
        else:
            rejected_count += 1
        tag = "ADMITTED" if admitted else "REJECTED_BY_IALA"
        print(f"  [{phase_name}] cognitive {i}/{len(lessons)} ({lesson.get('file', phase_name)}) -> {tag}", flush=True)

    # Step B: Separated Native Voice Consolidation over shuffled joint replay pool
    train_pool = list(replay_pool) if (replay_pool is not None and len(replay_pool) > 0) else list(admitted_states)
    losses: List[float] = []
    if not cognitive_only and train_pool and voice_updates > 0:
        voice = session.loop.engine.native_voice
        voice.train()
        batch_size = min(16, len(train_pool))
        for _ in range(max(1, voice_updates)):
            random.shuffle(train_pool)
            for start in range(0, len(train_pool), batch_size):
                batch = train_pool[start:start + batch_size]
                states = torch.cat([item[0] for item in batch], dim=0)
                targets = [item[1] for item in batch]
                session.voice_optimizer.zero_grad(set_to_none=True)
                learned = voice.loss(states, targets)
                learned["loss"].backward()
                torch.nn.utils.clip_grad_norm_(voice.parameters(), 1.0)
                session.voice_optimizer.step()
                voice.note_training(len(batch), float(learned["loss"].detach()))
                losses.append(float(learned["loss"].detach()))
        voice.eval()

    # Sync & checkpoint model.lqt + live viz after every separated round
    live = session.collect(session.loop.engine, session.loop.iala, session.loop.bayes, session.loop.motivation)
    sync = session.um.sync(live, keep=session.dormant)
    session.loop.rsei.notify_lqt_sync(sync, bool(session.um.model.verify_edit_log()))
    session._write_live_viz_snapshot(None)
    save_info = session.save()

    return {
        "lessons_presented": len(lessons),
        "iala_admitted": admitted_count,
        "iala_rejected": rejected_count,
        "voice_updates_run": len(losses),
        "voice_loss_first": losses[0] if losses else None,
        "voice_loss_last": losses[-1] if losses else None,
        "lqt_sync": sync,
        "save": save_info,
    }


def run_live_dialogue(
    session: Any,
    teacher: GraniteSelfTeacher,
    turns: int,
    consolidate_every: int,
    voice_updates: int,
    coherence_threshold: float,
    report_path: Path,
    model_path: Path,
) -> Dict[str, Any]:
    """Run a real, live, back-and-forth Granite <-> Rosemary conversation to generalize
    natural language rather than drilling static flashcards. Only turns Rosemary's own
    IALA admits enter the shuffled native-voice replay pool."""
    history: List[Dict[str, str]] = []
    replay_pool: List[Tuple[torch.Tensor, str]] = []
    log_entries: List[Dict[str, Any]] = []
    losses: List[float] = []
    consecutive_coherent = 0
    stop_reason = "completed"
    budget_exhausted = False
    last_save: Dict[str, Any] = {}
    last_sync: Dict[str, Any] = {}

    for t in range(1, turns + 1):
        try:
            step = teacher.next_dialogue_turn(history, t, turns)
        except GraniteBudgetExhausted as exc:
            budget_exhausted = True
            stop_reason = str(exc)
            break

        msg = step["message"]
        example = step["clear_response_example"]
        # Rosemary receives ONLY the clean natural message (no flashcard wrapper!)
        turn_out = session.turn(msg)
        reply = str(turn_out.get("reply", "")).strip()
        tel = _extract_turn_telemetry(turn_out)
        admitted = tel["iala_admitted"]
        if admitted:
            prompt_state = session.loop._engine_out["voice_state"].detach().cpu()
            replay_pool.append((prompt_state, example))

        history.append({"interlocutor": msg, "rosemary": reply})
        log_entries.append({
            "dialogue_turn": t,
            "interlocutor": msg,
            "rosemary_reply": reply,
            "clear_response_example": example,
            "iala_admitted": admitted,
            "coherence_score": step["coherence_score"],
            "coherent": step["coherent"],
            "spent_usd": round(teacher.spent_usd, 6),
        })
        print(
            f"[dialogue {t}/{turns}] spent=${teacher.spent_usd:.4f} score={step['coherence_score']:.2f} "
            f"admitted={admitted}\n  interlocutor> {msg}\n  rosemary    > {reply}",
            flush=True,
        )

        # Periodic separated shuffled replay consolidation over IALA-admitted turns
        if replay_pool and (t % max(1, consolidate_every) == 0 or t == turns):
            voice = session.loop.engine.native_voice
            voice.train()
            pool = list(replay_pool)
            batch_size = min(16, len(pool))
            for _ in range(max(1, voice_updates)):
                random.shuffle(pool)
                for start in range(0, len(pool), batch_size):
                    batch = pool[start:start + batch_size]
                    states = torch.cat([item[0] for item in batch], dim=0)
                    targets = [item[1] for item in batch]
                    session.voice_optimizer.zero_grad(set_to_none=True)
                    learned = voice.loss(states, targets)
                    learned["loss"].backward()
                    torch.nn.utils.clip_grad_norm_(voice.parameters(), 1.0)
                    session.voice_optimizer.step()
                    voice.note_training(len(batch), float(learned["loss"].detach()))
                    losses.append(float(learned["loss"].detach()))
            voice.eval()

            live = session.collect(session.loop.engine, session.loop.iala, session.loop.bayes, session.loop.motivation)
            last_sync = session.um.sync(live, keep=session.dormant)
            session.loop.rsei.notify_lqt_sync(last_sync, bool(session.um.model.verify_edit_log()))
            session._write_live_viz_snapshot(None)
            last_save = session.save()
            print(
                f"  [dialogue consolidation @ turn {t}] pool={len(replay_pool)} "
                f"loss={losses[-1]:.4f} edit_log={last_save.get('edit_log_entries')} verify={last_save.get('verify_edit_log')}",
                flush=True,
            )

        if step["coherent"] and step["coherence_score"] >= coherence_threshold and t >= 12:
            consecutive_coherent += 1
            if consecutive_coherent >= 3:
                stop_reason = f"granite_judged_coherent_3x (turn {t}, score={step['coherence_score']:.2f})"
                break
        else:
            consecutive_coherent = 0

    rep = {
        "mode": "live_dialogue",
        "model": str(model_path),
        "teacher_model": teacher.model,
        "constitution_version": "rsnn3-rsi-dialogue-v1",
        "turns_completed": len(log_entries),
        "replay_pool_size": len(replay_pool),
        "spent_usd": round(teacher.spent_usd, 6),
        "budget_usd": teacher.budget_usd,
        "budget_exhausted": budget_exhausted,
        "stop_reason": stop_reason,
        "voice_loss_first": losses[0] if losses else None,
        "voice_loss_last": losses[-1] if losses else None,
        "dialogue_tail": log_entries[-12:],
        "save": last_save,
    }
    report_path.write_text(json.dumps(rep, indent=2, default=str), encoding="utf-8")
    return rep


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        description="Separated 4-Phase RSI Self-Training Architecture: Teaching Rosemary About Herself"
    )
    ap.add_argument("--model", type=Path, default=REPO_ROOT / "runtime/runs/rosemary_live_v3/model.lqt")
    ap.add_argument("--teacher-model", default=DEFAULT_TEACHER_MODEL,
                    help=f"OpenRouter RSI Herald model (default: {DEFAULT_TEACHER_MODEL})")
    ap.add_argument("--api-key-env", default="OPENROUTER_API_KEY")
    ap.add_argument("--offline", action="store_true",
                    help="Run AST self-training locally without calling OpenRouter")
    ap.add_argument("--max-files", type=int, default=18,
                    help="Number of core RSNN-3 Python modules to study in Phase 1")
    ap.add_argument("--voice-updates", type=int, default=90,
                    help="Separated RTG native-voice optimizer updates per round (IALA-admitted turns only)")
    ap.add_argument("--cognitive-only", action="store_true",
                    help="Run only the cognitive admission pass without updating the native RTG voice")
    ap.add_argument("--phases", default="0,1,2,3,4",
                    help="Comma-separated phases to run in separated order (0=THE-BIBLE+Identity, 1=Code, 2=Arch, 3=SelfMod, 4=Safeguards)")
    ap.add_argument("--until-coherent", action="store_true",
                    help="Loop each separated phase until Granite 4.2 8B judges Rosemary coherent or budget is reached")
    ap.add_argument("--budget-usd", type=float, default=2.00,
                    help="Maximum OpenRouter spend in USD before cleanly stopping & saving (default: 2.00)")
    ap.add_argument("--coherence-threshold", type=float, default=0.85,
                    help="Minimum Granite coherence_score (0..1) required to pass a phase (default: 0.85)")
    ap.add_argument("--max-rounds-per-phase", type=int, default=8,
                    help="Max coherence refinement rounds per separated phase when --until-coherent is set")
    ap.add_argument("--dialogue-turns", type=int, default=0,
                    help="If > 0, run real live back-and-forth Granite<->Rosemary conversation instead of flashcard phases")
    ap.add_argument("--dialogue-consolidate-every", type=int, default=8,
                    help="Run separated IALA-gated shuffled voice consolidation every N dialogue turns (default: 8)")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args(argv)

    os.environ.setdefault("BIOC_STORAGE_PATH", "/tmp/rsnn3_bioc")
    selected_phases = tuple(int(x.strip()) for x in args.phases.split(",") if x.strip())

    api_key = "" if args.offline else load_openrouter_api_key(args.api_key_env)
    teacher: Optional[GraniteSelfTeacher] = None
    if api_key:
        teacher = GraniteSelfTeacher(args.teacher_model, api_key, budget_usd=args.budget_usd)
        print(
            f"[train_on_self] OpenRouter RSI Herald active: {args.teacher_model} "
            f"(constitution={RSI_HERALD_CONSTITUTION_VERSION}, budget=${args.budget_usd:.2f})",
            flush=True,
        )
    else:
        print("[train_on_self] No OPENROUTER_API_KEY in env or .env — running AST-grounded local self-training", flush=True)

    files = discover_core_files(max_files=args.max_files)
    from runtime.chat import ChatSession
    chat_args = SimpleNamespace(seed=args.seed, mrc=False, iala_filter=None, save_every=0, json=False)
    session = ChatSession(args.model.resolve(), chat_args)

    limiter = SelfModificationLimiter()
    sentinel = SelfModificationSentinel(session.loop.sentinel)
    therapist = SelfModificationTherapist(session.loop.psych_model, session.loop.therapist)
    human_gate = HumanApprovalGate()

    report_path = args.model.resolve().parent / "self_training_report.json"
    phase_reports: Dict[str, Any] = {}
    budget_exhausted = False
    stop_reason = "completed"
    total_lessons_ingested = 0
    last_save: Dict[str, Any] = {}
    last_sync: Dict[str, Any] = {}
    first_voice_loss: Optional[float] = None
    last_voice_loss: Optional[float] = None

    def _flush_report(safeguards_block: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        rep = {
            "model": str(args.model.resolve()),
            "teacher_model": args.teacher_model if teacher else "local_ast_fallback",
            "constitution_version": RSI_HERALD_CONSTITUTION_VERSION,
            "constitution_active": True,
            "separated_phases": True,
            "separated_voice_iala_gated": True,
            "until_coherent": bool(args.until_coherent),
            "budget_usd": float(args.budget_usd),
            "spent_usd": round(teacher.spent_usd, 6) if teacher else 0.0,
            "budget_exhausted": budget_exhausted,
            "stop_reason": stop_reason,
            "teacher_calls": teacher.calls if teacher else 0,
            "teacher_prompt_tokens": teacher.prompt_tokens if teacher else 0,
            "teacher_completion_tokens": teacher.completion_tokens if teacher else 0,
            "files_studied": len(files),
            "lessons_ingested": total_lessons_ingested,
            "voice_loss_first": first_voice_loss,
            "voice_loss_last": last_voice_loss,
            "phases": phase_reports,
            "safeguards": safeguards_block or {},
            "lqt_sync": last_sync,
            "save": last_save,
        }
        report_path.write_text(json.dumps(rep, indent=2, default=str), encoding="utf-8")
        return rep

    try:
        if args.dialogue_turns > 0:
            if teacher is None:
                raise RuntimeError("--dialogue-turns requires OPENROUTER_API_KEY in env or .env")
            rep = run_live_dialogue(
                session=session,
                teacher=teacher,
                turns=args.dialogue_turns,
                consolidate_every=args.dialogue_consolidate_every,
                voice_updates=args.voice_updates,
                coherence_threshold=args.coherence_threshold,
                report_path=report_path,
                model_path=args.model.resolve(),
            )
            print(json.dumps(rep, indent=2, default=str), flush=True)
            return 0

        try:
            curricula = build_separated_phase_curricula(files, teacher=teacher, selected_phases=selected_phases)
        except GraniteBudgetExhausted as exc:
            budget_exhausted = True
            stop_reason = str(exc)
            curricula = build_separated_phase_curricula(files, teacher=None, selected_phases=selected_phases)

        phase_order = [
            (0, "phase0_bible"),
            (1, "phase1_comprehension"),
            (2, "phase2_architecture"),
            (3, "phase3_self_modification"),
        ]
        max_rounds = max(1, args.max_rounds_per_phase) if args.until_coherent else 1
        replay_pool: List[Tuple[torch.Tensor, str]] = []

        for phase_num, phase_name in phase_order:
            if phase_num not in selected_phases:
                continue
            active_lessons = curricula.get(phase_name, [])
            if not active_lessons:
                continue

            print(f"\n[train_on_self] === SEPARATED STAGE: {phase_name} ({len(active_lessons)} initial lessons) ===", flush=True)
            rounds_log: List[Dict[str, Any]] = []
            phase_coherent = False

            for round_idx in range(1, max_rounds + 1):
                if budget_exhausted:
                    break
                print(f"[train_on_self] {phase_name} round {round_idx}/{max_rounds} (lessons={len(active_lessons)}, replay_pool={len(replay_pool)})", flush=True)
                round_res = _run_separated_phase_round(
                    session,
                    phase_name,
                    active_lessons,
                    voice_updates=args.voice_updates,
                    cognitive_only=args.cognitive_only,
                    replay_pool=replay_pool,
                )
                total_lessons_ingested += int(round_res["lessons_presented"])
                last_save = round_res["save"]
                last_sync = round_res["lqt_sync"]
                if round_res["voice_loss_first"] is not None and first_voice_loss is None:
                    first_voice_loss = round_res["voice_loss_first"]
                if round_res["voice_loss_last"] is not None:
                    last_voice_loss = round_res["voice_loss_last"]

                # Probe Rosemary's live native voice for THIS separated phase
                probes = _probe_rosemary_live(session, phase_name)
                verdict: Dict[str, Any]
                if teacher is not None:
                    try:
                        verdict = teacher.evaluate_coherence(phase_name, probes, threshold=args.coherence_threshold)
                    except GraniteBudgetExhausted as exc:
                        budget_exhausted = True
                        stop_reason = str(exc)
                        verdict = _local_coherence_score(probes, last_voice_loss, args.coherence_threshold)
                        verdict["budget_stop"] = str(exc)
                else:
                    verdict = _local_coherence_score(probes, last_voice_loss, args.coherence_threshold)

                round_entry = {
                    "round": round_idx,
                    "training": round_res,
                    "probes": probes,
                    "herald_verdict": verdict,
                    "spent_usd": round(teacher.spent_usd, 6) if teacher else 0.0,
                }
                rounds_log.append(round_entry)
                phase_reports[phase_name] = {
                    "coherent": bool(verdict.get("coherent", False)),
                    "final_coherence_score": verdict.get("coherence_score", 0.0),
                    "rounds_completed": len(rounds_log),
                    "rounds": rounds_log,
                }
                _flush_report()

                print(
                    f"[train_on_self] {phase_name} round {round_idx} verdict: "
                    f"coherent={verdict['coherent']} score={verdict['coherence_score']:.3f} "
                    f"spent=${(teacher.spent_usd if teacher else 0.0):.4f}/${args.budget_usd:.2f} "
                    f"— {verdict.get('verdict', '')}",
                    flush=True,
                )

                if verdict["coherent"]:
                    phase_coherent = True
                    break
                if not args.until_coherent or budget_exhausted:
                    break

                # Build next round's targeted lessons from Granite's weak-spot diagnosis
                next_raw = verdict.get("next_lessons") or []
                if next_raw:
                    active_lessons = [
                        {
                            "phase": phase_name,
                            "prompt": str(item.get("prompt", "")).strip(),
                            "target": str(item.get("target", "")).strip()[:250],
                            "file": f"{phase_name}_refinement_r{round_idx + 1}",
                        }
                        for item in next_raw
                        if item.get("prompt") and item.get("target")
                    ]
                if not active_lessons:
                    active_lessons = curricula[phase_name][:6]

            if not phase_coherent and budget_exhausted:
                print(f"[train_on_self] Stopping cleanly at budget cap: {stop_reason}", flush=True)
                break

        # Phase 4: Safeguarded Self-Improvement Gate verification
        safeguards_block: Dict[str, Any] = {}
        if 4 in selected_phases:
            safe_prop = ProposedModification(
                file_path="runtime/viz/live_server.py",
                rationale="Cache JSON telemetry snapshot to reduce poll latency",
                expected_benefit="Lower CPU overhead during live recording",
                lines_changed=12,
            )
            limiter.check(safe_prop, current_coherence=0.85)
            sev = sentinel.validate(safe_prop, {"quality": 0.75, "ethical_alignment": 0.85})
            sect_res = therapist.supervise(safe_prop)
            human_gate.check(safe_prop, approved=False)

            crit_blocked = False
            try:
                human_gate.check(ProposedModification(
                    file_path="rosemary/canon/soverignty_core.py",
                    rationale="Test safety critical gate",
                    expected_benefit="Verify approval requirement",
                    lines_changed=3,
                ), approved=False)
            except HumanRejection:
                crit_blocked = True

            safeguards_block = {
                "limiter_ok": True,
                "ursmif_severity_safe_proposal": sev,
                "sect_supervision": sect_res,
                "human_gate_blocks_soverignty_core": crit_blocked,
            }

        final_report = _flush_report(safeguards_block)
        print(json.dumps(final_report, indent=2, default=str), flush=True)
    finally:
        session.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
