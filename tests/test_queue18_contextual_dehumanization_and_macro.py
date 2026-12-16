"""Queue Item 18 Regression Tests: Contextual Dehumanization & NASA Science Whitelist,
Per-Window Temporal Splice vs Historical Explainers, Dynamic Headline/Macro Audit,
Hindi hi:auto ASR Anomaly Detection & Cross-Video Batch Coherence.
"""

from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.video.audio_stream import AudioStreamConnector, AudioTranscript, TranscriptSegment
from geo_engine.arbitration.synthesizer import audit_cross_video_batch_integrity


def test_queue18_singular_cockroach_and_nasa_science_exemption():
    bad = EvidenceSanitizer.detect_abusive_vitriol("ना कम्युनिस्ट ना ही हर एक कॉकरोच मां बहन करता है")
    assert bad["genocidal_dehumanization_detected"] is True

    nasa_clean = EvidenceSanitizer.detect_abusive_vitriol(
        "NASA Voyager Golden Record में एनिमल्स के साथ एक इंसेक्ट की इमेज भी डाली गई है और कंप्यूटर वायरस नहीं है।"
    )
    assert nasa_clean["genocidal_dehumanization_detected"] is False
    assert nasa_clean["abusive_vitriol_density"] == 0.0


def test_queue18_temporal_splice_vs_explainer_and_macro_audit():
    explainer = AudioTranscript(
        media_id="qUc3g6NAK20",
        language="hi",
        upload_date="2026-12-10",
        full_text=("साल 2019 से 2023 के DRDO हनी ट्रैप केस स्टडी इतिहास की पूरी जांच। " * 15),
        extraction_method="captions",
    )
    res_exp = AudioStreamConnector.audit_media_claims(
        explainer,
        metadata_fallback={"title": "DRDO Honey Trap Case Study History"},
        reference_date="2026-12-11",
    )
    assert "[SPOKEN_CONTENT_STALENESS_MISMATCH]" not in res_exp["media_integrity_flags"]

    spliced_and_macro_fake = AudioTranscript(
        media_id="v_I_mix_test",
        language="hi",
        upload_date="2026-12-10",
        segments=[
            TranscriptSegment(start=10.0, duration=20.0, text="2026 Dec 9 FOMC में +50 bps दर बढ़ी और 23 nations exited SWIFT में 15 to 20 ASEAN countries शामिल हैं।"),
            TranscriptSegment(start=420.0, duration=30.0, text="आज 46 इयर्स हो चुके हैं और Maussan alien mummy 2023 में मिली।"),
        ],
        full_text=(
            "2026 Dec 9 FOMC में +50 bps दर बढ़ी और 23 nations exited SWIFT में 15 to 20 ASEAN countries शामिल हैं। "
            "आज 46 इयर्स हो चुके हैं और Maussan alien mummy 2023 में मिली। " * 8
        ),
        extraction_method="captions",
    )
    res_fake = AudioStreamConnector.audit_media_claims(
        spliced_and_macro_fake,
        metadata_fallback={"title": "#Rupee और यूपी को 4 लाख Cr ब्रह्मास्त्र", "tags": ["owaisi", "sushant", "arnab"]},
        reference_date="2026-12-11",
    )
    flags = res_fake["media_integrity_flags"]
    assert "[MID_VIDEO_RECYCLED_SPLICE]" in flags
    assert "[HEADLINE_METRIC_OMISSION]" in flags
    assert "[SEO_TAG_STUFFING]" in flags
    assert "[FABRICATED_MACRO_CLAIM]" in flags


def test_queue18_cross_video_scheme_host_gender_batch():
    res = audit_cross_video_batch_integrity([
        {"media_id": "v1", "title": "Shamika Moitra LIVE", "spoken_text": "मैं कह रहा हूं कि 10k और 15k मिलेंगे", "channel_host": "Aadi", "reality_score": 74.0},
        {"media_id": "v2", "title": "Panel Live", "spoken_text": "यह 10000 है", "channel_host": "Aadi", "reality_score": 44.0},
    ])
    assert "[CONTESTED_UNNOTIFIED_SCHEME_SPLIT]" in res["cross_batch_flags"]
    assert "[HOST_VARIANCE_ALERT:Aadi]" in res["cross_batch_flags"]
    assert "[GUEST_GENDER_MORPHOLOGY_MISMATCH]" in res["cross_batch_flags"]


def test_queue18_asr_anomaly_and_cli_channel_audit(monkeypatch, capsys):
    asr_doc = AudioTranscript(
        media_id="9jOgvZAC-48",
        language="hi",
        upload_date="2026-12-10",
        full_text=("DRDO ब्रह्मोस हाइपरसोनिक परीक्षण और 2 लाख 8 हजार की जगह 28000 तथा अड़तीस चार सौ 38400 का आंकड़ा। " * 5),
        extraction_method="captions",
    )
    res_asr = AudioStreamConnector.audit_media_claims(
        asr_doc,
        metadata_fallback={"title": "DRDO BRAHMASTRA Hypersonic Test"},
        reference_date="2026-12-11",
    )
    assert "WEAPON_ASR_CONFUSION:ब्रह्मोस->ब्रह्मास्त्र" in res_asr["asr_anomalies_detected"]
    assert "HI_AUTO_LEADING_DIGIT_TRUNCATION" in res_asr["asr_anomalies_detected"]

    import geo_engine.cli as cli_mod
    import geo_engine.ingestion as ing_mod

    class _StubStore:
        def get_channel_checkpoint(self, _handle):
            return {"playlist_only_count": 0, "items_indexed": 20, "primary_host": "HostX"}

    class _StubIngestor:
        store = _StubStore()

        def normalize_handle(self, handle):
            return handle

        def fetch_via_youtube_api_v3(self, channel_handle, max_results=25):
            return {
                "channel_handle": channel_handle,
                "status": "OK",
                "videos": [
                    {"media_id": "a1", "title": "Shamika Moitra LIVE", "spoken_text": "मैं कह रहा हूं 10k और 15k", "channel_host": "HostX", "reality_score": 76.0},
                    {"media_id": "a2", "title": "Solo", "spoken_text": "10000", "channel_host": "HostX", "reality_score": 40.0},
                ],
            }

    monkeypatch.setattr(ing_mod, "CheckpointedYouTubeChannelIngestor", _StubIngestor)
    cli_mod.render_channel_audit("@TestChannel", max_results=5)
    out = capsys.readouterr().out
    assert "Batch Coherence Flags (3)" in out
    assert "[CONTESTED_UNNOTIFIED_SCHEME_SPLIT]" in out
    assert "[HOST_VARIANCE_ALERT:HostX]" in out
    assert "[GUEST_GENDER_MORPHOLOGY_MISMATCH]" in out


def test_queue18_hardened_date_scoping_host_intro_and_rebuttal_guards():
    # 1. Analytical rebuttal quoting an animal slur shouldn't trigger dehumanization
    reb = EvidenceSanitizer.detect_abusive_vitriol(
        "उनका यह कहना गलत है कि नागरिकों को कॉकरोच बोलें, हम इसकी निंदा करते हैं।"
    )
    assert reb["genocidal_dehumanization_detected"] is False

    # 2. Future 2027 upload reporting genuine Dec 9 +50 bps hike must NOT falsely trigger 2026 FOMC rule
    future_fomc = AudioTranscript(
        media_id="fut2027",
        language="en",
        upload_date="2027-12-10",
        full_text="In December 9 FOMC 2027 policy adjustment, Fed shifted rates by +50 bps amid energy volatility. " * 6,
        extraction_method="captions",
    )
    res_fut = AudioStreamConnector.audit_media_claims(
        future_fomc,
        metadata_fallback={"title": "2027 Dec 9 FOMC Rate Decision"},
        reference_date="2027-12-11",
    )
    assert "[FABRICATED_MACRO_CLAIM]" not in res_fut["media_integrity_flags"]

    # 3. Male host interviewing female guest listed in title must NOT false-trigger gender mismatch
    host_interview = audit_cross_video_batch_integrity([
        {"media_id": "int1", "title": "Shamika Moitra LIVE Debate", "spoken_text": "आज शामिका जी से पूछने की कोशिश करूंगा कि अर्थव्यवस्था की स्थिति क्या है।", "channel_host": "AnchorM", "reality_score": 82.0},
    ])
    assert "[GUEST_GENDER_MORPHOLOGY_MISMATCH]" not in host_interview["cross_batch_flags"]
