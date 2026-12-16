"""
Verification suite for the Autonomous 7-Stage YouTube Video Production Pipeline.
Tests isolated DB persistence, persistent cross-episode Character Bible, QDT hook promotion,
7-emotion non-adjacency invariant, 25m+ long-form support, aspect ratios (16:9, 9:16, 1:1),
indic-safe ASS subtitles, Stage 7 surgical single-segment repair, and CLI wiring.
"""

import json
import os
import tempfile

import pytest
from PIL import Image, ImageDraw

from geo_engine.cli import render_studio_production
from geo_engine.storage.event_store import EventStore
from geo_engine.studio.character_continuity import CharacterBibleStore, CharacterContinuityEngine
from geo_engine.studio.creator_pipeline import (
    AutonomousCreatorPipeline,
    DraftScriptOutput,
    EMOTION_VOCABULARY,
    PipelineInputs,
    ScriptScene,
)
from geo_engine.studio.frame_renderer import LocalFrameRenderer
from geo_engine.studio.story_distiller import StoryDistiller
from geo_engine.studio.video_assembler import VideoAssembler
from geo_engine.studio.voice_synthesizer import MultilingualVoiceSynthesizer
from geo_engine.studio.script_architect import VideoLanguage


class TestYouTubeCreator7StagePipeline:
    """Comprehensive tests covering Stages 1-7, conflict firewalls, and final MP4 QA."""

    def test_stage1_and_stage2_research_longform_and_hook_rules(self):
        with tempfile.TemporaryDirectory(prefix="yt_s12_", ignore_cleanup_errors=True) as td:
            db_p = os.path.join(td, "events.db")
            store = EventStore(db_path=db_p)
            store.upsert_knowledge_discourse(
                discourse_id="KB-TEST-SPY",
                section_number=999,
                title="Kaamopadha & Insider Cognitive Leverage",
                domain_category="ESPIONAGE",
                council_members="Chanakya",
                source_speaker="Arthashastra",
                key_thesis="Honey traps target ego isolation and social vanity more reliably than brute force or bribery.",
                strategic_doctrine="Fourfold Upadha vetting precedes sensitive assignments.",
                content_markdown="Arthashastra Chanakya Patliputra cognitive security doctrine.",
            )

            s1 = AutonomousCreatorPipeline.run_stage1_research(
                "Honey Trap psychology and Chanakya Kaamopadha",
                language_code="en",
                db_path=db_p,
                allow_online_research=False,
            )
            ok1, errs1 = s1.validate_gate()
            assert ok1, f"Stage 1 gate failed: {errs1}"
            assert "\n\n" not in s1.creative_angle
            assert 999 in s1.kb_discourse_sections

            # Long-form 25-minute documentary (must break old 10m / 28-scene clamp!)
            s2_long = AutonomousCreatorPipeline.run_stage2_scriptwriter(s1, target_length_min=25.0)
            ok2, errs2 = s2_long.validate_gate()
            assert ok2, f"Stage 2 longform gate failed: {errs2}"
            assert len(s2_long.scenes) > 30
            assert 5.0 <= s2_long.scenes[0].estimated_duration_sec <= 15.0
            for i in range(1, len(s2_long.scenes)):
                assert s2_long.scenes[i].emotion_tag in EMOTION_VOCABULARY
                assert s2_long.scenes[i].emotion_tag != s2_long.scenes[i - 1].emotion_tag

    def test_stage3_qdt_hook_promotion_exposition_split_and_safety(self):
        with tempfile.TemporaryDirectory(prefix="yt_s3_", ignore_cleanup_errors=True) as td:
            db_p = os.path.join(td, "events.db")
            b_dir = os.path.join(td, "bible")
            s1 = AutonomousCreatorPipeline.run_stage1_research(
                "Cyber blackmail awareness and helpline 14416",
                language_code="en",
                db_path=db_p,
            )
            # Construct intentionally flawed Stage 2 draft: weak intro + 42s monolith + stronger shock at Scene 3
            draft = DraftScriptOutput(
                target_length_sec=80.0,
                scenes=[
                    ScriptScene(
                        scene_number=1,
                        narration_text="Welcome everyone to our channel overview of security procedures and policy timelines.",
                        emotion_tag="awe",
                        estimated_duration_sec=10.0,
                        beat_role="HOOK",
                    ),
                    ScriptScene(
                        scene_number=2,
                        narration_text="First sentence explains policy framing. Second sentence explains regulatory compliance rules. Third sentence mentions helpline 14416 awareness to prevent blackmail harm cleanly.",
                        emotion_tag="sadness",
                        estimated_duration_sec=42.0,
                        beat_role="SETUP",
                    ),
                    ScriptScene(
                        scene_number=3,
                        narration_text="Wait—why did a decorated cyber officer hand over classified files without taking a single dollar?",
                        emotion_tag="curiosity",
                        estimated_duration_sec=11.0,
                        beat_role="RISING_BEAT",
                    ),
                    ScriptScene(
                        scene_number=4,
                        narration_text="Seeing the manipulation pattern restores calm control and resilience.",
                        emotion_tag="relief",
                        estimated_duration_sec=8.0,
                        beat_role="CLIMAX_PAYOFF",
                    ),
                    ScriptScene(
                        scene_number=5,
                        narration_text="Verify before trusting strangers online.",
                        emotion_tag="triumph",
                        estimated_duration_sec=9.0,
                        beat_role="CTA_OUTRO",
                    ),
                ],
            )
            s3 = AutonomousCreatorPipeline.run_stage3_reorganizer(
                draft,
                topic="Cyber blackmail awareness and Chanakya",
                research=s1,
                max_exposition_sec=16.0,
                series_id="cyber_s1",
                db_path=db_p,
                bible_dir=b_dir,
            )
            ok3, errs3 = s3.validate_gate()
            assert ok3, f"Stage 3 gate failed: {errs3}"
            assert s3.hook_promoted_from_scene == 3
            assert "Why did a decorated cyber officer" in s3.revised_scenes[0].narration_text or "Wait—" in s3.revised_scenes[0].narration_text
            assert all(sc.estimated_duration_sec <= 17.5 for sc in s3.revised_scenes)
            assert s3.qdt_order_delta > 0.0
            assert 0.0 < s3.emotion_entropy_ratio <= 1.0
            assert os.path.exists(os.path.join(b_dir, "CHARACTER_REFERENCE_BIBLE.md"))

            # Verify cross-episode series character reuse
            bible2 = CharacterBibleStore(
                json_path=os.path.join(b_dir, "character_bible.json"),
                markdown_path=os.path.join(b_dir, "CHARACTER_REFERENCE_BIBLE.md"),
                db_path=db_p,
            )
            loaded = bible2.load_all()
            assert len(loaded) >= 1

    def test_aspect_ratios_and_continuity_no_hardcoded_16_9(self):
        eng = CharacterContinuityEngine()
        prompt_916 = eng.lock_scene_prompt("Midnight patrol", ["Vikram Analyst"], aspect_ratio="9:16", faceless=False)
        prompt_11 = eng.lock_scene_prompt("Vault audit", ["Vikram Analyst"], aspect_ratio="1:1", faceless=False)
        assert "9:16 aspect ratio" in prompt_916 and "16:9 aspect ratio" not in prompt_916
        assert "1:1 aspect ratio" in prompt_11 and "16:9 aspect ratio" not in prompt_11
        assert LocalFrameRenderer.parse_resolution("1:1") == (1080, 1080)
        assert LocalFrameRenderer.parse_resolution("9:16", "720p") == (720, 1280)

    def test_story_distiller_respects_persist_false_isolation(self):
        distiller = StoryDistiller()
        arc = distiller.distill_scattered_notes(
            "Creative science story hook about stars",
            duration_minutes=1,
            persist_to_event_store=False,
        )
        assert arc.core_thesis != ""

    def test_full_7stage_pipeline_and_surgical_single_segment_repair_mp4(self):
        with tempfile.TemporaryDirectory(prefix="yt_e2e_", ignore_cleanup_errors=True) as td:
            db_p = os.path.join(td, "events.db")
            b_dir = os.path.join(td, "bible")
            out_dir = os.path.join(td, "render_16_9")
            os.makedirs(b_dir, exist_ok=True)

            # Create user channel PNG logo
            logo_p = os.path.join(td, "channel_logo.png")
            lim = Image.new("RGBA", (96, 96), (245, 158, 11, 255))
            ImageDraw.Draw(lim).rectangle([16, 16, 80, 80], fill=(15, 23, 42, 255))
            lim.save(logo_p)

            injected = {"done": False}

            def _inject_scene2_defect(out_dir, stage3, stage4, timing_entries):
                if not injected["done"] and len(stage4["scene_visuals"]) >= 2:
                    injected["done"] = True
                    # Corrupt Scene 2 artwork to flat monochrome triggers STAGE_4_IMAGE QA fault
                    Image.new("RGB", (640, 360), (0, 0, 0)).save(stage4["scene_visuals"][1]["image_path"])

            res = AutonomousCreatorPipeline.run_pipeline(
                PipelineInputs(
                    topic="Jasoosi ka sabse sasta hathyaar | Honey Trap Chanakya",
                    target_length_min=0.7,
                    aspect_ratio="16:9",
                    resolution="640x360",
                    fps=24,
                    channel_name="VigyanTest",
                    logo_path=logo_p,
                    burn_subtitles=False,  # Test toggleable mov_text soft caption stream!
                    tts_backend="synthetic_fixture",
                    output_dir=out_dir,
                    db_path=db_p,
                    bible_dir=b_dir,
                    series_id="docu_series_1",
                ),
                qa_defect_injector=_inject_scene2_defect,
            )
            assert res["status"] == "PIPELINE_COMPLETE"
            assert res["stage7_qa"]["passed"] is True
            assert os.path.exists(res["final_video_path"])
            assert os.path.exists(res["changelog_json_path"])
            assert os.path.exists(res["changelog_md_path"])
            assert os.path.exists(res["audio_timing_map_path"])

            # Verify Stage 7 caught and surgically repaired ONLY Scene 2!
            assert len(res["changelog"]["repairs"]) >= 1
            rep = res["changelog"]["repairs"][0]
            assert rep["scene_number"] == 2
            assert rep["fault_stage"] == "STAGE_4_IMAGE"
            assert rep["rendered_clips"] == [2]
            assert 1 in rep["reused_clips"]

            meta = VideoAssembler.probe_media_info(res["final_video_path"])
            assert meta["width"] == 640 and meta["height"] == 360
            assert abs(meta["fps"] - 24.0) < 0.5
            assert meta["has_video"] and meta["has_audio"]

            # Strictly verify ZERO creator prose leaked into geopolitical epistemic claim_distillations
            store = EventStore(db_path=db_p)
            assert store.list_distilled_claims() == []
            assert len(store.list_creator_characters(series_id="docu_series_1")) >= 1
            assert store.get_creator_pipeline_job(res["job_id"])["status"] == "QA_PASSED"

    def test_cli_pipeline_flag_execution(self, monkeypatch):
        with tempfile.TemporaryDirectory(prefix="yt_cli_", ignore_cleanup_errors=True) as td:
            monkeypatch.setenv("GEO_ENGINE_DB_PATH", os.path.join(td, "events.db"))
            render_studio_production(
                prompt="Quantum PQC harvest now decrypt later defense",
                duration_minutes=0.6,
                aspect_ratio="1:1",
                output_dir=td,
                pipeline=True,
                resolution="480x480",
                fps=20,
                channel_name="SovereignTest",
                tts_backend="synthetic_fixture",
            )
            assert os.path.exists(os.path.join(td, "final_video.mp4"))
            assert os.path.exists(os.path.join(td, "changelog.md"))
            assert os.path.exists(os.path.join(td, "CHARACTER_REFERENCE_BIBLE.md"))
            meta = VideoAssembler.probe_media_info(os.path.join(td, "final_video.mp4"))
            assert meta["width"] == 480 and meta["height"] == 480

    def test_stage5_silent_speech_detection_and_surgical_single_clip_repair(self):
        import wave
        with tempfile.TemporaryDirectory(prefix="yt_sil_qa_", ignore_cleanup_errors=True) as td:
            db_p = os.path.join(td, "events.db")
            b_dir = os.path.join(td, "bible")
            out_dir = os.path.join(td, "render_sil")
            os.makedirs(b_dir, exist_ok=True)
            injected = {"done": False}

            def _inject_silent_wav(out_dir, stage3, stage4, timing_entries):
                if not injected["done"] and len(timing_entries) >= 2:
                    injected["done"] = True
                    bad_wav = timing_entries[1]["normalized_wav_path"]
                    with wave.open(bad_wav, "wb") as wf:
                        wf.setnchannels(2)
                        wf.setsampwidth(2)
                        wf.setframerate(44100)
                        wf.writeframes(b"\x00" * (44100 * 2 * 2 * 4))

            res = AutonomousCreatorPipeline.run_pipeline(
                PipelineInputs(
                    topic="Why Tariffs Reshape Gold Reserves",
                    target_length_min=0.6,
                    aspect_ratio="16:9",
                    resolution="640x360",
                    fps=24,
                    burn_subtitles=True,
                    tts_backend="synthetic_fixture",
                    output_dir=out_dir,
                    db_path=db_p,
                    bible_dir=b_dir,
                ),
                qa_defect_injector=_inject_silent_wav,
            )
            assert res["status"] == "PIPELINE_COMPLETE"
            assert res["stage7_qa"]["passed"] is True
            assert len(res["changelog"]["repairs"]) >= 1
            rep = res["changelog"]["repairs"][0]
            assert rep["scene_number"] == 2
            assert rep["fault_stage"] == "STAGE_5_VOICE"
            assert rep["rendered_clips"] == [2]

    def test_character_image_mismatch_detection_and_repair(self):
        with tempfile.TemporaryDirectory(prefix="yt_char_qa_", ignore_cleanup_errors=True) as td:
            db_p = os.path.join(td, "events.db")
            b_dir = os.path.join(td, "bible")
            out_dir = os.path.join(td, "render_char")
            os.makedirs(b_dir, exist_ok=True)
            injected = {"done": False}

            def _inject_char_hash_mismatch(out_dir, stage3, stage4, timing_entries):
                if not injected["done"] and len(stage4["scene_visuals"]) >= 2:
                    injected["done"] = True
                    vis2 = stage4["scene_visuals"][1]
                    for k in list((vis2.get("character_ref_hashes") or {}).keys()):
                        vis2["character_ref_hashes"][k] = "tampered0000"

            res = AutonomousCreatorPipeline.run_pipeline(
                PipelineInputs(
                    topic="How Tardigrades Survive Space Vacuum",
                    target_length_min=0.6,
                    aspect_ratio="16:9",
                    resolution="640x360",
                    fps=24,
                    tts_backend="synthetic_fixture",
                    output_dir=out_dir,
                    db_path=db_p,
                    bible_dir=b_dir,
                ),
                qa_defect_injector=_inject_char_hash_mismatch,
            )
            assert res["status"] == "PIPELINE_COMPLETE"
            assert res["stage7_qa"]["passed"] is True
            assert any(
                r["scene_number"] == 2 and r["fault_stage"] == "STAGE_4_IMAGE" and "hash mismatch" in r["reason"].lower()
                for r in res["changelog"]["repairs"]
            )

    def test_multilingual_bn_sa_and_domain_hook_isolation(self):
        with tempfile.TemporaryDirectory(prefix="yt_lang_", ignore_cleanup_errors=True) as td:
            db_p = os.path.join(td, "events.db")
            b_dir = os.path.join(td, "bible")

            # Bengali biology prompt must stay strictly Bengali + DEEP_TECH_SCIENCE
            bn_in = PipelineInputs(topic="মহাকাশের শূন্যতায় টার্ডিগ্রেড কীভাবে বেঁচে থাকে")
            bn_inf = AutonomousCreatorPipeline.infer_parameters(bn_in)
            assert bn_inf["language"] == "bn"
            s1_bn = AutonomousCreatorPipeline.run_stage1_research(bn_in.topic, language_code="bn", db_path=db_p)
            assert s1_bn.domain_profile == "DEEP_TECH_SCIENCE"
            s2_bn = AutonomousCreatorPipeline.run_stage2_scriptwriter(s1_bn, target_length_min=0.8)
            s3_bn = AutonomousCreatorPipeline.run_stage3_reorganizer(s2_bn, topic=bn_in.topic, research=s1_bn, db_path=db_p, bible_dir=b_dir)
            assert s3_bn.validate_gate()[0]
            for sc in s3_bn.revised_scenes:
                assert "Wait—" not in sc.narration_text and "single dollar" not in sc.narration_text

            # Sanskrit diplomacy prompt
            sa_inf = AutonomousCreatorPipeline.infer_parameters(PipelineInputs(topic="चाणक्यस्य अर्थशास्त्रे कूटनीतिः Sanskrit"))
            assert sa_inf["language"] == "sa"
            s1_sa = AutonomousCreatorPipeline.run_stage1_research("चाणक्यस्य अर्थशास्त्रे कूटनीतिः Sanskrit", language_code="sa", db_path=db_p)
            s2_sa = AutonomousCreatorPipeline.run_stage2_scriptwriter(s1_sa, target_length_min=0.8)
            s3_sa = AutonomousCreatorPipeline.run_stage3_reorganizer(s2_sa, topic="चाणक्यस्य अर्थशास्त्रे कूटनीतिः", research=s1_sa, db_path=db_p, bible_dir=b_dir)
            assert s3_sa.validate_gate()[0]

            # English biology prompt gets clean scientist Storyteller Anchor (zero nonsense Title-Case nouns)
            s1_bio = AutonomousCreatorPipeline.run_stage1_research("How Tardigrades Survive Space Vacuum", language_code="en", db_path=db_p)
            s2_bio = AutonomousCreatorPipeline.run_stage2_scriptwriter(s1_bio, target_length_min=0.8)
            s3_bio = AutonomousCreatorPipeline.run_stage3_reorganizer(s2_bio, topic="How Tardigrades Survive Space Vacuum", research=s1_bio, db_path=db_p, bible_dir=b_dir)
            assert [c.name for c in s3_bio.character_sheet] == ["Dr. Kavya Rao"]
            assert "single dollar" not in s3_bio.revised_scenes[0].narration_text

            store = EventStore(db_path=db_p)
            assert store.list_distilled_claims() == []

    def test_clause_modulated_speech_and_kinetic_gold_ass_captions(self):
        with tempfile.TemporaryDirectory(prefix="yt_mod_", ignore_cleanup_errors=True) as td:
            text = "Wait—why did top insiders miss the paradox? Because surface numbers hide reality."
            clauses = MultilingualVoiceSynthesizer.split_rhetorical_clauses(text, max_clauses=3)
            assert len(clauses) >= 2
            assert MultilingualVoiceSynthesizer.VOICE_CATALOG["en_human"].voice_id == "en-US-AndrewMultilingualNeural"

            res = MultilingualVoiceSynthesizer.synthesize_scene_audio_clip(
                scene_id=1,
                text=text,
                out_dir=td,
                language=VideoLanguage.ENGLISH,
                emotion_tag="curiosity",
                tts_backend="synthetic_fixture",
                voice_preset="human",
                clause_modulation=True,
            )
            assert res["voice_id"] == "en-US-AndrewMultilingualNeural"
            assert res["clause_count"] >= 2
            assert res["pitch_span_hz"] > 0 and res["rate_span_pct"] > 0
            assert len(res["word_timings"]) >= 10
            res["start_sec"] = 0.0
            res["end_sec"] = res["duration_sec"]
            res["narration_text"] = text
            cues = MultilingualVoiceSynthesizer.build_word_chunked_cues([res], words_per_cue=6)
            ass_txt = MultilingualVoiceSynthesizer.export_ass_content(cues, highlight_keywords=True)
            assert "\\c&H0000D7FF&\\b1" in ass_txt

    def test_acoustic_mastering_bass_eq_mood_bgm_and_15m_diversity(self):
        from geo_engine.studio.acoustic_mastering import AcousticMasteringEngine

        eq_filter = AcousticMasteringEngine.build_voice_eq_filter(pause_sec=0.18, enable_bass_eq=True)
        assert "equalizer=f=115" in eq_filter and "equalizer=f=3200" in eq_filter and "loudnorm=I=-16" in eq_filter

        with tempfile.TemporaryDirectory(prefix="yt_master_", ignore_cleanup_errors=True) as td:
            bgm_wav = os.path.join(td, "mood_bgm.wav")
            AcousticMasteringEngine.synthesize_mood_adaptive_bgm(
                duration_sec=3.0,
                out_wav=bgm_wav,
                timeline_segments=[
                    {"start_sec": 0.0, "end_sec": 1.5, "emotion_tag": "tension"},
                    {"start_sec": 1.5, "end_sec": 3.0, "emotion_tag": "triumph"},
                ],
                sfx_events=[{"time_sec": 1.5, "emotion_tag": "triumph"}],
            )
            assert os.path.exists(bgm_wav) and os.path.getsize(bgm_wav) > 100000

            c1 = MultilingualVoiceSynthesizer.synthesize_scene_audio_clip(
                scene_id=1,
                text="Wait, why did liquidity tighten silently across emerging corridors?",
                out_dir=td,
                language=VideoLanguage.ENGLISH,
                emotion_tag="tension",
                tts_backend="synthetic_fixture",
                gender="FEMALE",
                voice_preset="human",
            )
            assert c1["voice_id"] == "en-IN-NeerjaNeural"
            master_wav = os.path.join(td, "master.wav")
            AcousticMasteringEngine.build_continuous_speech_master(
                [(c1["normalized_wav_path"], float(c1["duration_sec"]))],
                master_wav,
                intro_silence_sec=0.5,
                outro_silence_sec=0.5,
            )
            assert os.path.exists(master_wav) and os.path.getsize(master_wav) > 50000

        # Bengali & Sanskrit QDT hook scoring normalized <= 1.0
        bn_hook = ScriptScene(scene_number=1, narration_text="কেন সবাই এই গোপন অর্থনৈতিক ফাঁদ মিস করলো?", emotion_tag="curiosity", estimated_duration_sec=8.0)
        sa_hook = ScriptScene(scene_number=2, narration_text="कथम् सर्वे एतत् विना युद्धं कूटनीतिकं सत्यं न दृष्टवन्तः?", emotion_tag="curiosity", estimated_duration_sec=8.0)
        bn_score = AutonomousCreatorPipeline._score_hook_with_qdt(bn_hook)
        sa_score = AutonomousCreatorPipeline._score_hook_with_qdt(sa_hook)
        assert 0.5 < bn_score <= 1.0 and 0.5 < sa_score <= 1.0

        # 15m script non-repeating start diversity >= 20 unique 48-char prefixes
        with tempfile.TemporaryDirectory(prefix="yt_15m_", ignore_cleanup_errors=True) as td15:
            db_p = os.path.join(td15, "isolated.db")
            s1 = AutonomousCreatorPipeline.run_stage1_research("Semiconductor Choke Points 2026", language_code="en", db_path=db_p)
            s2 = AutonomousCreatorPipeline.run_stage2_scriptwriter(s1, target_length_min=15.0)
            starts = {sc.narration_text.strip()[:48] for sc in s2.scenes}
            assert len(s2.scenes) >= 40 and len(starts) >= 20
