"""Phase 231 rebuttal-safe offshore funnel, AI-TTS leak, and prophecy clickbait sanitizer tests."""

from geo_engine.verification.sanitizer import EvidenceSanitizer


def test_offshore_and_ai_slop_positive_cases():
    out = EvidenceSanitizer.detect_offshore_and_ai_slop_signals(
        text="Free Zoom masterclass! Register via https://my.fortressfx.com/r/xyz or legionfunding.com",
        description="* Title Variant One Here!\n* Title Variant Two Here!\n* Title Variant Three Here!",
    )
    assert out["fema_offshore_cta_detected"] is True
    assert out["ai_brief_ab_title_leak_detected"] is True
    assert out["epistemic_reliability_cap"] == 0.0

    tts = EvidenceSanitizer.detect_offshore_and_ai_slop_signals(
        text="Chapter Three: slow emotional build up with background tone. Baba Vanga 2027!",
    )
    assert tts["ai_tts_stage_leak_detected"] is True
    assert tts["prophecy_clickbait_detected"] is True
    assert tts["epistemic_reliability_cap"] == 0.0


def test_offshore_and_ai_slop_rebuttal_safe():
    clean = EvidenceSanitizer.detect_offshore_and_ai_slop_signals(
        text="Audit warning: avoid unregulated offshore broker fortressfx.com and debunk Baba Vanga prophecies.",
        description="Official RBI policy review only.",
    )
    assert clean["fema_offshore_cta_detected"] is False
    assert clean["prophecy_clickbait_detected"] is False
    assert clean["rebuttal_context_exempted"] is True
    assert clean["epistemic_reliability_cap"] == 1.0


def test_audio_stream_wires_offshore_audit():
    import inspect
    from geo_engine.video.audio_stream import AudioStreamConnector
    src = inspect.getsource(AudioStreamConnector.audit_media_claims)
    assert "detect_offshore_and_ai_slop_signals" in src
    assert '"offshore_ai_slop_audit": offshore_ai_slop_audit' in src
