"""
Autonomous Sovereign Video Studio: Multilingual Voice & Acoustic Synthesizer.
Orchestrates neural speech generation, word-level subtitle generation (.srt/.vtt),
and background music audio ducking across English, Hindi, Bengali, and Sanskrit.
"""

import asyncio
import json
import math
import os
import re
import subprocess
import wave
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional, Tuple
from .script_architect import VideoLanguage, SceneSegment


@dataclass
class VoiceProfile:
    """Neural text-to-speech voice configuration."""
    language: VideoLanguage
    voice_id: str
    display_name: str
    gender: str
    rate: str = "+0%"
    pitch: str = "+0Hz"
    volume: str = "+0%"

    def to_dict(self) -> Dict[str, Any]:
        return {
            "language": self.language.value,
            "voice_id": self.voice_id,
            "display_name": self.display_name,
            "gender": self.gender,
            "rate": self.rate,
            "pitch": self.pitch,
            "volume": self.volume,
        }


@dataclass
class AudioDuckingProfile:
    """Acoustic parameter profile for mixing voiceover and background score."""
    speech_volume_db: float = 0.0
    music_volume_db: float = -18.0
    ducking_floor_db: float = -26.0
    fade_in_duration_sec: float = 1.0
    fade_out_duration_sec: float = 2.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "speech_volume_db": self.speech_volume_db,
            "music_volume_db": self.music_volume_db,
            "ducking_floor_db": self.ducking_floor_db,
            "fade_in_duration_sec": self.fade_in_duration_sec,
            "fade_out_duration_sec": self.fade_out_duration_sec,
        }


@dataclass
class SubtitleCue:
    """Synchronized subtitle line with millisecond precision."""
    index: int
    start_time_sec: float
    end_time_sec: float
    text: str

    def to_srt_time(self, seconds: float) -> str:
        """Formats seconds into standard SRT timestamp HH:MM:SS,mmm."""
        hrs = int(seconds // 3600)
        mins = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        milli = int(round((seconds - int(seconds)) * 1000))
        return f"{hrs:02d}:{mins:02d}:{secs:02d},{milli:03d}"

    def to_srt_entry(self) -> str:
        """Renders single SRT block."""
        return f"{self.index}\n{self.to_srt_time(self.start_time_sec)} --> {self.to_srt_time(self.end_time_sec)}\n{self.text}\n"


class MultilingualVoiceSynthesizer:
    """
    Manages neural speech profiles and acoustic mixing protocols for multi-lingual broadcast.
    """

    VOICE_CATALOG: Dict[str, VoiceProfile] = {
        # English (keep en_male/en_female for compatibility + warm conversational Andrew storyteller)
        "en_male": VoiceProfile(VideoLanguage.ENGLISH, "en-IN-PrabhatNeural", "Prabhat (Indian English Male)", "MALE"),
        "en_female": VoiceProfile(VideoLanguage.ENGLISH, "en-IN-NeerjaNeural", "Neerja (Indian English Female)", "FEMALE"),
        "en_us_male": VoiceProfile(VideoLanguage.ENGLISH, "en-US-GuyNeural", "Guy (US English Male)", "MALE"),
        "en_human": VoiceProfile(VideoLanguage.ENGLISH, "en-US-AndrewMultilingualNeural", "Andrew (Natural Storyteller)", "MALE", rate="-2%", pitch="-1Hz"),
        "en_female_human": VoiceProfile(VideoLanguage.ENGLISH, "en-IN-NeerjaNeural", "Neerja (Warm English Storyteller)", "FEMALE", rate="-2%", pitch="-1Hz"),
        "en_storyteller": VoiceProfile(VideoLanguage.ENGLISH, "en-US-AndrewMultilingualNeural", "Andrew (Natural Storyteller)", "MALE", rate="-2%", pitch="-1Hz"),

        # Hindi
        "hi_male": VoiceProfile(VideoLanguage.HINDI, "hi-IN-MadhurNeural", "Madhur (Hindi Male)", "MALE"),
        "hi_female": VoiceProfile(VideoLanguage.HINDI, "hi-IN-SwaraNeural", "Swara (Hindi Female)", "FEMALE"),
        "hi_human": VoiceProfile(VideoLanguage.HINDI, "hi-IN-MadhurNeural", "Madhur (Warm Hindi Storyteller)", "MALE", rate="-2%", pitch="-1Hz"),
        "hi_female_human": VoiceProfile(VideoLanguage.HINDI, "hi-IN-SwaraNeural", "Swara (Warm Hindi Storyteller)", "FEMALE", rate="-2%", pitch="+0Hz"),

        # Bengali
        "bn_male": VoiceProfile(VideoLanguage.BENGALI, "bn-IN-BashkarNeural", "Bashkar (Bengali Male)", "MALE"),
        "bn_female": VoiceProfile(VideoLanguage.BENGALI, "bn-IN-TanishaaNeural", "Tanishaa (Bengali Female)", "FEMALE"),
        "bn_human": VoiceProfile(VideoLanguage.BENGALI, "bn-IN-BashkarNeural", "Bashkar (Warm Bengali Storyteller)", "MALE", rate="-2%", pitch="-1Hz"),
        "bn_female_human": VoiceProfile(VideoLanguage.BENGALI, "bn-IN-TanishaaNeural", "Tanishaa (Warm Bengali Storyteller)", "FEMALE", rate="-2%", pitch="+0Hz"),

        # Sanskrit (Phonetically mapped to classical Devanagari high-clarity neural models)
        "sa_male": VoiceProfile(VideoLanguage.SANSKRIT, "hi-IN-MadhurNeural", "Madhur Vedic (Sanskrit Male)", "MALE", rate="-8%"),
        "sa_female": VoiceProfile(VideoLanguage.SANSKRIT, "hi-IN-SwaraNeural", "Swara Vedic (Sanskrit Female)", "FEMALE", rate="-8%"),
        "sa_human": VoiceProfile(VideoLanguage.SANSKRIT, "hi-IN-MadhurNeural", "Madhur Vedic (Warm Sanskrit)", "MALE", rate="-8%", pitch="-2Hz"),
        "sa_female_human": VoiceProfile(VideoLanguage.SANSKRIT, "hi-IN-SwaraNeural", "Swara Vedic (Warm Sanskrit Female)", "FEMALE", rate="-8%", pitch="-1Hz"),
    }

    # Exact 7-emotion prosody presets mapped to edge-tts kwargs (no XML SSML injection in edge-tts 7.x)
    EMOTION_PROSODY_MAP: Dict[str, Dict[str, Any]] = {
        "curiosity": {"rate_delta": 2, "pitch_delta": 2, "volume_delta": 0, "pause_after_ms": 280},
        "tension": {"rate_delta": 8, "pitch_delta": 3, "volume_delta": 3, "pause_after_ms": 180},
        "humor": {"rate_delta": 6, "pitch_delta": 4, "volume_delta": 2, "pause_after_ms": 220},
        "awe": {"rate_delta": -6, "pitch_delta": -2, "volume_delta": 0, "pause_after_ms": 380},
        "sadness": {"rate_delta": -10, "pitch_delta": -5, "volume_delta": -3, "pause_after_ms": 420},
        "relief": {"rate_delta": -4, "pitch_delta": 1, "volume_delta": 0, "pause_after_ms": 300},
        "triumph": {"rate_delta": 4, "pitch_delta": 4, "volume_delta": 4, "pause_after_ms": 320},
    }

    @staticmethod
    def _parse_signed_int(val: str, suffix: str) -> int:
        clean = (val or "+0").replace(suffix, "").strip()
        try:
            return int(clean)
        except ValueError:
            return 0

    @classmethod
    def resolve_emotion_prosody(
        cls,
        base_profile: VoiceProfile,
        emotion_tag: str = "curiosity",
        personality_voice_trait: str = "",
    ) -> Dict[str, Any]:
        """Compute concrete rate, pitch, volume strings cleanly from emotion_tag and character trait."""
        preset = cls.EMOTION_PROSODY_MAP.get((emotion_tag or "curiosity").lower(), cls.EMOTION_PROSODY_MAP["curiosity"])
        base_rate = cls._parse_signed_int(base_profile.rate, "%")
        base_pitch = cls._parse_signed_int(base_profile.pitch, "Hz")
        base_vol = cls._parse_signed_int(base_profile.volume, "%")

        trait = (personality_voice_trait or "").lower()
        trait_pitch = -5 if any(k in trait for k in ("deep", "gravelly", "heavy", "commanding", "elder")) else (
            4 if any(k in trait for k in ("bright", "energetic", "youthful", "sharp")) else 0
        )
        trait_rate = -5 if any(k in trait for k in ("calm", "measured", "slow", "wise", "sage")) else (
            5 if any(k in trait for k in ("fast", "urgent", "witty", "nervous")) else 0
        )

        final_rate = max(-35, min(35, base_rate + preset["rate_delta"] + trait_rate))
        final_pitch = max(-20, min(20, base_pitch + preset["pitch_delta"] + trait_pitch))
        final_vol = max(-20, min(20, base_vol + preset["volume_delta"]))
        return {
            "voice_id": base_profile.voice_id,
            "rate": f"{final_rate:+d}%",
            "pitch": f"{final_pitch:+d}Hz",
            "volume": f"{final_vol:+d}%",
            "pause_after_ms": int(preset["pause_after_ms"]),
        }

    @staticmethod
    def probe_audio_duration(audio_path: str, ffmpeg_exe: Optional[str] = None) -> float:
        """Probe exact audio duration without ffprobe.exe (uses wave.open or ffmpeg -i stderr)."""
        if not audio_path or not os.path.exists(audio_path):
            return 0.0
        if audio_path.lower().endswith(".wav"):
            try:
                with wave.open(audio_path, "rb") as wf:
                    frames = wf.getnframes()
                    rate = wf.getframerate() or 1
                    return round(frames / float(rate), 3)
            except Exception:
                pass
        exe = ffmpeg_exe
        if not exe:
            try:
                import imageio_ffmpeg
                exe = imageio_ffmpeg.get_ffmpeg_exe()
            except Exception:
                exe = "ffmpeg"
        res = subprocess.run([exe, "-i", audio_path], capture_output=True, text=True)
        m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", res.stderr or "")
        if m:
            hrs, mins, secs = int(m.group(1)), int(m.group(2)), float(m.group(3))
            return round(hrs * 3600 + mins * 60 + secs, 3)
        return 0.0

    @staticmethod
    def synthesize_deterministic_speech_wav(
        text: str,
        out_wav: str,
        emotion_tag: str = "curiosity",
        duration_hint_sec: Optional[float] = None,
        sample_rate: int = 24000,
    ) -> Tuple[float, List[Dict[str, Any]]]:
        """
        Synthesize speech-like harmonic formant cadence WAV for air-gapped CI tests (tts_backend='synthetic_fixture').
        Ensures real audible RMS energy & word timing chunks without masking production TTS failures.
        """
        import numpy as np

        words = [w for w in (text or "narrative").split() if w.strip()] or ["signal"]
        base_pitch = {
            "curiosity": 155.0,
            "tension": 182.0,
            "humor": 195.0,
            "awe": 140.0,
            "sadness": 122.0,
            "relief": 148.0,
            "triumph": 175.0,
        }.get((emotion_tag or "curiosity").lower(), 155.0)

        w_dur = 0.24
        gap_dur = 0.05
        est_total = len(words) * (w_dur + gap_dur)
        target_dur = max(1.5, float(duration_hint_sec)) if duration_hint_sec else max(1.5, est_total)
        scale = target_dur / max(0.5, est_total)

        chunks = []
        word_timings: List[Dict[str, Any]] = []
        cur_t = 0.0
        for idx, word in enumerate(words):
            wd = max(0.10, w_dur * scale)
            gd = max(0.02, gap_dur * scale)
            n_w = max(1, int(wd * sample_rate))
            t = np.linspace(0.0, wd, n_w, endpoint=False)
            f0 = base_pitch * (1.0 + 0.08 * math.sin(idx * 1.3))
            env = np.sin(np.pi * t / max(1e-4, wd)) ** 0.7
            sig = (
                0.55 * np.sin(2.0 * np.pi * f0 * t)
                + 0.28 * np.sin(2.0 * np.pi * (f0 * 2.02) * t)
                + 0.14 * np.sin(2.0 * np.pi * (f0 * 3.05) * t)
            ) * env * 0.35
            chunks.append(sig)
            word_timings.append({
                "text": word,
                "offset_sec": round(cur_t, 3),
                "duration_sec": round(wd, 3),
            })
            cur_t += wd
            n_g = max(1, int(gd * sample_rate))
            chunks.append(np.zeros(n_g, dtype=np.float64))
            cur_t += gd

        full_wave = np.concatenate(chunks)
        pcm = np.clip(full_wave * 32767.0, -32767, 32767).astype(np.int16)
        os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
        with wave.open(out_wav, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(pcm.tobytes())
        return round(len(pcm) / float(sample_rate), 3), word_timings

    @classmethod
    def get_voice_profile(
        cls,
        language: VideoLanguage,
        gender: str = "MALE",
        voice_preset: Optional[str] = None,
    ) -> VoiceProfile:
        """Retrieves optimal neural voice profile for a language, gender, or expressive storyteller preset."""
        if voice_preset:
            if voice_preset in cls.VOICE_CATALOG:
                return cls.VOICE_CATALOG[voice_preset]
            if gender.upper() == "FEMALE":
                f_preset_key = f"{language.value}_female_{voice_preset.lower()}"
                if f_preset_key in cls.VOICE_CATALOG:
                    return cls.VOICE_CATALOG[f_preset_key]
            preset_key = f"{language.value}_{voice_preset.lower()}"
            if preset_key in cls.VOICE_CATALOG:
                return cls.VOICE_CATALOG[preset_key]
        key = f"{language.value}_{gender.lower()}"
        return cls.VOICE_CATALOG.get(key, cls.VOICE_CATALOG["en_male"])

    @classmethod
    def generate_subtitle_cues(cls, scenes: List[SceneSegment], language: VideoLanguage) -> List[SubtitleCue]:
        """Generates synchronized SubtitleCues from scene segments for a given language."""
        cues: List[SubtitleCue] = []
        for s in scenes:
            text = s.spoken_text.get(language.value, "")
            if text:
                cues.append(SubtitleCue(
                    index=s.scene_id,
                    start_time_sec=s.timestamp_start_sec,
                    end_time_sec=s.timestamp_end_sec,
                    text=text,
                ))
        return cues

    @classmethod
    def export_srt_content(cls, cues: List[SubtitleCue]) -> str:
        """Renders complete SRT subtitle file text."""
        return "\n".join(cue.to_srt_entry() for cue in cues)

    @classmethod
    def calculate_ducked_audio_mix(
        cls,
        total_duration_sec: float,
        ducking_profile: Optional[AudioDuckingProfile] = None
    ) -> Dict[str, Any]:
        """
        Calculates mathematical parameters for dynamic background audio ducking.
        """
        prof = ducking_profile or AudioDuckingProfile()
        return {
            "total_duration_sec": total_duration_sec,
            "speech_volume_db": prof.speech_volume_db,
            "music_volume_db": prof.music_volume_db,
            "ducking_floor_db": prof.ducking_floor_db,
            "fade_in_sec": prof.fade_in_duration_sec,
            "fade_out_sec": prof.fade_out_duration_sec,
            "filter_complex_recipe": (
                f"[1:a]volume={prof.music_volume_db}dB,afade=t=in:st=0:d={prof.fade_in_duration_sec},"
                f"afade=t=out:st={total_duration_sec - prof.fade_out_duration_sec}:d={prof.fade_out_duration_sec}[bg];"
                f"[0:a][bg]amix=inputs=2:duration=first[aout]"
            ),
        }

    @staticmethod
    def split_rhetorical_clauses(text: str, max_clauses: int = 5) -> List[Dict[str, Any]]:
        """
        Break narration into natural rhetorical micro-clauses with per-clause prosody shifts
        and dramatic breath gaps (< 260ms, safe below Stage 7's 1.2s dead-air QA threshold).
        """
        raw = re.sub(r"\s+", " ", (text or "").strip())
        if not raw:
            return [{"text": "signal", "rate_shift": 0, "pitch_shift": 0, "volume_shift": 0, "gap_ms": 160, "role": "neutral"}]

        # Protect common abbreviations before clause splitting
        safe = re.sub(r"\b(Dr|Prof|Mr|Mrs|Ms|St|U\.S|e\.g|i\.e)\.", r"\1<DOT>", raw)
        parts = [p.strip() for p in re.split(r"(?<=[—–?!.।:;])\s+", safe) if p.strip()]
        expanded: List[str] = []
        for p in parts:
            words = p.split()
            if len(words) > 15 and "," in p:
                subs = [s.strip() for s in p.split(",") if s.strip()]
                mid = max(1, len(subs) // 2)
                left = ", ".join(subs[:mid]) + ","
                right = ", ".join(subs[mid:])
                expanded.extend([left, right])
            else:
                expanded.append(p)

        # Merge ultra-short fragments so TTS always receives natural multi-word intonation phrases
        merged: List[str] = []
        for chunk in expanded:
            clean_c = chunk.replace("<DOT>", ".").strip()
            if not clean_c:
                continue
            if merged and len(clean_c.split()) < 3:
                merged[-1] = f"{merged[-1]} {clean_c}".strip()
            elif len(merged) >= max_clauses:
                merged[-1] = f"{merged[-1]} {clean_c}".strip()
            else:
                merged.append(clean_c)
        if len(merged) >= 2 and len(merged[0].split()) < 3:
            merged[0] = f"{merged[0]} {merged.pop(1)}".strip()

        results: List[Dict[str, Any]] = []
        total = max(1, len(merged))
        for idx, clause in enumerate(merged):
            low = clause.lower()
            if "?" in clause:
                r_s, p_s, v_s, gap, role = -3, 3, 1, 220, "question_hook"
            elif "—" in clause or "–" in clause or any(
                low.startswith(k) for k in ("yet ", "wait", "but ", "once ", "however", "here is", "पर ", "जबकि", "কিন্তু", "অথচ")
            ):
                r_s, p_s, v_s, gap, role = -4, -2, 1, 190, "contrast_pivot"
            elif idx == total - 1 or "!" in clause:
                r_s, p_s, v_s, gap, role = 2, 2, 2, 150, "punchline"
            else:
                r_s = 2 if idx % 2 else -2
                p_s = 1 if idx % 2 else -1
                v_s, gap, role = 0, 150, "narrative_beat"
            results.append({
                "text": clause,
                "rate_shift": r_s,
                "pitch_shift": p_s,
                "volume_shift": v_s,
                "gap_ms": gap,
                "role": role,
            })
        return results

    @staticmethod
    def _stitch_pcm_clauses_with_fades(
        clause_audio_paths: List[str],
        gap_ms_list: List[int],
        out_wav: str,
        target_sr: int = 24000,
    ) -> Tuple[float, List[float]]:
        """
        Stitch multi-clause WAVs cleanly using 16ms cosine boundary fades and dramatic micro-pauses.
        Returns (total_duration_sec, clause_start_offsets_sec).
        """
        import numpy as np

        segments: List[np.ndarray] = []
        clause_starts: List[float] = []
        cursor_samples = 0
        fade_len = max(8, int(target_sr * 0.016))

        for idx, wpath in enumerate(clause_audio_paths):
            with wave.open(wpath, "rb") as wf:
                n_ch = wf.getnchannels()
                sr = wf.getframerate()
                raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float64) / 32768.0
                if n_ch > 1:
                    raw = raw.reshape(-1, n_ch).mean(axis=1)
                if sr != target_sr and raw.size > 1:
                    x_old = np.linspace(0.0, 1.0, raw.size)
                    x_new = np.linspace(0.0, 1.0, max(1, int(round(raw.size * target_sr / float(sr)))))
                    raw = np.interp(x_new, x_old, raw)

            if raw.size > 2 * fade_len:
                ramp = 0.5 * (1.0 - np.cos(np.pi * np.arange(fade_len) / float(fade_len)))
                raw[:fade_len] *= ramp
                raw[-fade_len:] *= ramp[::-1]

            clause_starts.append(round(cursor_samples / float(target_sr), 4))
            segments.append(raw)
            cursor_samples += raw.size

            if idx < len(clause_audio_paths) - 1:
                g_ms = gap_ms_list[idx] if idx < len(gap_ms_list) else 160
                g_samples = max(1, int(round(target_sr * (max(80, min(350, g_ms)) / 1000.0))))
                segments.append(np.zeros(g_samples, dtype=np.float64))
                cursor_samples += g_samples

        merged = np.concatenate(segments) if segments else np.zeros(int(target_sr * 0.5), dtype=np.float64)
        pcm = np.clip(merged * 32767.0, -32767, 32767).astype(np.int16)
        os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
        with wave.open(out_wav, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(target_sr)
            wf.writeframes(pcm.tobytes())
        return round(len(pcm) / float(target_sr), 4), clause_starts

    @classmethod
    def _try_gemini_tts_wav(
        cls,
        *,
        text: str,
        out_wav: str,
        emotion_tag: str,
        gender: str = "MALE",
    ) -> Optional[float]:
        """Optional Gemini 3.8 Flash TTS backend using verified Current-SDK client.interactions.create."""
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            return None
        try:
            import base64
            from google import genai

            client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
            interactions_api = getattr(client, "interactions", None)
            if interactions_api is None or not callable(getattr(interactions_api, "create", None)):
                return None

            style_map = {
                "curiosity": "Warm engaging documentary host, natural curiosity inflection, slight rise on questions and crisp breathing pause.",
                "tension": "Controlled focused urgency, grounded deep pitch, firm articulation, never rushed.",
                "humor": "Light knowing wry amusement, crisp conversational smile in voice.",
                "awe": "Reflective reverent wonder, slightly slower deliberate cadence.",
                "sadness": "Empathetic measured quiet gravity, gentle drop on final phrase.",
                "relief": "Calm reassuring exhale, steady soothing clarity.",
                "triumph": "Confident uplifting conviction, warm resolute finish.",
            }
            style_desc = style_map.get((emotion_tag or "curiosity").lower(), style_map["curiosity"])
            voice_name = "Charon" if gender.upper() == "MALE" else "Kore"
            interaction = interactions_api.create(
                model="gemini-3.8-flash-tts",
                input=[{
                    "type": "user_input",
                    "content": [{
                        "type": "text",
                        "text": text,
                        "annotations": [{"type": "speech_metadata", "style": style_desc}],
                    }],
                }],
                response_format={"type": "audio"},
                generation_config={"speech_config": [{"voice": voice_name}]},
            )
            out_audio = getattr(interaction, "output_audio", None)
            if out_audio and getattr(out_audio, "data", None):
                audio_bytes = base64.b64decode(out_audio.data)
                os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
                with open(out_wav, "wb") as f:
                    f.write(audio_bytes)
                return cls.probe_audio_duration(out_wav)
        except Exception:
            return None
        return None

    @classmethod
    def synthesize_scene_audio_clip(
        cls,
        *,
        scene_id: int,
        text: str,
        out_dir: str,
        language: VideoLanguage = VideoLanguage.ENGLISH,
        gender: str = "MALE",
        emotion_tag: str = "curiosity",
        personality_voice_trait: str = "",
        tts_backend: str = "auto",
        duration_hint_sec: Optional[float] = None,
        ffmpeg_exe: Optional[str] = None,
        voice_preset: Optional[str] = "human",
        clause_modulation: bool = True,
    ) -> Dict[str, Any]:
        """
        Synthesize natural human-cadence PCM WAV per scene using clause-level pitch/rate modulation,
        micro-breath pauses stitched with cosine crossfades, word timing synchronization, and -16 LUFS loudnorm.
        """
        os.makedirs(out_dir, exist_ok=True)
        exe = ffmpeg_exe
        if not exe:
            try:
                import imageio_ffmpeg
                exe = imageio_ffmpeg.get_ffmpeg_exe()
            except Exception:
                exe = "ffmpeg"

        profile = cls.get_voice_profile(language, gender, voice_preset=voice_preset)
        prosody = cls.resolve_emotion_prosody(profile, emotion_tag=emotion_tag, personality_voice_trait=personality_voice_trait)
        raw_wav = os.path.join(out_dir, f"scene_{scene_id:03d}_raw.wav")
        norm_wav = os.path.join(out_dir, f"scene_{scene_id:03d}_norm.wav")
        word_timings: List[Dict[str, Any]] = []
        backend_used = tts_backend

        clauses = (
            cls.split_rhetorical_clauses(text, max_clauses=3)
            if clause_modulation
            else [{"text": text, "rate_shift": 0, "pitch_shift": 0, "volume_shift": 0, "gap_ms": 0, "role": "single"}]
        )
        base_rate_i = cls._parse_signed_int(prosody["rate"], "%")
        base_pitch_i = cls._parse_signed_int(prosody["pitch"], "Hz")
        base_vol_i = cls._parse_signed_int(prosody["volume"], "%")
        clause_pitches: List[int] = []
        clause_rates: List[int] = []

        if tts_backend == "gemini_tts":
            gem_dur = cls._try_gemini_tts_wav(text=text, out_wav=raw_wav, emotion_tag=emotion_tag, gender=gender)
            if gem_dur and gem_dur > 0.2:
                backend_used = "gemini_tts"
                src_audio = raw_wav
                speech_dur = gem_dur
                clause_pitches.append(base_pitch_i)
                clause_rates.append(base_rate_i)
            else:
                raise RuntimeError(f"Gemini TTS backend unavailable or empty audio for scene {scene_id}")
        elif tts_backend == "synthetic_fixture":
            clause_wavs: List[str] = []
            clause_wt_lists: List[List[Dict[str, Any]]] = []
            gaps: List[int] = []
            total_words = max(1, sum(len(c["text"].split()) for c in clauses))
            for c_idx, c_meta in enumerate(clauses):
                c_wav = os.path.join(out_dir, f"scene_{scene_id:03d}_c{c_idx:02d}.wav")
                c_words = max(1, len(c_meta["text"].split()))
                c_hint = (float(duration_hint_sec) * (c_words / float(total_words))) if duration_hint_sec else None
                c_rate = max(-35, min(35, base_rate_i + int(c_meta["rate_shift"])))
                c_pitch = max(-20, min(20, base_pitch_i + int(c_meta["pitch_shift"])))
                clause_rates.append(c_rate)
                clause_pitches.append(c_pitch)
                _, c_wt = cls.synthesize_deterministic_speech_wav(
                    text=c_meta["text"],
                    out_wav=c_wav,
                    emotion_tag=emotion_tag,
                    duration_hint_sec=c_hint,
                )
                clause_wavs.append(c_wav)
                clause_wt_lists.append(c_wt)
                gaps.append(int(c_meta["gap_ms"]))
            speech_dur, c_starts = cls._stitch_pcm_clauses_with_fades(clause_wavs, gaps, raw_wav)
            for c_idx, c_wt in enumerate(clause_wt_lists):
                start_off = c_starts[c_idx] if c_idx < len(c_starts) else 0.0
                for wt in c_wt:
                    word_timings.append({
                        "text": wt["text"],
                        "offset_sec": round(start_off + float(wt["offset_sec"]), 3),
                        "duration_sec": wt["duration_sec"],
                    })
            src_audio = raw_wav
        else:
            # Default live path: edge-tts with per-clause prosody modulation & WordBoundary synchronization
            import edge_tts

            clause_mp3s: List[str] = []
            clause_wt_raw: List[List[Dict[str, Any]]] = []
            gaps = []

            async def _synth_clause_with_retry(
                c_text: str,
                c_voice: str,
                c_rate: str,
                c_pitch: str,
                c_vol: str,
                fallback_voice: str,
            ) -> Tuple[bytearray, List[Dict[str, Any]], str]:
                spoken_clean = re.sub(r"[—–]+", ", ", c_text).strip()
                spoken_clean = re.sub(r"\s+", " ", spoken_clean)
                attempts = [
                    (spoken_clean, c_voice, c_rate, c_pitch, c_vol, 0.0),
                    (spoken_clean, c_voice, c_rate, c_pitch, c_vol, 0.6),
                    (spoken_clean, c_voice, "+0%", "+0Hz", "+0%", 1.4),
                    (spoken_clean, fallback_voice, c_rate, c_pitch, c_vol, 1.8),
                ]
                last_exc: Optional[Exception] = None
                for a_txt, a_voice, a_r, a_p, a_v, wait_s in attempts:
                    if wait_s > 0.0:
                        await asyncio.sleep(wait_s)
                    try:
                        comm = edge_tts.Communicate(
                            a_txt,
                            voice=a_voice,
                            rate=a_r,
                            pitch=a_p,
                            volume=a_v,
                            boundary="WordBoundary",
                        )
                        buf = bytearray()
                        wt_list: List[Dict[str, Any]] = []
                        async for msg in comm.stream():
                            mtype = msg.get("type")
                            if mtype == "audio":
                                buf.extend(msg.get("data", b""))
                            elif mtype == "WordBoundary":
                                wt_list.append({
                                    "text": str(msg.get("text", "")),
                                    "offset_sec": round(float(msg.get("offset", 0)) / 10_000_000.0, 3),
                                    "duration_sec": round(float(msg.get("duration", 0)) / 10_000_000.0, 3),
                                })
                        if len(buf) >= 100:
                            return buf, wt_list, a_voice
                    except Exception as exc:
                        last_exc = exc
                raise RuntimeError(f"Edge-TTS failed across retries for scene {scene_id}: {last_exc}")

            fallback_voice_map = {
                "en": "en-IN-PrabhatNeural",
                "hi": "hi-IN-MadhurNeural",
                "bn": "bn-IN-BashkarNeural",
                "sa": "hi-IN-MadhurNeural",
            }
            fb_voice = fallback_voice_map.get(language.value, "en-IN-PrabhatNeural")

            async def _synth_all_clauses():
                for c_idx, c_meta in enumerate(clauses):
                    if c_idx > 0:
                        await asyncio.sleep(0.30)
                    c_rate = max(-35, min(35, base_rate_i + int(c_meta["rate_shift"])))
                    c_pitch = max(-20, min(20, base_pitch_i + int(c_meta["pitch_shift"])))
                    c_vol = max(-20, min(20, base_vol_i + int(c_meta["volume_shift"])))
                    clause_rates.append(c_rate)
                    clause_pitches.append(c_pitch)
                    c_mp3 = os.path.join(out_dir, f"scene_{scene_id:03d}_c{c_idx:02d}.mp3")
                    audio_buf, c_wt, used_v = await _synth_clause_with_retry(
                        c_meta["text"],
                        prosody["voice_id"],
                        f"{c_rate:+d}%",
                        f"{c_pitch:+d}Hz",
                        f"{c_vol:+d}%",
                        fb_voice,
                    )
                    prosody["voice_id"] = used_v
                    with open(c_mp3, "wb") as f:
                        f.write(audio_buf)
                    clause_mp3s.append(c_mp3)
                    clause_wt_raw.append(c_wt)
                    gaps.append(int(c_meta["gap_ms"]))

            asyncio.run(_synth_all_clauses())
            clause_wavs_decoded: List[str] = []
            for c_idx, c_mp3 in enumerate(clause_mp3s):
                c_wav = os.path.join(out_dir, f"scene_{scene_id:03d}_c{c_idx:02d}.wav")
                dec = subprocess.run(
                    [exe, "-y", "-i", c_mp3, "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", c_wav],
                    capture_output=True, text=True,
                )
                if dec.returncode != 0 or not os.path.exists(c_wav):
                    raise RuntimeError(f"Clause decode failed for scene {scene_id}: {dec.stderr[-250:]}")
                clause_wavs_decoded.append(c_wav)

            speech_dur, c_starts = cls._stitch_pcm_clauses_with_fades(clause_wavs_decoded, gaps, raw_wav)
            for c_idx, c_wt in enumerate(clause_wt_raw):
                start_off = c_starts[c_idx] if c_idx < len(c_starts) else 0.0
                if c_wt:
                    for wt in c_wt:
                        word_timings.append({
                            "text": wt["text"],
                            "offset_sec": round(start_off + float(wt["offset_sec"]), 3),
                            "duration_sec": wt["duration_sec"],
                        })
                else:
                    # Fallback timing if Edge emitted empty boundaries on Indic script clause
                    c_end = c_starts[c_idx + 1] if (c_idx + 1) < len(c_starts) else speech_dur
                    c_span = max(0.3, c_end - start_off - (gaps[c_idx] / 1000.0 if c_idx < len(gaps) else 0.0))
                    c_words = [w for w in clauses[c_idx]["text"].split() if w.strip()]
                    if c_words:
                        step = c_span / len(c_words)
                        for wi, wtxt in enumerate(c_words):
                            word_timings.append({
                                "text": wtxt,
                                "offset_sec": round(start_off + wi * step, 3),
                                "duration_sec": round(step, 3),
                            })
            backend_used = "edge_tts"
            src_audio = raw_wav

        # Fallback word timing distribution if backend emitted empty boundaries
        if not word_timings and speech_dur > 0:
            words = [w for w in (text or "").split() if w.strip()]
            if words:
                step = speech_dur / len(words)
                word_timings = [
                    {"text": w, "offset_sec": round(i * step, 3), "duration_sec": round(step, 3)}
                    for i, w in enumerate(words)
                ]

        # Per-scene broadcast chest-bass EQ + presence + gentle compressor + -16 LUFS loudnorm
        from .acoustic_mastering import AcousticMasteringEngine
        pause_sec = round(min(0.50, prosody["pause_after_ms"] / 1000.0), 3)
        norm_filter = AcousticMasteringEngine.build_voice_eq_filter(pause_sec, enable_bass_eq=True)
        cmd = [
            exe, "-y",
            "-i", src_audio,
            "-af", norm_filter,
            "-ar", "44100",
            "-ac", "2",
            "-c:a", "pcm_s16le",
            norm_wav,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not os.path.exists(norm_wav):
            raise RuntimeError(f"Scene {scene_id} loudness normalization failed: {res.stderr[-300:]}")

        final_dur = cls.probe_audio_duration(norm_wav, ffmpeg_exe=exe)
        return {
            "scene_number": scene_id,
            "voice_id": prosody["voice_id"],
            "prosody": prosody,
            "emotion_tag": emotion_tag,
            "backend_used": backend_used,
            "modulation_enabled": clause_modulation,
            "clause_count": len(clauses),
            "pitch_span_hz": (max(clause_pitches) - min(clause_pitches)) if clause_pitches else 0,
            "rate_span_pct": (max(clause_rates) - min(clause_rates)) if clause_rates else 0,
            "raw_audio_path": src_audio,
            "normalized_wav_path": norm_wav,
            "speech_duration_sec": speech_dur,
            "duration_sec": final_dur,
            "word_timings": word_timings,
        }

    @classmethod
    def build_word_chunked_cues(
        cls,
        timing_entries: List[Dict[str, Any]],
        words_per_cue: int = 6,
    ) -> List[SubtitleCue]:
        """Group word-level audio timestamps cleanly into readable 4-6 word caption cues."""
        cues: List[SubtitleCue] = []
        cue_idx = 1
        for entry in timing_entries:
            base_start = float(entry.get("start_sec", 0.0))
            scene_end = float(entry.get("end_sec", base_start + float(entry.get("duration_sec", 0.0))))
            wt = entry.get("word_timings") or []
            if wt:
                for i in range(0, len(wt), max(1, words_per_cue)):
                    grp = wt[i:i + words_per_cue]
                    txt = " ".join(str(x.get("text", "")).strip() for x in grp if str(x.get("text", "")).strip())
                    if not txt:
                        continue
                    s_t = base_start + float(grp[0].get("offset_sec", 0.0))
                    last_end = base_start + float(grp[-1].get("offset_sec", 0.0)) + max(0.25, float(grp[-1].get("duration_sec", 0.3)))
                    e_t = min(scene_end, max(s_t + 0.35, last_end))
                    cues.append(SubtitleCue(index=cue_idx, start_time_sec=round(s_t, 3), end_time_sec=round(e_t, 3), text=txt))
                    cue_idx += 1
            else:
                txt = str(entry.get("narration_text", "")).strip()
                if txt and scene_end > base_start:
                    cues.append(SubtitleCue(index=cue_idx, start_time_sec=round(base_start, 3), end_time_sec=round(scene_end, 3), text=txt))
                    cue_idx += 1
        return cues

    @classmethod
    def export_ass_content(
        cls,
        cues: List[SubtitleCue],
        width: int = 1920,
        height: int = 1080,
        font_name: str = "Nirmala UI",
        highlight_keywords: bool = True,
    ) -> str:
        """Render Indic-safe ASS subtitle script with kinetic gold keyword highlighting."""
        def _ass_time(sec: float) -> str:
            sec = max(0.0, float(sec))
            h = int(sec // 3600)
            m = int((sec % 3600) // 60)
            s = int(sec % 60)
            cs = int(round((sec - int(sec)) * 100))
            if cs >= 100:
                cs = 99
            return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

        salient_triggers = (
            "wait", "secret", "hidden", "truth", "paradox", "illusion", "break", "never",
            "why", "how", "gold", "tariff", "inflation", "shatter", "resilient", "control",
            "कैसे", "असली", "सत्य", "खतरा", "क्यों", "কীভাবে", "আসল", "গোপন", "सत्यम्", "कथम्",
        )

        font_size = max(28, int(min(width, height) * 0.046))
        margin_v = max(48, int(height * 0.08))
        header = "\n".join([
            "[Script Info]",
            "ScriptType: v4.00+",
            f"PlayResX: {width}",
            f"PlayResY: {height}",
            "WrapStyle: 0",
            "",
            "[V4+ Styles]",
            "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
            f"Style: Default,{font_name},{font_size},&H00FFFFFF,&H0000D7FF,&H00000000,&H990A0F1C,-1,0,0,0,100,100,0,0,4,2,1,2,48,48,{margin_v},1",
            "",
            "[Events]",
            "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
        ])
        events = []
        for cue in cues:
            clean_txt = cue.text.replace("\n", " ").replace("{", "(").replace("}", ")")
            if highlight_keywords:
                words = clean_txt.split()
                hi_count = 0
                styled_words: List[str] = []
                longest_idx = max(range(len(words)), key=lambda i: len(words[i])) if words else -1
                for w_i, w_tok in enumerate(words):
                    w_low = w_tok.lower().strip(".,!?—:;\"'")
                    is_salient = (
                        bool(re.search(r"\d", w_tok))
                        or any(trig in w_low for trig in salient_triggers)
                        or (hi_count == 0 and w_i == longest_idx and len(w_low) >= 6)
                    )
                    if is_salient and hi_count < 2:
                        styled_words.append(f"{{\\c&H0000D7FF&\\b1}}{w_tok}{{\\c&H00FFFFFF&}}")
                        hi_count += 1
                    else:
                        styled_words.append(w_tok)
                clean_txt = " ".join(styled_words)
            events.append(f"Dialogue: 0,{_ass_time(cue.start_time_sec)},{_ass_time(cue.end_time_sec)},Default,,0,0,0,,{clean_txt}")
        return header + "\n" + "\n".join(events) + "\n"
