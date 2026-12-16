"""Queue Item 17 Regression Tests: Sansad DSpace Connector, Atom RSS Channel Harvester,
and Hindi Policy Communal Scapegoat + CPSE Turnaround Census Shield.
"""

from geo_engine.ingestion.sovereign_rss import SovereignRSSClient
from geo_engine.ingestion.youtube_channel_ingestor import CheckpointedYouTubeChannelIngestor
from geo_engine.video.audio_stream import AudioStreamConnector, AudioTranscript, TranscriptSegment


def test_queue17_sansad_dspace_connector_parses_t0_committee_items():
    payload = {
        "_embedded": {
            "searchResult": {
                "_embedded": {
                    "objects": [
                        {
                            "_embedded": {
                                "indexableObject": {
                                    "uuid": "54a140d0-7a56-4001-8320-e400ba03b2ad",
                                    "handle": "123456789/1538521",
                                    "name": "Infrastructure Development to Augment Washed Coal Production",
                                    "metadata": {
                                        "dc.contributor.committeename": [{"value": "Committee on Coal, Mines and Steel"}],
                                        "dc.date.issued": [{"value": "2026-07-29"}],
                                    },
                                }
                            }
                        },
                        {
                            "_embedded": {
                                "indexableObject": {
                                    "uuid": "non-inv-1",
                                    "handle": "123456789/999",
                                    "name": "Committee on Absence of Members",
                                    "metadata": {
                                        "dc.contributor.committeename": [{"value": "Committee on Absence of Members"}],
                                        "dc.date.issued": [{"value": "2026-07-23"}],
                                    },
                                }
                            }
                        },
                    ]
                }
            }
        }
    }
    items = SovereignRSSClient.parse_sansad_dspace_payload(payload, strategic_only=True)
    assert len(items) == 1
    assert items[0].source_type == "official_gazette"
    assert items[0].reliability_weight == 0.95
    assert "Washed Coal Production" in items[0].raw_text


def test_queue17_youtube_atom_rss_parser_and_checkpoint():
    sample_xml = b"""<?xml version="1.0" encoding="UTF-8"?>
    <feed xmlns:yt="http://www.youtube.com/xml/schemas/2015" xmlns="http://www.w3.org/2005/Atom">
      <title>Test Policy Channel</title>
      <entry>
        <yt:videoId>JAbQhbb24f0</yt:videoId>
        <title>80 Standing Committee Reports</title>
        <published>2026-12-08T10:00:00+00:00</published>
      </entry>
    </feed>"""
    ing = CheckpointedYouTubeChannelIngestor()
    res = ing.parse_atom_rss_payload("UCcnwa6E4BwDJKeATB6tqmsQ", sample_xml)
    assert res["status"] == "RSS_SYNC_COMPLETE"
    assert len(res["items"]) == 1
    assert res["items"][0]["video_id"] == "JAbQhbb24f0"


def test_queue17_policy_communal_scapegoat_and_cpse_inversion_flags():
    mixed_text = (
        "1993 में शिवराज पाटिल ने स्टैंडिंग कमेटी सिस्टम बनाया। संसद में 850 सीटें और 300 गीगावाट सोलर लक्ष्य है। "
        "लेकिन स्टेट गवर्नमेंट्स जहां कांग्रेस आम आदमी पार्टी है वो भिखारी हो चुके हैं। "
        "वो फ्री दे देकर मुसलमानों को उन्होंने अपना दिवालिया निकाल लिया। "
        "हैवी इंडस्ट्रीज में 21 में से 20 कंपनीज ऑलरेडी बंद है या लॉस मेकिंग है।"
    )
    t = AudioTranscript(
        media_id="JAbQhbb24f0",
        language="hi",
        full_text=mixed_text,
        segments=[TranscriptSegment(text=mixed_text, start=0.0, duration=120.0)],
    )
    audit = AudioStreamConnector.audit_media_claims(t, metadata_fallback={"title": "80 Reports Delimitation"})
    flags = audit["media_integrity_flags"]
    assert "[POLICY_COMMUNAL_SCAPEGOAT_DETECTED]" in flags
    assert "[CPSE_TURNAROUND_CENSUS_DISTORTION]" in flags
    assert audit["reality_percentage"] < 80.0
    assert audit["propaganda_percentage"] > 15.0
