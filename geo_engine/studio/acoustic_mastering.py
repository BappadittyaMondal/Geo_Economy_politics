"""
Studio Acoustic Mastering Engine:
Provides warm chest-bass broadcast vocal EQ chains, emotion-adaptive multi-chord
underscore synthesis, and drift-free continuous PCM speech assembly.
"""

from __future__ import annotations

import os
import wave
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np


EMOTION_CHORD_MAP: Dict[str, Dict[str, Any]] = {
    "curiosity": {"freqs": (73.42, 110.00, 174.61, 220.00), "pulse_hz": 0.35, "gain": 0.16},
    "tension": {"freqs": (55.00, 82.41, 116.54, 164.81), "pulse_hz": 1.65, "gain": 0.19},
    "humor": {"freqs": (98.00, 146.83, 246.94, 293.66), "pulse_hz": 1.25, "gain": 0.14},
    "awe": {"freqs": (65.41, 130.81, 196.00, 293.66), "pulse_hz": 0.18, "gain": 0.18},
    "sadness": {"freqs": (61.74, 92.50, 146.83, 185.00), "pulse_hz": 0.15, "gain": 0.14},
    "relief": {"freqs": (73.42, 110.00, 185.00, 246.94), "pulse_hz": 0.25, "gain": 0.15},
    "triumph": {"freqs": (82.41, 123.47, 207.65, 246.94), "pulse_hz": 0.85, "gain": 0.18},
}


class AcousticMasteringEngine:
    """Broadcast vocal warmth EQ, mood-adaptive BGM scoring, and zero-drift PCM stitching."""

    @staticmethod
    def build_voice_eq_filter(pause_sec: float, enable_bass_eq: bool = True) -> str:
        """
        Return FFmpeg audio filter adding chest-bass resonance (~115Hz), presence clarity (~3.2kHz),
        gentle broadcast compression, -16 LUFS loudnorm, and bounded breathing tail.
        """
        p_sec = round(max(0.0, min(0.50, float(pause_sec))), 3)
        if not enable_bass_eq:
            return f"loudnorm=I=-16:TP=-1.5:LRA=7,apad=pad_dur={p_sec}"
        return (
            "highpass=f=68,"
            "equalizer=f=115:width_type=o:width=1.2:g=3.5,"
            "equalizer=f=3200:width_type=o:width=1.0:g=1.6,"
            "acompressor=threshold=-18dB:ratio=2.4:attack=15:release=180,"
            f"loudnorm=I=-16:TP=-1.5:LRA=7,apad=pad_dur={p_sec}"
        )

    @classmethod
    def synthesize_mood_adaptive_bgm(
        cls,
        duration_sec: float,
        out_wav: str,
        timeline_segments: Optional[Sequence[Dict[str, Any]]] = None,
        sfx_events: Optional[Sequence[Dict[str, Any]]] = None,
        sample_rate: int = 44100,
    ) -> str:
        """
        Render warm mood-adaptive harmonic underscore whose chords shift smoothly cleanly across
        scene emotions rather than repeating one flat tone for the whole video.
        """
        dur = max(1.0, float(duration_sec))
        n = int(dur * sample_rate)
        t = np.linspace(0.0, dur, n, endpoint=False)
        pad = np.zeros(n, dtype=np.float64)

        segs = list(timeline_segments or [])
        if not segs:
            segs = [{"start_sec": 0.0, "end_sec": dur, "emotion_tag": "curiosity"}]

        for seg in segs:
            s_t = max(0.0, float(seg.get("start_sec", 0.0)))
            e_t = min(dur, float(seg.get("end_sec", dur)))
            if e_t <= s_t:
                continue
            i0 = max(0, int(s_t * sample_rate))
            i1 = min(n, int(e_t * sample_rate))
            m = i1 - i0
            if m <= 4:
                continue
            spec = EMOTION_CHORD_MAP.get(str(seg.get("emotion_tag", "curiosity")).lower(), EMOTION_CHORD_MAP["curiosity"])
            ts = t[i0:i1]
            lfo = 0.65 + 0.35 * np.sin(2.0 * np.pi * float(spec["pulse_hz"]) * ts)
            freqs = spec["freqs"]
            chunk = (
                0.46 * np.sin(2.0 * np.pi * freqs[0] * ts)
                + 0.28 * np.sin(2.0 * np.pi * freqs[1] * ts)
                + 0.16 * np.sin(2.0 * np.pi * freqs[2] * ts) * lfo
                + 0.10 * np.sin(2.0 * np.pi * freqs[3] * ts) * lfo
            ) * float(spec["gain"])
            xf = min(m // 3, int(0.18 * sample_rate))
            if xf > 2:
                ramp = 0.5 * (1.0 - np.cos(np.pi * np.arange(xf) / float(xf)))
                chunk[:xf] *= ramp
                chunk[-xf:] *= ramp[::-1]
            pad[i0:i1] += chunk

        fade_n = min(n // 4, int(0.8 * sample_rate))
        if fade_n > 0:
            pad[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
            pad[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)

        for ev in (sfx_events or []):
            t0 = max(0.0, min(dur - 0.1, float(ev.get("time_sec", 0.0))))
            emo = str(ev.get("emotion_tag", "curiosity")).lower()
            idx0 = int(t0 * sample_rate)
            sfx_d = 0.38
            m = min(n - idx0, int(sfx_d * sample_rate))
            if m <= 10:
                continue
            ts = np.linspace(0.0, sfx_d, m, endpoint=False)
            decay = np.exp(-ts * 9.0)
            if emo in ("tension", "triumph"):
                hit = (0.72 * np.sin(2.0 * np.pi * 62.0 * ts * np.exp(-ts * 1.1)) + 0.22 * np.sin(2.0 * np.pi * 330.0 * ts)) * decay * 0.28
            elif emo in ("awe", "relief"):
                hit = (0.5 * np.sin(2.0 * np.pi * 440.0 * ts) + 0.5 * np.sin(2.0 * np.pi * 659.25 * ts)) * decay * 0.20
            else:
                hit = np.sin(2.0 * np.pi * (260.0 + 180.0 * ts) * ts) * decay * 0.18
            pad[idx0:idx0 + m] += hit

        pcm = np.clip(pad * 32767.0, -32767, 32767).astype(np.int16)
        stereo = np.column_stack([pcm, pcm]).flatten()
        os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
        with wave.open(out_wav, "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(stereo.tobytes())
        return out_wav

    @staticmethod
    def build_continuous_speech_master(
        scene_wav_slots: Sequence[Tuple[str, float]],
        out_wav: str,
        intro_silence_sec: float = 0.0,
        outro_silence_sec: float = 0.0,
        sample_rate: int = 44100,
    ) -> str:
        """
        Stitch scene WAVs into one sample-exact continuous stereo PCM master aligned to actual clip durations,
        preventing cumulative per-clip AAC frame-padding drift over long-form renders.
        """
        chunks: List[np.ndarray] = []
        if intro_silence_sec > 0.0:
            chunks.append(np.zeros((int(round(intro_silence_sec * sample_rate)), 2), dtype=np.int16))

        for wav_path, slot_dur_sec in scene_wav_slots:
            target_n = max(1, int(round(max(0.1, float(slot_dur_sec)) * sample_rate)))
            arr = np.zeros((target_n, 2), dtype=np.int16)
            if wav_path and os.path.exists(wav_path):
                with wave.open(wav_path, "rb") as wf:
                    n_ch = wf.getnchannels()
                    raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
                    if n_ch == 1:
                        stereo = np.column_stack([raw, raw])
                    else:
                        stereo = raw.reshape(-1, n_ch)[:, :2]
                    take = min(target_n, stereo.shape[0])
                    arr[:take, :] = stereo[:take, :]
            chunks.append(arr)

        if outro_silence_sec > 0.0:
            chunks.append(np.zeros((int(round(outro_silence_sec * sample_rate)), 2), dtype=np.int16))

        full = np.vstack(chunks) if chunks else np.zeros((sample_rate, 2), dtype=np.int16)
        os.makedirs(os.path.dirname(os.path.abspath(out_wav)), exist_ok=True)
        with wave.open(out_wav, "wb") as wf:
            wf.setnchannels(2)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(full.tobytes())
        return out_wav
