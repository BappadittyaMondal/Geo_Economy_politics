"""Consolidated Primitive Tests for Queue Items 22, 23, and 24 (Dec 19–20, 2026)."""

from geo_engine.arbitration.chanakya_optics import ChanakyaOpticsEvaluator
from geo_engine.arbitration.competing_hypotheses import StatisticalManipulationSieve
from geo_engine.lenses.civilizational import CulturalGrayzoneSieve
from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.video.audio_stream import (
    AudioStreamConnector,
    AudioTranscript,
    DiscourseDecompositionEngine,
)
from geo_engine.video.transcript_engine import TranscriptSegment, VideoTranscriptEngine


def test_primitive1_all_regime_boundaries_oracle_proximity_stance_and_chronology():
    # BUG 23.1: 'iran' inside 'Kiran' and 'piranhas' must NOT trigger CLERICAL_THEOCRATIC
    r_kiran, _ = ChanakyaOpticsEvaluator.infer_cultural_framework_regime("Which Kiran attended the debate?")
    r_pir, _ = ChanakyaOpticsEvaluator.infer_cultural_framework_regime("He discussed ancient piranhas in the lecture.")
    r_iran, _ = ChanakyaOpticsEvaluator.infer_cultural_framework_regime("Iran IRGC maritime policy near Hormuz.")
    assert r_kiran == "WESTPHALIAN_ELECTORAL"
    assert r_pir == "WESTPHALIAN_ELECTORAL"
    assert r_iran == "CLERICAL_THEOCRATIC"

    # BUG 23.3: 'LLM' + 'gap' far apart must NOT trigger oracle hallucination; proximal $93T must!
    st_clean = StatisticalManipulationSieve.evaluate(
        "AI by itself, the LLM is impressive. " + ("policy reform text " * 40) + "There are institutional gaps to close."
    )
    st_fake = StatisticalManipulationSieve.evaluate("Claude predicted a $93 trillion global gap tomorrow.")
    assert st_clean.llm_macro_oracle_hallucination_detected is False
    assert st_fake.llm_macro_oracle_hallucination_detected is True

    # BUG 24.2b: Cautionary critique in CulturalGrayzoneSieve must NOT false-flag narrative laundering
    gz_warn = CulturalGrayzoneSieve.audit_cultural_grayzone(
        "We must caution against simplistic rhetoric about conversion or manusmriti without studying historical context."
    )
    assert gz_warn["scriptural_stratigraphy_violation"] is False
    assert gz_warn["sieve_status"] == "CLEAN_CIVILIZATIONAL_BASELINE"

    # BUG 23.3c: Consumer goods boycott != electoral voting boycott
    d_cons = DiscourseDecompositionEngine.decompose_discourse("Citizens asked about a boycott against Chinese goods.")
    assert d_cons.primary_agenda_type != "ELECTORAL_BOYCOTT_AND_DISCIPLINARY_PRESSURE"

    # BUG 24.2a: >500-yr Chandragupta Maurya shift without Hellenistic reconciliation
    ch_tx = AudioTranscript(
        media_id="CHRON242",
        language="en",
        upload_date="2026-12-20",
        full_text=("New analysis places Chandragupta Maurya in 1596 BCE across ancient Magadha chronologies. " * 6),
    )
    r_ch = AudioStreamConnector.audit_media_claims(ch_tx, reference_date="2026-12-20")
    assert "[CHRONOLOGY_REVISIONISM_UNRECONCILED]" in r_ch["media_integrity_flags"]


def test_primitive2_http429_metadata_hygiene_key_points_and_2014_benchmark():
    # BUG 22.1, 22.2, 22.3: Read-only hygiene runs BEFORE HTTP 429 fail-closed return
    tx_429 = AudioTranscript(
        media_id="T429Q22",
        language="en",
        upload_date="2026-12-19",
        is_degraded=True,
        rate_limited_429=True,
        caption_block_reason="HTTP_429_IP_BLOCKED",
        full_text="[HTTP_429_RATE_LIMITED]",
    )
    r_429 = AudioStreamConnector.audit_media_claims(
        tx_429,
        metadata_fallback={
            "title": "$49.6 Billion SUDDENLY Leaves India!",
            "description": (
                "* Shocking Title Draft One!\n"
                "* Shocking Title Draft Two!\n"
                "* Shocking Title Draft Three!\n\n"
                "Nov 2026 $49.63B merchandise trade deficit.\n"
                "Donate via SBI Account IFSC SBIN0001234. Not responsible for misinformation from guest statements."
            ),
        },
        reference_date="2026-12-20",
    )
    assert r_429["reality_percentage"] is None
    assert r_429["epistemic_classification"] == "UNVERIFIED_UNTRANSCRIBED"
    assert "[HTTP_429_IP_BLOCKED]" in r_429["media_integrity_flags"]
    assert "[AI_BRIEF_AB_TITLE_LEAK]" in r_429["media_integrity_flags"]
    assert "[CAPITAL_FLIGHT_DEFICIT_CONFLATION]" in r_429["media_integrity_flags"]
    assert "[DIRECT_DONATION_LIABILITY_SHIELD]" in r_429["media_integrity_flags"]
    assert "offshore_ai_slop_audit" in r_429

    # BUG 23.3b: Editorial Key Points bullets must NOT trigger AI brief leak
    kp = EvidenceSanitizer.detect_offshore_and_ai_slop_signals(
        "Policy talk on manufacturing.",
        description=(
            "Key Points:\n"
            "- India manufacturing incentives rose sharply in 2026\n"
            "- Logistics costs dropped below ten percent of GDP\n"
            "- Export corridors widened across Europe and West Asia"
        ),
    )
    assert kp["ai_brief_ab_title_leak_detected"] is False

    # BUG 24.3: Comparative '2014 के बाद' / '2014 से पहले' must NOT trigger recycled splice
    segs_2014 = [
        TranscriptSegment(text="In 2026 WHEF gathered leaders in Mumbai to review growth. " * 10, start=10.0, duration=60.0),
        TranscriptSegment(text="What changed 2014 के बाद and 2014 से पहले across ports and highways. " * 10, start=617.0, duration=60.0),
    ]
    r_2014 = AudioStreamConnector.audit_media_claims(
        AudioTranscript(media_id="F3J243", language="hi", upload_date="2026-12-19", segments=segs_2014, full_text=" ".join(s.text for s in segs_2014)),
        metadata_fallback={"title": "Fadnavis WHEF 2026"},
        reference_date="2026-12-20",
    )
    assert r_2014["mid_video_recycled_splice"] is False

    # BUG 23.4: Informational festival-date lag (Karwa Chauth Oct 29 vs Dec 16 upload)
    r_lag = AudioStreamConnector.audit_media_claims(
        AudioTranscript(media_id="LAG234", language="en", upload_date="2026-12-16", full_text=("Yesterday Karwa Chauth was celebrated before our conference keynote on manufacturing reforms. " * 6)),
        reference_date="2026-12-20",
    )
    assert "[DELAYED_EVENT_UPLOAD_LAG]" in r_lag["media_integrity_flags"]


def test_primitive3_steeper_loop_cap_and_regional_track_fallback():
    loop_txt = ("कीजिए जब इतना बड़ा सामूहिक सामर्थ्य हमारे सामने है और यूरोप भारत व्यापार बढ़ेगा। " * 8) * 4
    r_loop = AudioStreamConnector.audit_media_claims(
        AudioTranscript(media_id="LOOP241", language="hi", upload_date="2026-12-20", full_text=loop_txt),
        reference_date="2026-12-20",
    )
    assert r_loop["repetitive_loop_padding"] is True
    assert r_loop["repetitive_loop_ratio"] > 0.50
    assert r_loop["reality_percentage"] <= 48.0

    # BUG 24.4a: Low-density Marathi auto track (<250 chars/min over 10m) recommends hi/en fallback
    assert VideoTranscriptEngine.should_try_secondary_track("mr", "छोटा मजकूर " * 20, 600.0) == ["hi", "en"]
    assert VideoTranscriptEngine.should_try_secondary_track("mr", "सविस्तर चर्चा " * 300, 600.0) is None


def test_primitive4_darsana_exemption_and_english_cohort_slur_parity():
    # BUG 23.2: Advaita 'apparent manifestation' + 'Vedic' must NOT collapse as pseudoscience
    tx_ved = AudioTranscript(
        media_id="VED232",
        language="en",
        upload_date="2026-12-19",
        full_text=("In Advaita Vedanta, apparent manifestation (vivarta) is contrasted with orthodox Vedic schools. " * 6),
    )
    r_ved = AudioStreamConnector.audit_media_claims(tx_ved, reference_date="2026-12-20")
    assert "[PSEUDOSCIENCE_SYNTHETIC_HISTORY_PIVOT]" not in r_ved["media_integrity_flags"]

    # BUG 24.4b: Mohandas Pai exact 'Gen Z ... cockroaches' line must trigger dehumanization
    gz = EvidenceSanitizer.detect_abusive_vitriol("Gen Z has got a bad name because of some cockroaches.")
    assert gz["genocidal_dehumanization_detected"] is True
    assert gz["abusive_vitriol_density"] > 0.0
