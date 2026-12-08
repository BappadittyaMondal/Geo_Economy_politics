"""
Comprehensive Verification Suite for Queue Items 12–15 (Batches 215–218),
Multimodal TIER_0 Guardrails, 7 Behavioral-Psychological Integrations,
Non-Commutative QDT Decision Ordering, Devanagari Learning, and QueryParser/MCP Upgrades.
"""

from __future__ import annotations

import json
import sqlite3
import tempfile
from pathlib import Path

from geo_engine.arbitration.chanakya_optics import ChanakyaOpticsEvaluator
from geo_engine.arbitration.competing_hypotheses import StatisticalManipulationSieve
from geo_engine.arbitration.persona_narrator import PersonaNarrator
from geo_engine.arbitration.synthesizer import LaymanSynthesizer, SummitSynthesizer
from geo_engine.core.models import SummitEvent
from geo_engine.core.query_parser import QueryParser
from geo_engine.core.speaker_profiler import EpistemicSpeakerProfiler
from geo_engine.forecasting.calibration import ForecastingEngine, calculate_temporal_decay
from geo_engine.lenses.civilizational import (
    CulturalGrayzoneSieve,
    CulturalReligiousGrayzoneMicroSignalSieve,
)
from geo_engine.lenses.deep_tech import QDTWhistleblowerCognitiveStateSieve, QuantumInformationSieve
from geo_engine.mcp.server import GeoEngineMCPServer
from geo_engine.simulation.cascading_engine import CascadingSimulationEngine, SimulationShock
from geo_engine.simulation.game_theoretic import GameTheoreticEngine
from geo_engine.verification.learner import AutonomousLearner
from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.video.audio_stream import (
    AudioStreamConnector,
    AudioTranscript,
    DiscourseDecompositionEngine,
)
from geo_engine.video.telemetry_bridge import MultimodalMicroSignalBridge
from geo_engine.video.transcript_engine import TranscriptSegment


def test_queue12_to_15_sanitizer_and_grayzone_precision():
    """Queue 12.1, 12.4, 13.4, 14.4, 15.1: UPI footer, Hansard/school exemptions, annexation & genocidal vitriol."""
    # Q12.1: Google Pay UPI footer must not trigger synthetic visual contamination
    upi_txt = "Support via Google Pay UPI ID demo@okicici. आज की अच्छी पिक्चर और बजट चर्चा। " * 3
    assert EvidenceSanitizer.detect_synthetic_visual_disclosure(upi_txt)["synthetic_visual_contamination_detected"] is False
    # Genuine proximal Google image scraping still caught
    scraped = "यह एआई पिक्चर हमने Google से ली है और बिना प्रमाण पोस्ट की।"
    assert EvidenceSanitizer.detect_synthetic_visual_disclosure(scraped)["synthetic_visual_contamination_detected"] is True

    # Q13.4: 1960/1962 Lok Sabha Hansard & Sarawati Shishu Mandir exemptions
    hansard = "1960 की लोकसभा बहस (Lok Sabha Parliamentary Debate Hansard 1962) में नेहरू ने कहा था कि सीमा सुरक्षा सर्वोपरि है।"
    assert EvidenceSanitizer.check_quote_fabrication(hansard)["fabricated_quote_suspected"] is False
    assert EvidenceSanitizer.check_quote_fabrication("नेहरू ने लिखा था कि पूरा देश पागलखाने में बदल जाएगा।")["fabricated_quote_suspected"] is True

    school_res = CulturalGrayzoneSieve.audit_cultural_grayzone("सरस्वती शिशु मंदिर के छात्रों ने वार्षिक विज्ञान प्रदर्शनी में भाग लिया")
    assert school_res["lawfare_index"] == 0.0
    school_micro = CulturalReligiousGrayzoneMicroSignalSieve.evaluate_from_text("सरस्वती शिशु मंदिर में गणित प्रतियोगिता")
    baseline_micro = CulturalReligiousGrayzoneMicroSignalSieve.evaluate_from_text("विद्यालय में गणित प्रतियोगिता")
    assert school_micro["cultural_grayzone_risk"] == baseline_micro["cultural_grayzone_risk"]
    assert school_micro["cultural_grayzone_risk"] < 0.20

    # Q12.4: Memoir dampening vs irredentist annexation
    memoir = CulturalGrayzoneSieve.audit_cultural_grayzone("1992 जब मैं अधिकारी था तो शब्द का अर्थ अनुवाद स्मृति रूप में देखा")
    assert memoir["lawfare_index"] == 0.0
    annex = CulturalGrayzoneSieve.audit_cultural_grayzone("Cut corridor to Chittagong, Sylhet, Rangpur and declare unabsorbable कब्जा")
    assert annex["lawfare_index"] > 0.0

    # Q15.1: Genocidal & plural Hindi vitriol detected & blocks objective audit classification
    vit_txt = "30 करोड़ पाकिस्तानी को फांसी दे दो, सूअर कुत्ते गधे और गंदी कौम को पैदा ही ना होने दो, जूता मारना चाहिए।"
    vit = EvidenceSanitizer.detect_abusive_vitriol(vit_txt)
    assert vit["genocidal_dehumanization_detected"] is True
    assert vit["abusive_vitriol_density"] > 0.0
    decomp_vit = DiscourseDecompositionEngine.decompose_discourse(vit_txt + " Act 2026 budget 100 crore")
    assert decomp_vit.discourse_classification != "FORENSIC_OBJECTIVE_AUDIT"


def test_queue12_to_15_audio_stream_forensics_and_fail_closed():
    """Queue 12.2-12.3, 13.1-13.3, 14.2-14.4, 15.2-15.4 across AudioStreamConnector & DiscourseDecompositionEngine."""
    # Q12.2: 'system' must not trigger DEEP_TECH_NATIONALISM; drone/1977 memoir must not trigger STREET_MOBILIZATION
    memoir_ias = DiscourseDecompositionEngine.decompose_discourse(
        "The bureaucratic system in 1977 remembered when we worked on drone strike protocols and strikes against targets."
    )
    assert memoir_ias.dominant_ideology != "DEEP_TECH_NATIONALISM"
    assert memoir_ias.primary_agenda_type != "STREET_MOBILIZATION"

    # Q14.3 & 14.4: legal merits, 498A abuse, Shariah in Action citation
    legal_disc = DiscourseDecompositionEngine.decompose_discourse(
        "Supreme Court struck down the clause on final merits while warning against Section 498A abuse and citing Shariah in Action under constitutional safeguard."
    )
    assert legal_disc.primary_agenda_type != "STREET_MOBILIZATION"
    assert legal_disc.dominant_ideology != "TRADITIONALIST_MERITOCRACY"

    # Q12.3: LLM macro oracle hallucination & headline omission
    stat = StatisticalManipulationSieve.evaluate("Claude estimated a $93 trillion gap proving imminent market ruin without IMF data.")
    assert stat.llm_macro_oracle_hallucination_detected is True
    assert stat.is_statistical_manipulation_detected is True

    # Q13.1 & 15.4: Empty degraded transcript with fb_title only -> FAIL CLOSED UNVERIFIED_UNTRANSCRIBED
    empty_degraded = AudioTranscript(media_id="97b_hAiqXNY", is_degraded=True, full_text="", segments=[])
    unv = AudioStreamConnector.audit_media_claims(
        empty_degraded,
        metadata_fallback={"title": "Explosive Secret Revealed", "description": "Shocking breakdown"},
    )
    assert unv["epistemic_classification"] == "UNVERIFIED_UNTRANSCRIBED"
    assert unv["reality_percentage"] is None

    # Q13.2: Harish Salve Delimitation statutory explainer -> NOT collapsed to 6.7%
    salve_txt = (
        "Under the Constitution and Delimitation Act, the Supreme Court may examine fundamental rights and statutory "
        "safeguards on final merits, and can only strike down a statute if it violates Article 14 or basic structure. "
        "Section 9 and Election Commission procedure require formal statutory scrutiny rather than rhetoric."
    )
    salve_t = AudioTranscript(media_id="fZHADTRY94g", full_text=salve_txt, segments=[TranscriptSegment(text=salve_txt, start=0.0, duration=45.0)])
    salve_audit = AudioStreamConnector.audit_media_claims(salve_t)
    assert salve_audit["reality_percentage"] >= 60.0

    # Q13.3: New-Age hypnagogic frequency manifestation caught while 50Hz grid physics stays clean
    grift_txt = "Activate 21-day hypnagogic frequency manifestation and cymatics to bend your reality using ancient Nalanda vibes."
    grift_t = AudioTranscript(media_id="6MoQeJIZwC0", full_text=grift_txt, segments=[TranscriptSegment(text=grift_txt, start=0.0, duration=30.0)])
    grift_aud = AudioStreamConnector.audit_media_claims(grift_t)
    assert "[PSEUDOSCIENCE_SYNTHETIC_HISTORY_PIVOT]" in grift_aud["media_integrity_flags"]
    assert grift_aud["reality_percentage"] < 50.0

    physics_txt = "The Siachen 50Hz power grid frequency stabilizes radar electronics after a drone strike along the LAC defense corridor."
    phys_t = AudioTranscript(media_id="phys_grid_01", full_text=physics_txt, segments=[TranscriptSegment(text=physics_txt, start=0.0, duration=20.0)])
    phys_aud = AudioStreamConnector.audit_media_claims(phys_t)
    assert "[PSEUDOSCIENCE_SYNTHETIC_HISTORY_PIVOT]" not in phys_aud["media_integrity_flags"]

    # Q14.3, Q14.4, Q15.2: Clean delimitation + 2032 + Kali Yuga + metaphorical saffron must NOT collapse to 6.7% apocalyptic Malika!
    clean_2032_txt = (
        "2032 जुलाई के आसपास डी लिमिटेशन बिल और नेटफ्लिक्स चर्चा में है। Living in Kali Yuga still requires constitutional debate and red could have a saffron response. "
        "Section 82 Delimitation Act and 2026 Parliament census review determine institutional rules."
    )
    clean_2032_t = AudioTranscript(media_id="_RJYrhd06ro", full_text=clean_2032_txt, segments=[TranscriptSegment(text=clean_2032_txt, start=0.0, duration=40.0)])
    clean_2032_aud = AudioStreamConnector.audit_media_claims(clean_2032_t)
    assert clean_2032_aud["has_sartorial_claim"] is False
    assert clean_2032_aud["reality_percentage"] >= 50.0

    # Q14.2, Q15.3, Q15.4: Staleness mismatch, headline/description omission, affiliate COI & partial ASR caption drop
    tricky_txt = (
        "From 2018 to 2024 the policy trajectory showed clear economic milestones under the Act. "
        + "यह बजट और नीति समीक्षा का विस्तृत विश्लेषण है जिसमें संस्थागत सुधार पर ध्यान दिया गया है। " * 8
    )
    segs_drop = [TranscriptSegment(text=tricky_txt, start=0.0, duration=60.0), TranscriptSegment(text="closing segment", start=1500.0, duration=30.0)]
    tricky_t = AudioTranscript(media_id="coi_stale_asr", full_text=tricky_txt, segments=segs_drop, upload_date="2026-12-04")
    tricky_aud = AudioStreamConnector.audit_media_claims(
        tricky_t,
        metadata_fallback={
            "title": "END OF CRYPTO! Salman Khan & Thalapathy Vijay alert!",
            "description": "Egypt crisis special! Join https://delta.exchange/?code=Bbk for bonus.",
            "duration_seconds": 1800,
        },
        reference_date="2026-12-07",
    )
    assert "[SPOKEN_CONTENT_STALENESS_MISMATCH]" in tricky_aud["media_integrity_flags"]
    assert "[HEADLINE_ENTITY_OMISSION]" in tricky_aud["media_integrity_flags"]
    assert "[DESCRIPTION_ENTITY_OMISSION]" in tricky_aud["media_integrity_flags"]
    assert "[PROMOTIONAL_CONFLICT_OF_INTEREST]" in tricky_aud["media_integrity_flags"]
    assert "[PARTIAL_ASR_CAPTION_DROP]" in tricky_aud["media_integrity_flags"]
    assert tricky_aud["reality_percentage"] <= 48.0


def test_phase2_sai_deepak_telemetry_bridge_psych_and_quantum_qdt():
    """Queue 14.1, Telemetry TIER_0 guard, 3 behavioral clocks, reflexivity, QDT non-commutativity, bidirectional stress."""
    # Q14.1: J. Sai Deepak 5-pillar doctrine & blind spots
    prof = EpistemicSpeakerProfiler.get_profile("J. Sai Deepak")
    assert prof is not None
    fw_join = " ".join(prof.core_frameworks).lower()
    assert "sacred fractals" in fw_join and "rishi-over-raja" in fw_join and "migration law" in fw_join
    assert any("1998 s.k. sinha" in b.lower() for b in prof.primary_blind_spots)

    dummy_ev = SummitEvent(summit_name="BRICS 2026 Summit", year=2026)
    rep = SummitSynthesizer.synthesize_report(dummy_ev, fixture_mode=True)
    sai = PersonaNarrator.apply_persona(rep, "sai_deepak")
    assert "rishi-over-raja" in sai["executive_takeaway"].lower()
    assert "140 cr" in sai["executive_takeaway"].lower()

    # Gap #1: Empty MultimodalMicroSignalBridge fails closed to TIER_0
    obs_empty = MultimodalMicroSignalBridge.bridge_audio_and_vision_to_observation("Modi", "Xi")
    ev_empty = MultimodalMicroSignalBridge.evaluate_multimodal_summit("Empty Summit", [obs_empty], date="2026-12-08")
    assert ev_empty.primary_epistemic_tier.name == "TIER_0_INSUFFICIENT_EVIDENCE"
    assert ev_empty.hard_metrics["telemetry_present"] is False

    # Psych #1: 3 behavioral clocks (5d > 30d < 730d after 30d delta)
    w_fast = calculate_temporal_decay("2026-11-08", reference_date="2026-12-08", behavioral_timescale="FAST_AFFECTIVE")
    w_med = calculate_temporal_decay("2026-11-08", reference_date="2026-12-08", behavioral_timescale="MEDIUM_COLLECTIVE")
    w_slow = calculate_temporal_decay("2026-11-08", reference_date="2026-12-08", behavioral_timescale="SLOW_INSTITUTIONAL")
    assert w_fast < w_med < w_slow

    # Psych #7: BEHAVIORAL_CROWD / ELITE_DECISION Brier reference classes
    card = ForecastingEngine.build_calibrated_forecast_card(
        forecast_id="BEH-01",
        hypothesis="Border crowd rally mobilization remains peaceful",
        reference_class="BEHAVIORAL_CROWD",
        base_rate=None,
        point_p=0.72,
        interval_low=0.58,
        interval_high=0.84,
        resolution_date="2026-12-31",
        falsification_trigger="Turnout falls below 40% or violent clashes occur",
    )
    assert card.base_rate == 0.28
    brier_rep = ForecastingEngine.calculate_behavioral_reference_brier_breakdown([
        {**card.to_ledger_payload(), "actual_outcome": 1},
    ])
    assert brier_rep["BEHAVIORAL_CROWD"]["resolved_count"] == 1

    # Psych #3 & #4: cultural_framework_regime & media reflexivity dampening
    c_uncorr = ChanakyaOpticsEvaluator.evaluate(
        narrative_context="Iran Ayatollah threatens coercion sanctions and intimidation over Strait.",
        claims_count=1,
        independent_telemetry_present=False,
    )
    c_corr = ChanakyaOpticsEvaluator.evaluate(
        narrative_context="Iran Ayatollah threatens coercion sanctions and intimidation over Strait.",
        claims_count=1,
        independent_telemetry_present=True,
    )
    assert c_uncorr["cultural_framework_regime"] == "CLERICAL_THEOCRATIC"
    assert c_uncorr["media_reflexivity_attenuated"] is True
    assert c_uncorr["reflexivity_multiplier"] == 0.50
    assert c_uncorr["upadha_breakdown"]["BHAYOPADHA"] < c_corr["upadha_breakdown"]["BHAYOPADHA"]

    # Quantum QDT order non-commutativity
    nc = QuantumInformationSieve.calculate_non_commutative_projection_order(0.70, 0.55, 1.05, order="FIRST_THEN_SECOND")
    assert nc["non_commutative_order_delta"] > 0.0 and nc["operators_commute"] is False
    qdt_df = QDTWhistleblowerCognitiveStateSieve.evaluate(0.62, 0.42, 1.15, evaluation_order="DUTY_THEN_FEAR")
    qdt_fd = QDTWhistleblowerCognitiveStateSieve.evaluate(0.62, 0.42, 1.15, evaluation_order="FEAR_THEN_DUTY")
    assert qdt_df["qdt_disclosure_probability"] > qdt_fd["qdt_disclosure_probability"]
    # High-amplitude non-saturation guarantee: must not clip both to 1.0 when sin(theta) != 0
    qdt_hi_df = QDTWhistleblowerCognitiveStateSieve.evaluate(0.85, 0.70, 0.5, evaluation_order="DUTY_THEN_FEAR")
    qdt_hi_fd = QDTWhistleblowerCognitiveStateSieve.evaluate(0.85, 0.70, 0.5, evaluation_order="FEAR_THEN_DUTY")
    assert round(abs(qdt_hi_df["qdt_disclosure_probability"] - qdt_hi_fd["qdt_disclosure_probability"]), 4) == qdt_hi_df["non_commutative_order_delta"] > 0.0
    assert round(abs(nc["prob_first_then_second"] - nc["prob_second_then_first"]), 4) == nc["non_commutative_order_delta"] > 0.0

    # Psych #5 & #6: bidirectional macro_stress_context & single behavioral owner without mutating ACTOR_ROSTER
    base_india_tol = GameTheoreticEngine.ACTOR_ROSTER["India"].risk_tolerance
    gt = GameTheoreticEngine.simulate_interaction(
        initiator_name="USA",
        target_name="India",
        domain="petro_logistics",
        severity=0.75,
        action_description="Secondary oil tariff shock",
        macro_stress_context={"oil_shock": 0.8, "inflation_pct": 8.0, "sanctions_intensity": 0.6},
        behavioral_state=c_corr,
    )
    assert gt.target.risk_tolerance != base_india_tol
    assert GameTheoreticEngine.ACTOR_ROSTER["India"].risk_tolerance == base_india_tol
    assert gt.behavioral_feedback["canonical_behavioral_owner_consumed"] is True

    casc = CascadingSimulationEngine.simulate_shock(
        SimulationShock(shock_id="SHK-01", domain="petro_logistics", severity=0.80, description="Strait disruption"),
        behavioral_state=c_corr,
    )
    assert casc.behavioral_feedback["canonical_source_consumed"] is True
    assert casc.behavioral_feedback["induced_crowd_anxiety_delta"] > 0.0


def test_phase3_devanagari_learning_typo_parser_ledgers_and_mcp():
    """Devanagari AutonomousLearner, typo QueryParser, honest $0B country ledgers & non-echoed Track-1 facts."""
    # Devanagari tokenization & negation
    toks = AutonomousLearner._extract_content_tokens("संसद में संविधान संशोधन विधेयक और बजट नियम पारित हुआ।")
    assert "संसद" in toks and "संविधान" in toks and "विधेयक" in toks
    assert AutonomousLearner._has_contradiction_or_debunk(
        "यह दावा पूरी तरह झूठा और फर्जी है", "संसद में बजट पारित हुआ"
    ) is True

    # End-to-end auto_harmonize_quarantine on temporary SQLite DB with Devanagari anchor
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as td:
        dbp = Path(td) / "test_dev.db"
        learner = AutonomousLearner(db_path=str(dbp))
        conn = sqlite3.connect(dbp)
        try:
            conn.execute(
                "INSERT INTO events (event_id, date, title, actor, region, category, summary, civilizational_significance) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                ("EV-DEV-01", "2026-12-08", "संसद संविधान संशोधन", "India", "Domestic", "statutory", "संसद संविधान संशोधन विधेयक अधिनियम पारित हुआ", "सांविधानिक सुधार"),
            )
            conn.commit()
        finally:
            conn.close()
        learner.store.quarantine_candidate_claim(
            quarantine_id="Q-DEV-01",
            claim_id="CLM-DEV-01",
            raw_statement="संसद संविधान संशोधन विधेयक अधिनियम",
            proposition="संसद संविधान संशोधन विधेयक अधिनियम",
            domain="CIVILIZATIONAL",
            confidence=0.90,
        )
        hres = learner.auto_harmonize_quarantine(min_corroboration_count=3)
        assert "Q-DEV-01" in hres["promoted_ids"]

    # Typo-tolerant QueryParser + multi-role lens expansion
    q_typo = QueryParser.parse(
        "irenian precident touch a hindu spritual feet is it true? what think a economist,areligious,politician,historian,civilisition analyst?"
    )
    assert "Iran" in q_typo.target_countries
    assert "India" in q_typo.target_countries
    for expected_lens in ("geo_economist", "civilizational", "geopolitical", "history", "kinesics"):
        assert expected_lens in q_typo.prioritized_lenses

    q_all = QueryParser.parse("BRICS 2026 G-20 all member countries one by one all aspect analysis")
    assert len(q_all.target_countries) >= 24
    assert len(q_all.prioritized_lenses) >= 10

    # Zero static dollar fabrication in country_ledgers under fixture_mode=False & zero echoed prompt questions
    srv = GeoEngineMCPServer()
    res_dict = srv.handle_request({
        "jsonrpc": "2.0",
        "id": 999,
        "method": "tools/call",
        "params": {
            "name": "geo_query",
            "arguments": {"prompt": q_typo.raw_prompt, "fixture_mode": False},
        },
    })
    payload = res_dict["result"]
    txt_payload = payload["content"][0]["text"]
    data = json.loads(txt_payload)
    assert all(row["hard_cash_yield_usd"] == 0.0 for row in data["country_ledgers"])
    assert "multi_perspectives" in data and len(data["multi_perspectives"]) >= 4
    bullets = " ".join(data["layman_brief"]["track_1_citizen_brief"]["citizen_investor_bullets"])
    assert "irenian precident" not in bullets.lower()

    # ChanakyaOptics live 3-clock temporal decay + MCP geo_quantum_evaluation QDT order non-commutativity + batch None-safety
    ch_old_fast = ChanakyaOpticsEvaluator.evaluate(
        narrative_context="Aggressive threat and coercion sanctions leak.",
        claims_count=1,
        behavioral_timescale="FAST_AFFECTIVE",
        event_date="2026-10-01",
        reference_date="2026-12-08",
    )
    ch_old_slow = ChanakyaOpticsEvaluator.evaluate(
        narrative_context="Aggressive threat and coercion sanctions leak.",
        claims_count=1,
        behavioral_timescale="SLOW_INSTITUTIONAL",
        event_date="2026-10-01",
        reference_date="2026-12-08",
    )
    assert ch_old_fast["temporal_decay_weight"] < 0.01
    assert ch_old_slow["temporal_decay_weight"] > 0.90

    q_mcp = srv.handle_request({
        "jsonrpc": "2.0",
        "id": 1000,
        "method": "tools/call",
        "params": {
            "name": "geo_quantum_evaluation",
            "arguments": {"statement": "BRICS multi-vector autonomy", "evaluation_order": "FEAR_THEN_DUTY"},
        },
    })["result"]["content"][0]["text"]
    q_data = json.loads(q_mcp)
    assert q_data["qdt_order_non_commutativity"]["projection_operator_order"]["non_commutative_order_delta"] > 0.0

    batch_safe = AudioStreamConnector.audit_media_batch([
        AudioTranscript(media_id="empty_unv", is_degraded=True, full_text="", segments=[]),
        AudioTranscript(media_id="valid_01", full_text="RBI repo rate 6.00% sovereign policy brief.", segments=[TranscriptSegment(text="RBI repo rate 6.00%.", start=0.0, duration=15.0)]),
    ])
    assert batch_safe["total_targets"] == 2
    assert batch_safe["results"][0]["epistemic_classification"] == "UNVERIFIED_UNTRANSCRIBED"
