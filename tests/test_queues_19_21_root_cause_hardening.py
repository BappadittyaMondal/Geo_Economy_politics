"""Consolidated Regression Tests for Queues 19, 20, and 21 + Stylometry Closure.

Verifies root-cause fixes:
- Phase A: Token-boundary \\bpla\\b regime basis, singular/plural non-mobilization strikes,
  jurisprudence-scoped temple ideology, URL-line boilerplate stripping, career-history exemption.
- Phase B: Script-matched language inference (title + description), bilingual acronym/entity
  alias alignment, English spelled-number normalization, description #hashtag spam capture.
- Phase C: Fail-closed creator stylometry priors (preserving abuse_density schema),
  intra-video rolling-shingle loop padding, AI-narrated state-archive disclosure,
  inline additive trade-sum discrepancy audit.
- Phase D: English genocidal dehumanization parity, quoted-rebuttal vitriol clearing,
  domestic gunfire incitement, political slurs, rhetoric/funnel anomalies, and broadened
  female guest morphology matching.
"""

from geo_engine.arbitration.chanakya_optics import ChanakyaOpticsEvaluator
from geo_engine.arbitration.synthesizer import audit_cross_video_batch_integrity
from geo_engine.lenses.propaganda import CreatorChannelStylometryABDriftAndSponsorSelfCensorshipTensor
from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.video.audio_stream import (
    AudioStreamConnector,
    AudioTranscript,
    DiscourseDecompositionEngine,
)
from geo_engine.video.transcript_engine import VideoTranscriptEngine


def test_phase_a_regime_boundary_strike_temple_and_boilerplate():
    reg_in, _ = ChanakyaOpticsEvaluator.infer_cultural_framework_regime(
        "MODI: From the Platform to the World. A planned economic journey in India."
    )
    reg_cn, _ = ChanakyaOpticsEvaluator.infer_cultural_framework_regime(
        "The PLA conducted exercises near Taiwan under CCP Politburo orders."
    )
    assert reg_in == "WESTPHALIAN_ELECTORAL"
    assert reg_cn == "LENINIST_PARTY_STATE"

    d_strike = DiscourseDecompositionEngine.decompose_discourse(
        "We must strike a terror training camp across the border."
    )
    d_temple = DiscourseDecompositionEngine.decompose_discourse(
        "The Abu Dhabi BAPS temple opened peacefully."
    )
    d_juris = DiscourseDecompositionEngine.decompose_discourse(
        "The Places of Worship Act and HRCE temple litigation continue."
    )
    assert d_strike.primary_agenda_type != "STREET_MOBILIZATION"
    assert d_temple.dominant_ideology != "INDIC_DECOLONIAL_JURISPRUDENCE"
    assert d_juris.dominant_ideology == "INDIC_DECOLONIAL_JURISPRUDENCE"

    desc = (
        "EU FTA analysis.\n"
        "Previous Videos:\n"
        "https://youtu.be/abc123 - Sonam Wangchuk\n"
        "https://youtu.be/def456 - Operation Sindoor\n"
        "Actual note remains."
    )
    stripped = EvidenceSanitizer.strip_metadata_boilerplate(desc)
    assert "Sonam Wangchuk" not in stripped
    assert "Operation Sindoor" not in stripped
    assert "Actual note remains." in stripped

    # Personal autobiographical career timeline must not trip staleness mismatch
    career_tx = AudioTranscript(
        media_id="CAREER203",
        language="hi",
        upload_date="2026-12-18",
        full_text=("मैं 2004 से 2014 तक साउथ अफ्रीका में रहा और वहां काम किया। " * 14),
    )
    res_career = AudioStreamConnector.audit_media_claims(
        career_tx,
        metadata_fallback={"title": "Personal Memoir"},
        reference_date="2026-12-18",
    )
    assert "[SPOKEN_CONTENT_STALENESS_MISMATCH]" not in res_career["media_integrity_flags"]


def test_phase_b_script_inference_and_unified_tag_aligner():
    assert VideoTranscriptEngine.infer_preferred_languages(
        "India EU FTA Deal Explained", "CBAM tariffs and trade"
    ) == ["en", "hi"]
    assert VideoTranscriptEngine.infer_preferred_languages(
        "भारत यूरोपीय संघ समझौता", "आईएमईसी और कार्बन बॉर्डर"
    ) == ["hi", "en"]
    assert VideoTranscriptEngine.infer_preferred_languages(
        "ভারতের অর্থনীতি", "বাজেট ও মুদ্রাস্ফীতি"
    ) == ["bn", "en", "hi"]

    hi_tx = AudioTranscript(
        media_id="HINDI191",
        language="hi",
        upload_date="2026-12-16",
        full_text=(
            "भारत और ईयू ने मुक्त व्यापार समझौता किया, आईmक गलियारे पर चर्चा हुई, "
            "कार्बन बॉर्डर टैक्स, जीएसपी प्लस, वंडरलाइन और मोदी का एआई विजन। " * 5
        ),
    )
    r_hi = AudioStreamConnector.audit_media_claims(
        hi_tx,
        metadata_fallback={
            "title": "PM Modi #IMEC #FTA #AI",
            "tags": ["IMEC", "CBAM India", "Modi von der Leyen", "GSP plus"],
        },
        reference_date="2026-12-16",
    )
    assert not r_hi["seo_tag_stuffing_detected"]
    assert not r_hi["headline_metric_omission"]

    en_tx = AudioTranscript(
        media_id="EN212C",
        language="en",
        upload_date="2026-12-18",
        full_text=(
            "India aims for viksit bharat in twenty forty-seven. "
            "After the earthquake in Gujarat during two thousand and one, Modi met Carney and Meloni. " * 5
        ),
    )
    r_en = AudioStreamConnector.audit_media_claims(
        en_tx,
        metadata_fallback={
            "title": "Viksit Bharat",
            "tags": ["viksit bharat 2047", "gujarat earthquake 2001", "modi carney", "modi meloni"],
        },
        reference_date="2026-12-18",
    )
    assert not r_en["seo_tag_stuffing_detected"]

    spam_tx = AudioTranscript(
        media_id="SPAM202",
        language="hi",
        upload_date="2026-12-18",
        full_text=("आज हम घरेलू नीति और संसदीय बहस पर बात करेंगे जो सामान्य नागरिकों को प्रभावित करती है। " * 6),
    )
    r_spam = AudioStreamConnector.audit_media_claims(
        spam_tx,
        metadata_fallback={
            "title": "Parliament Debate",
            "tags": [],
            "description": "Full talk.\n#straitofhormuz #dhurandhar2 #flydubai #burjkhalifa #smitmacchaar #ballistic_missile",
        },
        reference_date="2026-12-18",
    )
    assert r_spam["seo_tag_stuffing_detected"]
    assert "[SEO_TAG_STUFFING]" in r_spam["media_integrity_flags"]


def test_phase_c_fail_closed_stylometry_loop_ai_bio_and_trade_sum():
    raw_def = CreatorChannelStylometryABDriftAndSponsorSelfCensorshipTensor.evaluate(
        abuse_density=0.0, telemetry_provided=False
    )
    assert raw_def["creator_stylometry_tier"] == "INSUFFICIENT_CHANNEL_TELEMETRY"
    assert raw_def["telemetry_coverage_status"] == "INSUFFICIENT_CHANNEL_TELEMETRY"
    assert "abuse_density" in raw_def

    loop_txt = ("कीजिए जब इतना बड़ा सामूहिक सामर्थ्य हमारे सामने है और यूरोप भारत व्यापार बढ़ेगा। " * 8) * 4
    r_loop = AudioStreamConnector.audit_media_claims(
        AudioTranscript(media_id="LOOP192", language="hi", upload_date="2026-12-16", full_text=loop_txt),
        reference_date="2026-12-16",
    )
    assert r_loop["repetitive_loop_padding"] is True
    assert "[REPETITIVE_LOOP_PADDING]" in r_loop["media_integrity_flags"]
    assert r_loop["creator_stylometry_audit"]["creator_stylometry_tier"] == "INSUFFICIENT_CHANNEL_TELEMETRY"

    ai_tx = AudioTranscript(
        media_id="AIDOC211",
        language="en",
        upload_date="2026-12-18",
        full_text=("Economic corridors expanded over the decade with infrastructure highways and freight rail projects. " * 6),
    )
    r_ai = AudioStreamConnector.audit_media_claims(
        ai_tx,
        metadata_fallback={
            "title": "Documentary",
            "description": "NOTE: The narrator voice is AI-generated. FOOTAGE: PMO India, PIB, Doordarshan, narendramodi.in",
        },
        reference_date="2026-12-18",
    )
    assert r_ai["ai_narrated_state_broll"] is True
    assert "[AI_NARRATED_STATE_BROLL_BIOGRAPHY]" in r_ai["media_integrity_flags"]

    sum_tx = AudioTranscript(
        media_id="SUM194",
        language="en",
        upload_date="2026-12-16",
        full_text=("Trade stands at €118B goods and €67B services totaling €180B overall this year in bilateral exchange. " * 5),
    )
    r_sum = AudioStreamConnector.audit_media_claims(sum_tx, reference_date="2026-12-16")
    assert r_sum["arithmetic_sum_discrepancy"] is True
    assert "[ARITHMETIC_SUM_DISCREPANCY]" in r_sum["media_integrity_flags"]


def test_phase_d_english_dehumanization_rebuttal_incitement_and_funnels():
    en_hate = EvidenceSanitizer.detect_abusive_vitriol(
        "These people are cockroaches and should be exterminated from the city."
    )
    assert en_hate["genocidal_dehumanization_detected"] is True

    hi_reb = EvidenceSanitizer.detect_abusive_vitriol(
        "इनका लोगों को कॉकरोच कहना गलत है, हम इसकी निंदा करते हैं।"
    )
    assert hi_reb["genocidal_dehumanization_detected"] is False
    assert hi_reb["abusive_vitriol_density"] == 0.0

    hi_shoot = EvidenceSanitizer.detect_abusive_vitriol(
        "आदिवासी आए या स्टूडेंट आए वो गोली मारो यार एक बार और कंजरवाल की बात सुनो"
    )
    assert hi_shoot["genocidal_dehumanization_detected"] is True
    assert "DOMESTIC_SHOOTING_INCITEMENT" in hi_shoot["matched_terms"]
    assert "कंजरवाल" in hi_shoot["matched_terms"]

    rhet = EvidenceSanitizer.detect_rhetoric_and_funnel_anomalies(
        "My prediction of 2023 blackout was validated by an Azure outage. "
        "Sell right now before ruin; we suggested real estate plots to clients. "
        "Bank said no record app disappeared and gold will double or triple guaranteed. "
        "Avengers Doomsday movie tagline is prophecy of destruction. "
        "हर मस्जिद के नीचे मंदिर ही मिल रहा है। फेमिनिज्म साइड पे रख के 25 रोटी बनानी पड़ेगी।"
    )
    for expected in (
        "[RETROSPECTIVE_GOALPOST_SHIFT]",
        "[PANIC_TO_REAL_ESTATE_FUNNEL]",
        "[FINANCIAL_PANIC_RETURN_HYPE]",
        "[POP_CULTURE_DIVINATION_FALLACY]",
        "[COMMUNAL_ERASURE_OR_RENAMING_TROPE]",
        "[COERCIVE_PATRIARCHAL_RHETORIC]",
    ):
        assert expected in rhet["flags"], rhet["flags"]

    batch = audit_cross_video_batch_integrity([
        {"media_id": "v_palki", "title": "Palki Sharma Debate", "spoken_text": "मैं कह रहा हूं कि यह गलत है"}
    ])
    assert "[GUEST_GENDER_MORPHOLOGY_MISMATCH]" in batch["cross_batch_flags"]
