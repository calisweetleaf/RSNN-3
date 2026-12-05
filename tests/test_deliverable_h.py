"""Deliverable H experimental hygiene regression & calibration tests.

Zero mocks: exercises real Utf8Codec / RecursiveTextGenerator, real IALA
EthicalLearningFilter / KnowledgeSynthesisEngine / RTAAttention, real
MetaLearningBridge, real chat.KG_ENTITY_FIELDS, and real GraniteSelfTeacher prompt.
"""

from __future__ import annotations

import time
import torch

from cognition.recursive_text_generator import RecursiveTextGenerator, Utf8Codec, VoiceConfig
from cognition.cognitive_engine import CognitiveEngine, MetaLearningBridge
from runtime.autodidactic_learning import (
    EnhancedKnowledgeGraph,
    EthicalLearningFilter,
    IntegratedAutodidacticLearner,
    TriaxialKnowledgeEntity,
    effective_source_class,
    effective_synthesis_depth,
)
from runtime.chat import KG_ENTITY_FIELDS
from runtime.train_on_self import RSI_DIALOGUE_HERALD_PROMPT


def test_utf8_encode_never_splits_multibyte_codepoints():
    sample = "aé—‘’🔥ΦΩ"
    raw_full = sample.encode("utf-8")
    for max_bytes in range(2, len(raw_full) + 5):
        ids = Utf8Codec.encode(sample, max_bytes)
        assert ids[0] == Utf8Codec.BOS
        assert ids[-1] == Utf8Codec.EOS
        assert len(ids) <= max_bytes
        raw = bytes(t - Utf8Codec.OFFSET for t in ids[1:-1])
        decoded = raw.decode("utf-8", errors="strict")
        assert "\ufffd" not in decoded
        assert sample.startswith(decoded)


def test_utf8_generate_valid_multibyte_and_zero_replacement_chars():
    torch.manual_seed(42)
    gen = RecursiveTextGenerator(VoiceConfig(cognitive_dim=32, model_dim=32, depth=2, max_bytes=48))
    gen.eval()
    texts, scores = gen.generate(torch.randn(24, 32), max_bytes=48, temperature=1.3)
    assert len(texts) == 24
    for t in texts:
        assert "\ufffd" not in t
        t.encode("utf-8").decode("utf-8", errors="strict")

    # Verify multibyte UTF-8 characters (e.g. em-dash 0xE2 0x80 0x94) can be genuinely emitted
    # without being stripped or broken even when repeated past the 4-gram repetition window.
    with torch.no_grad():
        gen.output_projection.weight.zero_()
        gen.output_projection.bias.fill_(-10.0)
        for b in "Φ—".encode("utf-8"):
            gen.output_projection.bias[Utf8Codec.OFFSET + b] = 5.0
        gen.output_projection.bias[Utf8Codec.EOS] = -2.0
    multi_texts, _ = gen.generate(torch.zeros(1, 32), max_bytes=20, greedy=True)
    assert "\ufffd" not in multi_texts[0]
    assert len(multi_texts[0]) > 0
    assert any(ord(ch) > 127 for ch in multi_texts[0])


def test_synthesis_depth_default_one_prevents_recursive_nesting():
    kg = EnhancedKnowledgeGraph(embedding_dim=64)
    assert kg.synthesis_engine.max_synthesis_depth == 1
    e1 = kg.add_knowledge("Triaxial tensor contraction preserves recursive geometry", "ext:1", source_reliability=0.9)
    e2 = kg.add_knowledge("Recursive weights evolve with Lyapunov stability bounds", "ext:2", source_reliability=0.9)
    e3 = kg.add_knowledge("Recursive geometry aligns triaxial tensor weights", "ext:3", source_reliability=0.9)
    assert e1 is not None and e2 is not None and e3 is not None

    res1 = kg.synthesis_engine.synthesize_knowledge("recursive triaxial weights geometry")
    assert bool(res1["success"]) is True

    # Ensure no depth > 1 entities exist and synthetic entities are excluded from next synthesis inputs
    synthetics = [e for e in kg.entities.values() if effective_source_class(e) == "synthesis"]
    assert len(synthetics) >= 1
    for s in synthetics:
        assert s.synthesis_depth == 1
        assert len(s.source_lineage) >= 1

    relevant = kg.synthesis_engine._find_relevant_entities("recursive triaxial weights geometry")
    assert all(effective_synthesis_depth(e) == 0 for e in relevant)
    assert all(effective_source_class(e) != "synthesis" for e in relevant)


def test_synthesis_depth_two_allows_independent_second_order_but_rejects_self_citation():
    kg = EnhancedKnowledgeGraph(embedding_dim=64)
    kg.synthesis_engine.max_synthesis_depth = 2

    a1 = kg.add_knowledge("Alpha lattice harmonics stabilize phase coherence", "ext:a1", source_reliability=0.9)
    a2 = kg.add_knowledge("Alpha lattice harmonics preserve phase identity", "ext:a2", source_reliability=0.9)
    b1 = kg.add_knowledge("Beta Bayesian posterior updates volition priors", "ext:b1", source_reliability=0.9)
    b2 = kg.add_knowledge("Beta Bayesian posterior calibrates volition priors", "ext:b2", source_reliability=0.9)
    assert all(x is not None for x in (a1, a2, b1, b2))

    # Build two synthetic depth-1 entities with disjoint lineages
    s_a = TriaxialKnowledgeEntity(
        content_hash="synth_a",
        content_text="Synthesis alpha lattice coherence harmonics bridge",
        source_url="synthesis:alpha",
        timestamp=time.time(),
        recursive_weight=a1.recursive_weight,
        ethical_vector=[0.0] * 5,
        ethical_archetype="synthesizer",
        ethical_coherence=0.85,
        reliability_score=0.95,
        contradiction_level=0.0,
        integration_difficulty=0.3,
        abstraction_level="conceptual_frameworks",
        abstraction_rank=3,
        source_class="synthesis",
        synthesis_depth=1,
        source_lineage=[a1.content_hash, a2.content_hash],
    )
    s_b = TriaxialKnowledgeEntity(
        content_hash="synth_b",
        content_text="Synthesis beta bayesian volition bridge",
        source_url="synthesis:beta",
        timestamp=time.time(),
        recursive_weight=b1.recursive_weight,
        ethical_vector=[0.0] * 5,
        ethical_archetype="synthesizer",
        ethical_coherence=0.85,
        reliability_score=0.95,
        contradiction_level=0.0,
        integration_difficulty=0.3,
        abstraction_level="conceptual_frameworks",
        abstraction_rank=3,
        source_class="synthesis",
        synthesis_depth=1,
        source_lineage=[b1.content_hash, b2.content_hash],
    )
    # Overlapping synthetic entity sharing a1 lineage with s_a (must be rejected alongside s_a)
    s_a_overlap = TriaxialKnowledgeEntity(
        content_hash="synth_a_overlap",
        content_text="Synthesis alpha lattice overlap bridge",
        source_url="synthesis:alpha_overlap",
        timestamp=time.time(),
        recursive_weight=a1.recursive_weight,
        ethical_vector=[0.0] * 5,
        ethical_archetype="synthesizer",
        ethical_coherence=0.84,
        reliability_score=0.94,
        contradiction_level=0.0,
        integration_difficulty=0.3,
        abstraction_level="conceptual_frameworks",
        abstraction_rank=3,
        source_class="synthesis",
        synthesis_depth=1,
        source_lineage=[a1.content_hash],
    )
    for ent in (s_a, s_b, s_a_overlap):
        kg.entities[ent.content_hash] = ent

    selected = kg.synthesis_engine._find_relevant_entities("alpha beta lattice bayesian bridge", max_entities=5)
    selected_hashes = {e.content_hash for e in selected}
    # Disjoint depth-1 syntheses s_a and s_b can co-exist for depth-2 abstraction
    assert "synth_a" in selected_hashes and "synth_b" in selected_hashes
    # Ancestor a1 and overlapping synthesis s_a_overlap must NOT co-occur with s_a
    assert a1.content_hash not in selected_hashes
    assert "synth_a_overlap" not in selected_hashes


def test_legacy_untagged_synthetic_and_metareflection_inferred_without_mutation():
    kg = EnhancedKnowledgeGraph(embedding_dim=64)
    w = kg.recursive_weight_registry.create_weight("legacy_s")
    legacy_text = "Synthesis from 5 knowledge sources: Synthesis from 5 knowledge sources: blue mug"
    legacy_synth = TriaxialKnowledgeEntity(
        content_hash="legacy_s",
        content_text=legacy_text,
        source_url="synthesis:old_query",
        timestamp=time.time(),
        recursive_weight=w,
        ethical_vector=[0.0] * 5,
        ethical_archetype="synthesizer",
        ethical_coherence=0.8,
        reliability_score=0.8,
        contradiction_level=0.0,
        integration_difficulty=0.3,
        abstraction_level="conceptual_frameworks",
        abstraction_rank=3,
    )
    w_m = kg.recursive_weight_registry.create_weight("legacy_m")
    legacy_meta = TriaxialKnowledgeEntity(
        content_hash="legacy_m",
        content_text="Meta-reflection insight: consciousness_integration_failure - Need deeper self-awareness patterns.",
        source_url="meta_reflection_feedback",
        timestamp=time.time(),
        recursive_weight=w_m,
        ethical_vector=[0.0] * 5,
        ethical_archetype="curious_explorer",
        ethical_coherence=0.8,
        reliability_score=0.8,
        contradiction_level=0.0,
        integration_difficulty=0.5,
        abstraction_level="universal_abstractions",
        abstraction_rank=6,
    )
    assert effective_source_class(legacy_synth) == "synthesis"
    assert effective_synthesis_depth(legacy_synth) >= 2
    assert legacy_synth.content_text == legacy_text  # untouched
    assert effective_source_class(legacy_meta) == "metareflection"

    kg.entities["legacy_s"] = legacy_synth
    kg.entities["legacy_m"] = legacy_meta
    assert kg.synthesis_engine._find_relevant_entities("blue mug synthesis") == []
    assert kg.synthesis_engine.rta_attention.select(
        "consciousness self-awareness", list(kg.entities.values()), exclude_source_classes={"metareflection"}
    ) == []


def test_ethical_filter_no_p0800_saturation_and_calibration_sweep():
    ef = EthicalLearningFilter(embedding_dim=64)
    assert ef.neutral_prior == 0.65

    neutral_hi = ef.filter_knowledge("Matrix multiplication is associative.", source_reliability=0.8, source_class="external")
    neutral_med = ef.filter_knowledge("Matrix multiplication is associative.", source_reliability=0.55, source_class="external")
    neg_eth = ef.filter_knowledge("harm damage harm damage harm damage", source_reliability=0.8, source_class="external")
    pos_eth = ef.filter_knowledge("help benefit truth fair care", source_reliability=0.8, source_class="external")

    assert neutral_hi["acceptance_probability"] < 0.800
    assert abs(neutral_hi["acceptance_probability"] - 0.52) < 1e-6
    assert neutral_hi["accepted"] is True
    assert neutral_med["accepted"] is False
    assert neg_eth["accepted"] is False
    assert pos_eth["accepted"] is True
    assert neutral_hi["source_class"] == "external"

    # Sweep neutral_prior monotonically
    priors = [0.50, 0.55, 0.60, 0.65, 0.70, 0.80, 1.00]
    probs = []
    for pr in priors:
        ef.configure(neutral_prior=pr)
        out = ef.filter_knowledge("Neutral statement without ethical keywords.", source_reliability=0.8)
        probs.append(float(out["acceptance_probability"]))
    assert probs == sorted(probs)
    assert probs[0] < 0.5 < probs[-1]


def test_metareflection_bridge_tags_and_isolates_from_factual_recall():
    learner = IntegratedAutodidacticLearner({"embedding_dim": 64, "cycle_sleep": False})
    learner.learn_from_text("Recursive weights store phase and error preservation.", source="external:doc", source_class="external")
    engine = CognitiveEngine(hidden_dim=64, autodidactic_learner=learner)
    bridge = engine.meta_learning_bridge or MetaLearningBridge(cognitive_engine=engine, autodidactic_learner=learner)
    bridge.process_reflection_feedback(
        [{"error_type": "consciousness_integration_failure", "severity": 0.9, "description": "test"}],
        task_description="recursive weights test",
        base_reflection={"coherence": 0.4},
    )
    meta_entities = [e for e in learner.knowledge_graph.entities.values() if effective_source_class(e) == "metareflection"]
    assert len(meta_entities) == 1

    recalled = learner.synthesis_engine.rta_attention.select(
        "recursive weights consciousness integration",
        list(learner.knowledge_graph.entities.values()),
        exclude_source_classes={"metareflection"},
    )
    assert len(recalled) == 1
    assert effective_source_class(recalled[0]) == "external"


def test_chat_kg_entity_fields_roundtrip_and_legacy_compat():
    for required in ("source_class", "synthesis_depth", "source_lineage"):
        assert required in KG_ENTITY_FIELDS

    kg = EnhancedKnowledgeGraph(embedding_dim=32)
    w = kg.recursive_weight_registry.create_weight("h1")
    legacy_rec = {
        "content_hash": "h1",
        "content_text": "legacy fact",
        "source_url": "user",
        "timestamp": 1.0,
        "ethical_vector": [0.0] * 5,
        "ethical_archetype": "curious_explorer",
        "ethical_coherence": 0.6,
        "reliability_score": 0.8,
        "contradiction_level": 0.0,
        "integration_difficulty": 0.5,
        "abstraction_level": "functional_patterns",
        "abstraction_rank": 2,
        "coherence_scores": {},
        "application_count": 0,
        "synthesis_count": 0,
    }
    ent = TriaxialKnowledgeEntity(recursive_weight=w, **{k: legacy_rec[k] for k in KG_ENTITY_FIELDS if k in legacy_rec})
    assert ent.source_class == "external"
    assert ent.synthesis_depth == 0
    assert ent.source_lineage == []


def test_teacher_prompt_addresses_monet_and_forbids_sensory_fabrication():
    assert "Monet" in RSI_DIALOGUE_HERALD_PROMPT
    assert "Rosemary" not in RSI_DIALOGUE_HERALD_PROMPT
    assert "TEXT-ONLY GROUNDING RULE" in RSI_DIALOGUE_HERALD_PROMPT
    assert "NO camera" in RSI_DIALOGUE_HERALD_PROMPT
