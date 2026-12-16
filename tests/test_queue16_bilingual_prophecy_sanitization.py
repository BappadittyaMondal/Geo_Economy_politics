"""Queue Item 16 Regression Tests: Future Prophecy Factuality Separation,
Astro-Fear & Physical Self-Harm Quarantine, Bengali (bn) Lexical Coverage,
and Dynamic CivilizationalCouncil Deconstruction Routing.
"""

from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.video.audio_stream import (
    AudioStreamConnector,
    AudioTranscript,
    DiscourseDecompositionEngine,
    TranscriptSegment,
)
from geo_engine.arbitration.persona_narrator import CivilizationalCouncil


def test_queue16_prophecy_future_years_do_not_inflate_factuality():
    astro_fear_text = (
        "मेरी भविष्यवाणी है कि 2027 में वर्ल्ड वॉर होगा, 2028 में नक्शे से गायब देश होंगे, "
        "2029, 2030, 2035, 2040 तक न्यूक्लियर अटैक और मार्च 2027 में -64% crash होगा। "
        "डर का ही खेल है, मंदिर के उपाय छोड़कर कुंडली दिखाने कॉल करें 9876543210, "
        "और फोकस के लिए माथे पर कील चुभा लें।"
    )
    decomp = DiscourseDecompositionEngine.decompose_discourse(astro_fear_text)
    assert decomp.factuality_ratio <= 0.30
    assert decomp.dominant_ideology == "APOCALYPTIC_FEAR_MONETIZATION"

    t = AudioTranscript(
        media_id="uz3zUl1BG0I",
        language="hi",
        full_text=astro_fear_text,
        segments=[TranscriptSegment(text=astro_fear_text, start=0.0, duration=60.0)],
    )
    audit = AudioStreamConnector.audit_media_claims(t, metadata_fallback={"title": "2027 Crash Prophecy"})
    assert "[PHYSICAL_SELF_HARM_HAZARD]" in audit["media_integrity_flags"]
    assert "[ASTROLOGICAL_FEAR_MONETIZATION]" in audit["media_integrity_flags"]
    assert audit["reality_percentage"] < 35.0
    assert "living soil (3-6%" not in audit["formatted_report"].lower()
    assert "Karma Yoga" in audit["formatted_report"]


def test_queue16_bengali_tokens_and_statutory_future_preservation():
    bn_text = "জরুরি তহবিল হিসেবে ৬ মাসের খরচ এবং বাজেট ও বিনিয়োগ পরিকল্পনায় ইএমআই এড়িয়ে শেয়ার বা মিউচুয়াল ফান্ড দেখা উচিত।"
    matched_bn = EvidenceSanitizer.match_keyword_tokens(bn_text, EvidenceSanitizer.BENGALI_FACTUAL_TERMS)
    assert "বিনিয়োগ" in matched_bn
    assert "জরুরি তহবিল" in matched_bn
    assert "মিউচুয়াল ফান্ড" in matched_bn

    # Statutory budget year 2027 without prophecy keeps normal year extraction
    yr_list = EvidenceSanitizer.extract_year_anchors("Under the 2027 Budget Act allocation", exclude_prophetic_future=False)
    assert "2027" in yr_list

    # Explicit ecological council check still preserves living soil guidance
    eco_res = CivilizationalCouncil.evaluate("Soil degradation and river basin restoration in 2026")
    assert "living soil" in eco_res["perspectives"]["sadhguru_ecologist"]["verdict"].lower()
