"""
Comprehensive DNA-level Regression Suite for Post-Batch-214 Upgrades (Queue Items 1–14, Erratum E1,
Runtime Synthesis Hygiene, Closed-Loop Memory Read-Back, and Layman Dual-Track / ForecastLedger).
"""

from __future__ import annotations

import json
import tempfile
from datetime import datetime
from pathlib import Path

from geo_engine.arbitration.competing_hypotheses import StatisticalManipulationSieve
from geo_engine.arbitration.persona_narrator import PersonaNarrator
from geo_engine.arbitration.synthesizer import LaymanSynthesizer, SummitSynthesizer
from geo_engine.visualization.markdown_exporter import MarkdownExporter
from geo_engine.core.models import SummitEvent, detect_forum_context
from geo_engine.core.query_parser import QueryParser
from geo_engine.core.temporal_guardrail import TemporalGuardrail
from geo_engine.forecasting.calibration import ForecastingEngine
from geo_engine.knowledge_bridge import build_geo_sectors_snapshot
from geo_engine.lenses.civilizational import (
    CulturalGrayzoneSieve,
    CulturalReligiousGrayzoneMicroSignalSieve,
)
from geo_engine.lenses.propaganda import PropagandaLens
from geo_engine.mcp.server import GeoEngineMCPServer
from geo_engine.storage.event_store import EventStore
from geo_engine.verification.claim_extractor import AtomicClaimExtractor
from geo_engine.verification.engine import FactVerificationEngine
from geo_engine.verification.models import VerificationVerdict
from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.verification.triangulator import EvidentiaryTriangulator
from geo_engine.video.audio_stream import AudioStreamConnector, AudioTranscript, DiscourseDecompositionEngine
from geo_engine.video.telemetry_bridge import MultimodalMicroSignalBridge
from geo_engine.video.transcript_engine import TranscriptSegment


def test_q1_bilingual_devanagari_bridge_vitriol_and_chanakya_variance():
    """Verify Queue Items 1, 4, 11, 12: Devanagari anchors, vitriol separation, bribery, and distinct ChanakyaOptics."""
    # Quote fabrication in Hindi without volume/page citation
    q_res = EvidenceSanitizer.check_quote_fabrication("नेहरू ने लिखा था कि पूरा देश पागलखाने में बदल जाएगा।")
    assert q_res["fabricated_quote_suspected"] is True

    # CulturalGrayzone bilingual matching + no false collision on 'Cockroach Janta Party'
    gz_hit = CulturalGrayzoneSieve.audit_cultural_grayzone("FCRA conversion NGOs, Swayambhu hill cross, and हरा कॉकरोच street veto")
    assert gz_hit["lawfare_index"] >= 0.40
    gz_clean = CulturalGrayzoneSieve.audit_cultural_grayzone("कॉकरोच जनता पार्टी ने चुनाव प्रचार किया")
    assert gz_clean["lawfare_index"] == 0.0

    gz_micro = CulturalReligiousGrayzoneMicroSignalSieve.evaluate_from_text("मंदिर मूर्ति विवाद, धर्मांतरण और हरा कॉकरोच दंगा")
    assert gz_micro["cultural_grayzone_risk"] > 0.30

    # Abusive vitriol + procedural substance decomposition + bribery normalization
    txt = (
        "राहुल गंदगी और दलाल पिद्दी डॉग जैसी भाषा के बीच, लोकसभा में 2018 का पार्रिकर पत्र, "
        "अनुच्छेद 368 संशोधन विधेयक और व्हिप नियम 2026 में लागू हुए। डीसी को थोड़ी सी रिश्वत देनी है।"
    )
    decomp = DiscourseDecompositionEngine.decompose_discourse(txt)
    assert decomp.abusive_vitriol_density > 0.0
    assert "2018" in decomp.identified_factual_anchors and "2026" in decomp.identified_factual_anchors
    assert len(decomp.substantive_claims_extracted_despite_vitriol) >= 1
    assert decomp.bribery_normalization_detected is True

    # Two distinct Hindi transcripts produce distinct ChanakyaOptics signatures (omission_ratio fix)
    t1 = AudioTranscript(
        media_id="vid_clean_1",
        full_text="संसद में 2026 का बजट अधिनियम, 132वां संशोधन और जीडीपी 7.5% वृद्धि दर्ज हुई।",
        segments=[TranscriptSegment(text="संसद में 2026 का बजट अधिनियम 132वां संशोधन", start=0.0, duration=10.0)],
    )
    t2 = AudioTranscript(
        media_id="vid_bribe_2",
        full_text="डीसी को थोड़ी सी रिश्वत देनी है और ब्लैकमेल धमकी से ठेका लो।",
        segments=[TranscriptSegment(text="डीसी को थोड़ी सी रिश्वत देनी है धमकी", start=0.0, duration=10.0)],
    )
    a1 = AudioStreamConnector.audit_media_claims(t1)
    a2 = AudioStreamConnector.audit_media_claims(t2)
    assert a1["bribery_normalization_detected"] is False
    assert a2["bribery_normalization_detected"] is True
    assert a1["chanakya_optics"]["upadha_integrity_score"] != a2["chanakya_optics"]["upadha_integrity_score"]


def test_q2_synthetic_visual_guard_and_fail_closed_429_disabled():
    """Verify Queue Items 2, 5, 10, 13: synthetic visual disclosure, fail-closed 429/disabled, word-boundary SIR/2032, &t=Xs."""
    vis = MultimodalMicroSignalBridge.audit_visual_provenance("वो तो मुझे लगता है AI पिक्चर है मैंने Google से ली")
    assert vis["synthetic_visual_contamination_detected"] is True
    assert vis["effective_reliability"] <= 0.25
    assert "[SYNTHETIC_VISUAL_CONTAMINATION_DETECTED]" in vis["flags"]

    # Word-boundary 'SIR' case sensitivity & Netflix Trinity 2032 non-apocalyptic routing
    tr_sir = AudioTranscript(
        media_id="LwhPLxcx_sir",
        full_text="Ankit Awasthi Sir explained the Netflix Trinity web series 2032 fictional naval scenario vs Quad reality.",
        segments=[TranscriptSegment(text="Ankit Awasthi Sir Netflix Trinity 2032 fictional scenario vs Quad.", start=0.0, duration=10.0)],
    )
    aud_sir = AudioStreamConnector.audit_media_claims(
        tr_sir,
        metadata_fallback={"title": "Metaverse Explainer", "description": "Copyright Disclaimer under Section 107 #ankitsircurrentaffairs"},
    )
    assert aud_sir["has_electoral_claim"] is False
    assert aud_sir["detected_hoaxes"] == []
    assert aud_sir["reality_percentage"] >= 65.0

    # Fail closed on blocked/disabled ID
    aud_429 = AudioStreamConnector.audit_media_claims(
        "00000000002",
        metadata_fallback={"title": "STRIKES BACK", "description": "#ankitsircurrentaffairs", "rate_limited_429": True},
    )
    assert aud_429["epistemic_classification_ascii"] == "UNVERIFIED_UNTRANSCRIBED"
    assert aud_429["reality_percentage"] is None
    assert aud_429["caption_block_reason"] == "HTTP_429_IP_BLOCKED"

    # Concatenated URL splitting + &t=3069s focus propagation
    urls = AudioStreamConnector.extract_media_urls(
        "https://www.youtube.com/watch?v=aqkDXOBTYWw&t=3069shttps://www.youtube.com/watch?v=lkWw5L3GY5c"
    )
    assert len(urls) == 2
    assert urls[0].endswith("&t=3069s")
    target = AudioStreamConnector.parse_media_target(urls[0])
    assert target["start_seconds"] == 3069.0

    # Archival age (>90 days) & Headline-Body Contradiction (Queue Item 8)
    tr_arch = AudioTranscript(
        media_id="JjV6f8XKZvw",
        full_text="वो वाइंड अप तो नहीं कर रहा है, चेज बैंक डूबने वाला नहीं है, ये सिर्फ safekeeping gold repatriation है।",
        segments=[TranscriptSegment(text="वो वाइंड अप तो नहीं कर रहा है safekeeping", start=3069.0, duration=10.0)],
        anchored_start_seconds=3069.0,
        anchored_focus_text="At 3069s clarified safekeeping repatriation",
        upload_date="2026-01-02",
    )
    aud_arch = AudioStreamConnector.audit_media_claims(
        tr_arch,
        metadata_fallback={"title": "450t GOLD seized | JP Morgan closing | CIA hacked"},
        reference_date="2026-12-06",
    )
    assert aud_arch["is_archival_stale"] is True and aud_arch["archival_age_days"] > 300
    assert aud_arch["headline_body_contradiction_detected"] is True
    assert "[TIMESTAMP_FOCUS @ 3069s]" in aud_arch["formatted_report"]


def test_q3_erratum_e1_statistical_and_macro_plausibility():
    """Verify Queue Items 3, 11, E1: 850 Constitutional ceiling valid, 17% fallacy caught, Saudi loan uncorroborated."""
    e1_valid = StatisticalManipulationSieve.evaluate(
        "132nd Amendment raises Constitutional cap from 550 to 850 (815 States plus 35 UTs), while 1.5x of 543 equals 815 active seats."
    )
    assert e1_valid.legitimate_statutory_ceiling_detected is True
    assert e1_valid.is_statistical_manipulation_detected is False

    fallacy_17 = StatisticalManipulationSieve.evaluate(
        "If seats expand by 50% and 33% go to women reservation, 17% extra open seats remain."
    )
    assert fallacy_17.base_rate_arithmetic_fallacy_detected is True

    fv = FactVerificationEngine()
    saudi_claim = AtomicClaimExtractor.extract_claims("Saudi Arabia asked India for an $8 billion emergency loan.")[0]
    ver = fv.verify_single_claim(saudi_claim)
    assert ver.verdict == VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT
    assert "TIER_2_MACRO_IMPLAUSIBILITY_UNCORROBORATED" in ver.identified_biases_or_fallacies


def test_q6_q7_q9_runtime_hygiene_and_q1_q2_isolation():
    """Verify Queue Items 6, 7, 9, multi-summit Q1, intra-year temporal split, and Q2 zero-leak hygiene."""
    snap = build_geo_sectors_snapshot()
    rbi = snap["regimes"]["RBI_DEC2026_TIGHTENING_CYCLE"]
    assert rbi["repo_rate_pct"] == 6.00 and rbi["sdf_pct"] == 5.75
    assert rbi["nri_oci_corp_bond_unrestricted"] is True

    ent = PropagandaLens.audit_entertainment_adversary_priming(
        "Netflix Trinity series under Title 32 CFR Part 238 swaps Russia for INS Guldar while erasing Quad in BRICS defense pact."
    )
    assert ent["entertainment_adversary_priming_detected"] is True

    # Queue Item 9 board rosters + dynamic reactivity
    rosters = PersonaNarrator.get_board_rosters()
    assert rosters["main_board_count"] == 12
    assert rosters["secondary_board_count"] == 12
    assert rosters["total_archetype_keys"] == 20
    ev_a = SummitEvent(summit_name="SemiCon Sovereign Node Alpha", year=2026, event_type="SUMMIT")
    ev_b = SummitEvent(summit_name="Strategic Bullion & Food Shield Beta", year=2026, event_type="SUMMIT")
    rep_a = SummitSynthesizer.synthesize_report(ev_a, fixture_mode=False)
    rep_b = SummitSynthesizer.synthesize_report(ev_b, fixture_mode=False)
    for k in ("ranganathan", "ankit_shah", "modi", "sai_deepak", "sadhguru", "sudhanshu_trivedi"):
        out_a = PersonaNarrator.apply_persona(rep_a, k)
        out_b = PersonaNarrator.apply_persona(rep_b, k)
        assert out_a["executive_takeaway"] != out_b["executive_takeaway"]

    # Q1 Multi-summit BRICS + G20 & intra-year temporal separation
    q1 = QueryParser.parse("Compare BRICS Sept 12-13 2026 and G-20 Dec 14-15 2026 all member countries")
    assert "G20 Summit" in q1.secondary_summits
    assert len(q1.target_countries) >= 25
    assert "Germany" in q1.target_countries and "Iran" in q1.target_countries
    m_past, _ = TemporalGuardrail.evaluate_event_mode(
        SummitEvent(summit_name="BRICS 2026", year=2026, focal_date="Sept 12-13"),
        reference_date=datetime(2026, 12, 6),
    )
    m_fut, _ = TemporalGuardrail.evaluate_event_mode(
        SummitEvent(summit_name="G20 2026", year=2026, focal_date="Dec 14-15"),
        reference_date=datetime(2026, 12, 6),
    )
    assert m_past.value == "empirical_historical"
    assert m_fut.value == "prospective_scenario"

    # Q2 MCP geo_query zero BRICS / China / Russia / Hormuz / Modi-Xi leak
    srv = GeoEngineMCPServer()
    resp = srv.handle_request({
        "jsonrpc": "2.0", "id": 88, "method": "tools/call",
        "params": {"name": "geo_query", "arguments": {
            "prompt": "Is it true an Iranian president touched a spiritual leader's feet in a viral photo?",
            "persona": "sudhanshu_trivedi",
        }},
    })
    raw = resp["result"]["content"][0]["text"].lower()
    for banned in ("brics", "unsc", "strait of hormuz", "china occupies", "china (president)", "russia (president)"):
        assert banned not in raw, f"Forbidden cross-context leak '{banned}' found in Q2 output"
    assert detect_forum_context(SummitEvent(summit_name="Iranian President Viral Clip", event_type="STRATEGIC_EVENT")) == "VERIFICATION"


def test_q14_closed_loop_learning_layman_dual_track_and_forecast_ledger():
    """Verify closed-loop promoted memory read-back, CalibratedForecastCard persistence, and LaymanSynthesizer.render_media_brief."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as td:
        dbp = str(Path(td) / "closed_loop.db")
        st = EventStore(db_path=dbp)
        try:
            st.quarantine_candidate_claim(
                quarantine_id="Q-SIACHEN-33KV",
                claim_id="CLM-SIACHEN-PWR",
                raw_statement="Army commissioned 33/11 kV power transmission line in Siachen glacier sector.",
                proposition="Army commissioned 33/11 kV power transmission line in Siachen glacier sector.",
                domain="KINETIC_DEFENSE",
                confidence=0.89,
            )
            st.promote_quarantined_claim("Q-SIACHEN-33KV", reviewer_notes="MoD December briefing verified")
            trig = EvidentiaryTriangulator(event_store=st)
            clm = AtomicClaimExtractor.extract_claims("Indian Army commissioned 33/11 kV transmission line at Siachen.")[0]
            sup, _, _ = trig.triangulate_claim(clm)
            assert any(e.evidence_id == "EVID-LEARNED-Q-SIACHEN-33KV" and e.is_primary_source is False for e in sup)

            card = ForecastingEngine.build_calibrated_forecast_card(
                forecast_id="FC-LEDGER-01",
                hypothesis="MHA FY27 Police Modernization budget crosses Rs 1.70 lakh crore",
                reference_class="UNION_SECURITY_CAPEX",
                base_rate=0.65,
                point_p=0.82,
                interval_low=0.70,
                interval_high=0.92,
                resolution_date="2027-02-01",
                falsification_trigger="Demand for Grants lists MHA Police allocation below Rs 1.70L Cr",
            )
            ForecastingEngine.register_forecast_card(st, card, event_name="MHA Budget 2027")
            active = st.get_forecast_ledger(status="ACTIVE")
            assert len(active) == 1 and active[0]["forecast_id"] == "FC-LEDGER-01"

            brief = LaymanSynthesizer.render_media_brief(
                {
                    "media_id": "1-AY7D26L_o",
                    "reality_percentage": 92.0,
                    "propaganda_percentage": 8.0,
                    "epistemic_classification_ascii": "PRAMANIKA",
                    "discourse_decomposition": {"substantive_claims_extracted_despite_vitriol": ["132nd Amendment 550->850 ceiling"]},
                    "media_integrity_flags": [],
                    "chanakya_optics": {"primary_upaya": "SAMA"},
                },
                event_title="Women Reservation & Delimitation Explainer",
                calibrated_forecasts=[card.model_dump()],
            )
            assert "track_1_citizen_brief" in brief and "track_2_forensic_summary" in brief
            assert len(brief["calibrated_forecasts"]) == 1
        finally:
            conn = getattr(st, "conn", None) or getattr(st, "_conn", None)
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass


def test_batch_audit_pipeline_kb_db_sync_and_export_surface():
    """Verify Queue Item 12 batch runner, Stylometry/Statistical/Priming wiring, SQLite KB >= 214, FC-214-A..E, and MCP/Markdown Track-1 surface."""
    t_math = AudioTranscript(
        media_id="vid_math_17",
        full_text="If total Lok Sabha seats increase 50% and 33% go to women quota, 17% extra open seats remain for general category.",
        segments=[TranscriptSegment(text="If seats expand 50% and 33% women quota leaves 17% extra open seats.", start=0.0, duration=10.0)],
    )
    t_ent = AudioTranscript(
        media_id="vid_netflix_trin",
        full_text="Netflix Trinity web series under Title 32 CFR Part 238 swaps Russia for INS Guldar erasing Quad in imagined BRICS pact.",
        segments=[TranscriptSegment(text="Netflix Trinity Title 32 CFR Part 238 swaps Russia for INS Guldar.", start=0.0, duration=10.0)],
    )
    t_vit = AudioTranscript(
        media_id="vid_bribe_vitriol",
        full_text="डीसी को थोड़ी सी रिश्वत देनी है। दलाल गंदगी पिद्दी डॉग जैसा हल्ला मचा है, पर 2026 अधिनियम लागू है।",
        segments=[TranscriptSegment(text="डीसी को थोड़ी सी रिश्वत देनी है 2026 अधिनियम।", start=0.0, duration=10.0)],
    )
    batch = AudioStreamConnector.audit_media_batch([t_math, t_ent, t_vit], fail_closed_on_zero_variance=True)
    assert batch["total_targets"] == 3
    assert batch["fact_verification_executed"] is True
    assert batch["chanakya_variance_passed"] is True
    assert batch["unique_chanakya_signatures"] >= 2
    assert "[STATISTICAL_MANIPULATION_DETECTED]" in batch["results"][0]["media_integrity_flags"]
    assert batch["results"][1]["entertainment_priming_audit"]["entertainment_adversary_priming_detected"] is True
    assert batch["results"][2]["creator_stylometry_audit"]["abuse_density"] > 0.0
    assert len(batch["layman_briefs"]) == 3

    # Live EventStore KB sync >= 214 + FC-214-A..E persisted cards
    live_store = EventStore()
    assert live_store.count_knowledge_discourses() >= 214
    fc_ids = {r.get("forecast_id") for r in live_store.get_forecast_ledger(status="ACTIVE")}
    for fid in ("FC-214-A", "FC-214-B", "FC-214-C", "FC-214-D", "FC-214-E"):
        assert fid in fc_ids

    # MCP + MarkdownExporter Track 1 & board_tier surface
    srv = GeoEngineMCPServer()
    resp = srv.handle_request({
        "jsonrpc": "2.0", "id": 188, "method": "tools/call",
        "params": {"name": "geo_query", "arguments": {"prompt": "G-20 2026 summit economic corridor audit", "persona": "sudhanshu_trivedi"}},
    })
    payload = json.loads(resp["result"]["content"][0]["text"])
    assert payload["board_tier"] == "MAIN_BOARD"
    assert payload["board_rosters"]["main_board_count"] == 12
    assert "track_1_citizen_brief" in (payload.get("layman_brief") or {})

    rep = SummitSynthesizer.synthesize_report(SummitEvent(summit_name="Track 1 Export Test", year=2026), fixture_mode=False)
    md = MarkdownExporter.generate_markdown(rep, persona="sudhanshu_trivedi")
    assert "## 9. Track 1: Plain-Language Citizen & Investor Brief" in md
    assert len(rep.strategic_resilience_matrix) == 264


def test_micro_audit_tensor_calibration_video429_and_quantum_rigor():
    """Verify ALEDT calibration <70% on flawed/archival clips, VideoSynthesizer 429 & ?t=Xs focus, and Quantum Born/entropy/HNDL consistency."""
    import math
    from unittest.mock import patch
    from geo_engine.lenses.deep_tech import (
        DeepTechLens,
        QuantumInformationSieve,
        QDTWhistleblowerCognitiveStateSieve,
    )
    from geo_engine.video.synthesizer import VideoSynthesizer
    from geo_engine.video.transcript_engine import TranscriptResult

    # 1. Statistical base-rate fallacy & archival scale-jump clips must not saturate at 100.0% PRAMANIKA
    t_math = AudioTranscript(
        media_id="1-AY7D26L_test",
        full_text="If Lok Sabha expands 50% and women quota takes 33%, only 17% open seats remain.",
        segments=[TranscriptSegment(text="50% minus 33% equals 17% open seats remain.", start=0.0, duration=12.0)],
    )
    a_math = AudioStreamConnector.audit_media_claims(t_math, reference_date="2026-12-06")
    assert "[STATISTICAL_MANIPULATION_DETECTED]" in a_math["media_integrity_flags"]
    assert a_math["reality_percentage"] < 70.0
    assert a_math["epistemic_classification_ascii"] != "PRAMANIKA"

    t_stale = AudioTranscript(
        media_id="aqk_stale_test",
        source_url="https://www.youtube.com/watch?v=aqkDXOBTYWw&t=3069s",
        full_text="4.5 lakh troops compared against 45,000 personnel for 406 units without primary census.",
        segments=[TranscriptSegment(text="4.5 lakh troops vs 45,000 for 406 units.", start=3069.0, duration=10.0)],
        anchored_start_seconds=3069,
        upload_date="20260714",
    )
    a_stale = AudioStreamConnector.audit_media_claims(
        t_stale,
        metadata_fallback={"upload_date": "20260714", "title": "Breaking shock video"},
        reference_date="2026-12-06",
    )
    assert "[ARCHIVAL_MEDIA_AGE_FLAG]" in a_stale["media_integrity_flags"]
    assert "[STATISTICAL_MANIPULATION_DETECTED]" in a_stale["media_integrity_flags"]
    assert a_stale["reality_percentage"] < 65.0

    # 2. VideoSynthesizer fail-closed on HTTP 429 + ?t=Xs anchor propagation
    mock_429 = TranscriptResult(
        video_id="ErHcGL9tMLY",
        is_simulated=True,
        rate_limited_429=True,
        caption_block_reason="HTTP_429_IP_BLOCKED",
        segments=[{"text": "Metadata fallback title only.", "start": 0.0, "duration": 5.0}],
        full_text="Metadata fallback title only.",
        fallback_mode="http_429_rate_limited",
    )
    with patch("geo_engine.video.synthesizer.VideoTranscriptEngine.fetch_transcript", return_value=mock_429):
        vr = VideoSynthesizer.synthesize_video_query(
            video_url="https://www.youtube.com/watch?v=ErHcGL9tMLY&t=120s",
            query="What was verified?",
        )
    assert vr.rate_limited_429 is True
    assert vr.anchored_start_seconds == 120
    assert "HTTP_429_RATE_LIMITED" in vr.synthesis_markdown
    assert "[DEGRADED / TIER_0 VIDEO GUARD]" in vr.rhetoric_vs_reality_check

    # 3. Quantum math invariants & corpus consistency
    q_sup = QuantumInformationSieve.calculate_geopolitical_superposition(
        c_west=0.50, c_eurasia=0.55, c_south=0.70, kinetic_escalation_score=0.25, collapse_threshold=0.75
    )
    prob_sum = sum(q_sup["probabilities"].values())
    assert abs(prob_sum - 1.0) <= 0.002
    assert 0.0 <= q_sup["alignment_entropy"] <= math.log2(3.0) + 1e-4
    assert q_sup["is_collapsed"] is False

    q_col = QuantumInformationSieve.calculate_geopolitical_superposition(
        c_west=0.50, c_eurasia=0.55, c_south=0.70, kinetic_escalation_score=0.90, collapse_threshold=0.75
    )
    assert q_col["is_collapsed"] is True
    assert q_col["superposition_status"] == "COLLAPSED_EIGENSTATE"
    assert "COLLAPSE" in q_col["operational_verdict"]

    obs_low = QuantumInformationSieve.calculate_channel_observer_disturbance(surveillance_queries_count=2, leak_severity_factor=0.3, lambda_rate=0.05)
    obs_high = QuantumInformationSieve.calculate_channel_observer_disturbance(surveillance_queries_count=40, leak_severity_factor=0.9, lambda_rate=0.05)
    assert 0.0 <= obs_low["measurement_disturbance"] < obs_high["measurement_disturbance"] <= 1.0
    assert obs_low["channel_integrity"] > obs_high["channel_integrity"]

    dt = DeepTechLens()
    ev_exposed = SummitEvent(
        summit_name="Quantum HNDL Threat",
        year=2026,
        communique_text="Foreign NSA/MSS harvest now decrypt later risk using Shor's algorithm against unmigrated RSA-2048 SCADA.",
    )
    res_exp = dt.evaluate(ev_exposed)
    assert res_exp.hard_metrics["pqc_tier"] == "CRITICAL_POST_QUANTUM_EXPOSURE"
    assert res_exp.hard_metrics["quantum_hndl_vulnerability_score"] >= 0.70

    ev_hard = SummitEvent(
        summit_name="Quantum Lattice Hardening",
        year=2026,
        communique_text="Sovereign banking completed ML-KEM and ML-DSA lattice migrated qkd active quantum hardened backbone.",
    )
    res_hard = dt.evaluate(ev_hard)
    assert res_hard.hard_metrics["pqc_tier"] == "RESILIENT_QUANTUM_HARDENED"
    assert res_hard.hard_metrics["quantum_hndl_vulnerability_score"] < 0.70

    qdt_pos = QDTWhistleblowerCognitiveStateSieve.evaluate(psi_duty=0.7, psi_fear=0.5, theta_retaliation_rad=0.2)
    qdt_neg = QDTWhistleblowerCognitiveStateSieve.evaluate(psi_duty=0.7, psi_fear=0.5, theta_retaliation_rad=2.8)
    assert qdt_pos["quantum_interference_term"] > 0.0
    assert qdt_neg["quantum_interference_term"] < 0.0
    assert qdt_pos["qdt_disclosure_probability"] > qdt_neg["qdt_disclosure_probability"]


def test_20_lens_prompt_awakening_24_board_voices_mcp_truth_and_quantum_tool():
    """Verify live prompt auto-awakens >=18/20 lenses, 24/24 board voices resolve natively, MCP defaults fixture_mode=False, and Quantum MCP reacts dynamically."""
    ev_base = SummitEvent(summit_name="Baseline Neutral Forum", year=2026, communique_text="")
    ev_rich = SummitEvent(
        summit_name="Baseline Neutral Forum",
        year=2026,
        communique_text=(
            "Urgent briefing: oil Hormuz tanker blockade, Shor's algorithm harvest now decrypt later, "
            "AI semiconductor bottleneck, border infiltration enclave, FCRA judicial activism, "
            "subsea fiber cable sabotage, food fertilizer famine, rare earth gallium ban, "
            "kinetic drone strike, satellite ASAT orbit, media propaganda psyop, RBI 6.00% tightening, ladakh siachen."
        ),
    )
    r_base = SummitSynthesizer.synthesize_report(ev_base, fixture_mode=False)
    r_rich = SummitSynthesizer.synthesize_report(ev_rich, fixture_mode=False)
    changed_lenses = [
        e1.lens_name for e1, e2 in zip(r_base.lens_evaluations, r_rich.lens_evaluations)
        if abs(e1.alignment_score - e2.alignment_score) > 1e-4 or e1.key_findings != e2.key_findings or e1.hard_metrics != e2.hard_metrics
    ]
    assert len(changed_lenses) >= 18

    # All 24 council voices (12 Main + 12 Secondary) avoid BASELINE_NEUTRAL fallback while preserving len(ARCHETYPES)==20
    assert len(PersonaNarrator.ARCHETYPES) == 20
    rosters = PersonaNarrator.get_board_rosters()
    for pkey in rosters["main_board_keys"] + rosters["secondary_board_keys"]:
        pout = PersonaNarrator.apply_persona(r_rich, pkey)
        assert pout["board_tier"] in ("MAIN_BOARD", "SECONDARY_BOARD")
        assert "Neutral Epistemic Audit" not in pout["executive_takeaway"]

    # MCP geo_query defaults to fixture_mode=False (no fabricated $90B BRICS pledges on live prompts) + surfaces secondary_summits & temporal_mode
    srv = GeoEngineMCPServer()
    q_live = srv.execute_tool("geo_query", {
        "prompt": "Evaluate 2026 BRICS expansion vs G-20 Summit macro corridor under RBI December 2026 repo rate",
        "persona": "ankit_shah",
    })
    assert "G20 Summit" in (q_live.get("secondary_summits") or [])
    assert q_live.get("temporal_mode") == "prospective_scenario"
    money_bullet = (q_live.get("layman_brief") or {}).get("track_1_citizen_brief", {}).get("citizen_investor_bullets", ["", ""])[1]
    assert "$90.0B" not in money_bullet

    # Quantum MCP tool reacts dynamically across statement scenarios
    q_exp = srv.execute_tool("geo_quantum_evaluation", {"statement": "Harvest now decrypt later Shor RSA-2048 leak surveillance India"})
    q_grd = srv.execute_tool("geo_quantum_evaluation", {"statement": "ML-KEM ML-DSA qkd active lattice migrated India"})
    assert q_exp["pqc_sovereignty"]["pqc_tier"] == "CRITICAL_POST_QUANTUM_EXPOSURE"
    assert q_grd["pqc_sovereignty"]["pqc_tier"] == "RESILIENT_QUANTUM_HARDENED"
    assert q_exp["hndl_vulnerability"]["quantum_hndl_vulnerability_score"] > q_grd["hndl_vulnerability"]["quantum_hndl_vulnerability_score"]
    assert q_exp["observer_disturbance"]["measurement_disturbance"] > q_grd["observer_disturbance"]["measurement_disturbance"]
