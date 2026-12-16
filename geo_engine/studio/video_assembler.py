"""
Autonomous Sovereign Video Studio: Video Assembly & Rendering Orchestrator.
Compiles scene assets, Ken Burns motion, subtitles, and multi-track audio into
production-ready MP4 packages with multi-language switching for YouTube & Facebook.
"""

from enum import Enum
from dataclasses import dataclass, field
from typing import Dict, Any, List, Optional
from .script_architect import (
    VideoLanguage,
    VideoPresentationMode,
    VideoScriptPackage,
    ScriptArchitect,
)
from .voice_synthesizer import (
    MultilingualVoiceSynthesizer,
    AudioDuckingProfile,
)


class AspectRatio(str, Enum):
    """Target video framing aspect ratios."""
    LANDSCAPE_16_9 = "16:9"     # YouTube standard (1920x1080)
    PORTRAIT_9_16 = "9:16"       # YouTube Shorts / Instagram / FB Reels (1080x1920)
    SQUARE_1_1 = "1:1"           # Social media feed (1080x1080)


@dataclass
class VideoRenderSpec:
    """Technical video rendering parameters."""
    aspect_ratio: AspectRatio = AspectRatio.LANDSCAPE_16_9
    resolution_width: int = 1920
    resolution_height: int = 1080
    fps: int = 30
    video_codec: str = "libx264"
    audio_codec: str = "aac"
    enable_subtitles: bool = True
    crf: int = 21  # Constant Rate Factor for crisp broadcast quality

    def to_dict(self) -> Dict[str, Any]:
        return {
            "aspect_ratio": self.aspect_ratio.value,
            "resolution_width": self.resolution_width,
            "resolution_height": self.resolution_height,
            "fps": self.fps,
            "video_codec": self.video_codec,
            "audio_codec": self.audio_codec,
            "enable_subtitles": self.enable_subtitles,
            "crf": self.crf,
        }


@dataclass
class RenderJobManifest:
    """Complete executable rendering manifest for FFmpeg or local video backends."""
    manifest_id: str
    package_id: str
    spec: VideoRenderSpec
    total_scenes: int
    duration_sec: float
    audio_track_languages: List[str]
    subtitles_by_language: Dict[str, str]
    multi_audio_mux_command: str
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "manifest_id": self.manifest_id,
            "package_id": self.package_id,
            "spec": self.spec.to_dict(),
            "total_scenes": self.total_scenes,
            "duration_sec": self.duration_sec,
            "audio_track_languages": self.audio_track_languages,
            "subtitles_by_language": self.subtitles_by_language,
            "multi_audio_mux_command": self.multi_audio_mux_command,
            "metadata": self.metadata,
        }


class VideoAssembler:
    """Orchestrates asset concatenation, motion graphics, and audio multiplexing."""

    @staticmethod
    def get_ffmpeg_exe() -> str:
        """Resolve bundled imageio_ffmpeg binary or fall back to PATH ffmpeg."""
        try:
            import imageio_ffmpeg
            return imageio_ffmpeg.get_ffmpeg_exe()
        except Exception:
            return "ffmpeg"

    @classmethod
    def probe_media_info(cls, media_path: str) -> Dict[str, Any]:
        """Inspect media stream metadata via ffmpeg -i stderr (no ffprobe dependency)."""
        import os
        import re
        import subprocess

        info: Dict[str, Any] = {
            "exists": os.path.exists(media_path),
            "duration_sec": 0.0,
            "width": 0,
            "height": 0,
            "fps": 0.0,
            "has_video": False,
            "has_audio": False,
        }
        if not info["exists"]:
            return info

        ffmpeg_exe = cls.get_ffmpeg_exe()
        res = subprocess.run([ffmpeg_exe, "-i", media_path], capture_output=True, text=True)
        stderr = res.stderr or ""
        dm = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", stderr)
        if dm:
            info["duration_sec"] = round(
                int(dm.group(1)) * 3600 + int(dm.group(2)) * 60 + float(dm.group(3)), 3
            )
        vm = re.search(r"Stream #.*Video:.*?,\s*(\d{3,4})x(\d{3,4})(?:[\s,\[].*?(\d+(?:\.\d+)?)\s*fps)?", stderr)
        if vm:
            info["has_video"] = True
            info["width"] = int(vm.group(1))
            info["height"] = int(vm.group(2))
            if vm.group(3):
                info["fps"] = float(vm.group(3))
        if re.search(r"Stream #.*Audio:", stderr):
            info["has_audio"] = True
        return info

    @classmethod
    def build_render_manifest(
        cls,
        script_package: VideoScriptPackage,
        spec: Optional[VideoRenderSpec] = None,
    ) -> RenderJobManifest:
        """
        Builds the complete render manifest and multi-audio FFmpeg recipes.
        """
        render_spec = spec or VideoRenderSpec()
        manifest_id = "MNF-" + script_package.package_id[4:]

        # Build subtitle SRT files for each language
        subtitles: Dict[str, str] = {}
        for lang in script_package.supported_languages:
            cues = MultilingualVoiceSynthesizer.generate_subtitle_cues(script_package.scenes, lang)
            subtitles[lang.value] = MultilingualVoiceSynthesizer.export_srt_content(cues)

        # Build FFmpeg multi-track audio multiplexing command recipe
        # Enables YouTube's native Multi-Language Audio Track feature!
        lang_codes = [l.value for l in script_package.supported_languages]
        
        # Audio mapping flags: -map 0:v -map 1:a -map 2:a ...
        map_args = ["-map 0:v"]
        meta_args = []
        for idx, l_code in enumerate(lang_codes, start=1):
            map_args.append(f"-map {idx}:a")
            meta_args.append(f"-metadata:s:a:{idx-1} language={l_code}")
            meta_args.append(f"-metadata:s:a:{idx-1} title=\"{l_code.upper()}\"")

        # Subtitle stream mapping if enabled
        sub_inputs = []
        sub_maps = []
        sub_metas = []
        if render_spec.enable_subtitles:
            sub_start_idx = len(lang_codes) + 1
            for s_idx, l_code in enumerate(lang_codes):
                sub_inputs.append(f"-i subtitles_{l_code}.srt")
                sub_maps.append(f"-map {sub_start_idx + s_idx}:s")
                sub_metas.append(f"-metadata:s:s:{s_idx} language={l_code}")
                sub_metas.append(f"-metadata:s:s:{s_idx} title=\"{l_code.upper()}_SUB\"")

        input_files = ["-i video_base.mp4"] + [f"-i audio_{l}.mp3" for l in lang_codes] + sub_inputs
        sub_codec_arg = "-c:s mov_text " if render_spec.enable_subtitles else ""
        all_maps = " ".join(map_args + sub_maps)
        all_metas = " ".join(meta_args + sub_metas)

        clean_title = script_package.title.replace('"', '\\"') if script_package.title else ""
        title_meta = f'-metadata title="{clean_title}" ' if clean_title else ""

        mux_cmd = (
            f"ffmpeg -y {' '.join(input_files)} "
            f"{all_maps} -c:v copy -c:a aac {sub_codec_arg}"
            f"{all_metas} {title_meta}output_multiaudio_{manifest_id}.mp4"
        )

        return RenderJobManifest(
            manifest_id=manifest_id,
            package_id=script_package.package_id,
            spec=render_spec,
            total_scenes=len(script_package.scenes),
            duration_sec=float(script_package.target_duration_sec),
            audio_track_languages=lang_codes,
            subtitles_by_language=subtitles,
            multi_audio_mux_command=mux_cmd,
            metadata={
                "title": script_package.title,
                "presentation_mode": script_package.presentation_mode.value,
                "domain": script_package.metadata.get("domain", "GENERAL"),
            }
        )

    @classmethod
    def generate_execution_scripts(
        cls,
        manifest: RenderJobManifest,
        script_package: VideoScriptPackage,
        output_dir: str = "studio_output",
    ) -> Dict[str, str]:
        """
        Generates automated batch and PowerShell execution scripts to run Edge-TTS and FFmpeg.
        """
        import os
        import json

        os.makedirs(output_dir, exist_ok=True)

        # 1. Export language scripts
        script_files = {}
        for lang in script_package.supported_languages:
            l_code = lang.value
            full_text = "\n".join(
                s.spoken_text.get(l_code, "") for s in script_package.scenes if s.spoken_text.get(l_code)
            )
            script_path = os.path.join(output_dir, f"script_{l_code}.txt")
            with open(script_path, "w", encoding="utf-8") as f:
                f.write(full_text)
            script_files[l_code] = script_path

        # 2. Export SRT files
        for l_code, srt_content in manifest.subtitles_by_language.items():
            srt_path = os.path.join(output_dir, f"subtitles_{l_code}.srt")
            with open(srt_path, "w", encoding="utf-8") as f:
                f.write(srt_content)

        # 3. Save manifest json
        manifest_path = os.path.join(output_dir, "render_manifest.json")
        with open(manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest.to_dict(), f, indent=2, ensure_ascii=False)

        # 4. Generate Windows Batch Script (.bat)
        bat_lines = [
            "@echo off",
            "chcp 65001 > nul",
            f"echo ===================================================================",
            f"echo SOVEREIGN VIDEO STUDIO: RENDERING {manifest.manifest_id}",
            f"echo ===================================================================",
            "",
            "if not exist video_base.mp4 (",
            "    echo [0/5] Compiling visual scene plates and video_base.mp4 via Geo Engine...",
            f"    py -3.14 -m geo_engine.cli studio script_en.txt --cinema --render --output-dir .",
            ")",
            "",
            "echo [1/5] Synthesizing English neural voiceover via Edge-TTS...",
            f"edge-tts --voice en-IN-PrabhatNeural --file script_en.txt --write-media audio_en.mp3",
            "",
            "echo [2/5] Synthesizing Hindi neural voiceover via Edge-TTS...",
            f"edge-tts --voice hi-IN-MadhurNeural --file script_hi.txt --write-media audio_hi.mp3",
            "",
            "echo [3/5] Synthesizing Bengali neural voiceover via Edge-TTS...",
            f"edge-tts --voice bn-IN-BashkarNeural --file script_bn.txt --write-media audio_bn.mp3",
            "",
            "echo [4/5] Synthesizing Sanskrit neural voiceover via Edge-TTS...",
            f"edge-tts --voice hi-IN-MadhurNeural --rate=-8% --file script_sa.txt --write-media audio_sa.mp3",
            "",
            "echo [5/5] Executing multi-track audio multiplexing with FFmpeg...",
            manifest.multi_audio_mux_command,
            "",
            f"echo [SUCCESS] Video render completed: output_multiaudio_{manifest.manifest_id}.mp4",
        ]
        bat_path = os.path.join(output_dir, "render_video.bat")
        with open(bat_path, "w", encoding="utf-8") as f:
            f.write("\n".join(bat_lines))

        # 5. Generate PowerShell Script (.ps1)
        ps_lines = [
            "$OutputEncoding = [Console]::OutputEncoding = [Text.Encoding]::UTF8",
            f"Write-Host '== SOVEREIGN VIDEO STUDIO: RENDERING {manifest.manifest_id} ==' -ForegroundColor Cyan",
            "",
            "if (-not (Test-Path 'video_base.mp4')) {",
            "    Write-Host '[0/5] Compiling visual scene plates and video_base.mp4 via Geo Engine...' -ForegroundColor Cyan",
            f"    py -3.14 -m geo_engine.cli studio script_en.txt --cinema --render --output-dir .",
            "}",
            "",
            "Write-Host '[1/5] Synthesizing English neural audio...' -ForegroundColor Yellow",
            "edge-tts --voice en-IN-PrabhatNeural --file script_en.txt --write-media audio_en.mp3",
            "",
            "Write-Host '[2/5] Synthesizing Hindi neural audio...' -ForegroundColor Yellow",
            "edge-tts --voice hi-IN-MadhurNeural --file script_hi.txt --write-media audio_hi.mp3",
            "",
            "Write-Host '[3/5] Synthesizing Bengali neural audio...' -ForegroundColor Yellow",
            "edge-tts --voice bn-IN-BashkarNeural --file script_bn.txt --write-media audio_bn.mp3",
            "",
            "Write-Host '[4/5] Synthesizing Sanskrit neural audio...' -ForegroundColor Yellow",
            "edge-tts --voice hi-IN-MadhurNeural --rate='-8%' --file script_sa.txt --write-media audio_sa.mp3",
            "",
            "Write-Host '[5/5] Multiplexing multi-language audio with FFmpeg...' -ForegroundColor Yellow",
            manifest.multi_audio_mux_command,
            "",
            "Write-Host '[SUCCESS] Broadcast package ready!' -ForegroundColor Green",
        ]
        ps_path = os.path.join(output_dir, "render_video.ps1")
        with open(ps_path, "w", encoding="utf-8") as f:
            f.write("\n".join(ps_lines))

        return {
            "output_dir": output_dir,
            "bat_script": bat_path,
            "ps_script": ps_path,
            "manifest_json": manifest_path,
        }

    @classmethod
    def render_complete_mp4(
        cls,
        script_package: VideoScriptPackage,
        manifest: RenderJobManifest,
        output_dir: str,
        voice_language: str = "en",
    ) -> Dict[str, Any]:
        """
        Executes end-to-end local binary compilation of the complete broadcast MP4:
        1. Renders 1080p visual plates for each scene via LocalFrameRenderer.
        2. Synthesizes neural audio via Edge-TTS (or silent audio track fallback).
        3. Encodes each scene clip with FFmpeg (libx264, yuv420p, aac).
        4. Concatenates scene clips into video_base.mp4.
        5. Multiplexes final audio tracks into output_master_cinema.mp4.
        """
        import os
        import asyncio
        import subprocess
        import pathlib
        from .frame_renderer import LocalFrameRenderer

        os.makedirs(output_dir, exist_ok=True)
        slides_dir = os.path.join(output_dir, "slides")
        clips_dir = os.path.join(output_dir, "clips")
        os.makedirs(slides_dir, exist_ok=True)
        os.makedirs(clips_dir, exist_ok=True)

        # Locate FFmpeg binary
        ffmpeg_exe = cls.get_ffmpeg_exe()
        render_w = int(getattr(manifest.spec, "resolution_width", 1920) or 1920)
        render_h = int(getattr(manifest.spec, "resolution_height", 1080) or 1080)
        render_fps = int(getattr(manifest.spec, "fps", 30) or 30)

        # Ensure subtitle SRT files exist prior to muxing if enable_subtitles is requested
        for l_code, srt_content in (manifest.subtitles_by_language or {}).items():
            srt_path = os.path.join(output_dir, f"subtitles_{l_code}.srt")
            if not os.path.exists(srt_path):
                with open(srt_path, "w", encoding="utf-8") as sf:
                    sf.write(srt_content)

        # Resolve VoiceProfile accurately for primary narration track
        lang_enum = next((l for l in script_package.supported_languages if l.value == voice_language), VideoLanguage.ENGLISH)
        primary_vp = MultilingualVoiceSynthesizer.get_voice_profile(lang_enum, "MALE")

        clip_paths = []
        scenes = script_package.scenes
        aspect = manifest.spec.aspect_ratio.value if hasattr(manifest.spec.aspect_ratio, 'value') else str(manifest.spec.aspect_ratio)

        for idx, scene in enumerate(scenes, start=1):
            slide_path = os.path.join(slides_dir, f"slide_{idx:02d}.png")
            clip_path = os.path.join(clips_dir, f"clip_{idx:02d}.mp4")
            audio_path = os.path.join(clips_dir, f"audio_{idx:02d}.mp3")

            # 1. Render Graphic Plate
            LocalFrameRenderer.render_scene_slide(
                scene=scene,
                scene_idx=idx,
                total_scenes=len(scenes),
                out_path=slide_path,
                topic=script_package.topic,
                aspect_ratio=aspect,
                resolution=f"{render_w}x{render_h}",
            )

            # 2. Synthesize Audio for this scene using exact VoiceProfile
            spoken_line = scene.spoken_text.get(voice_language, "") or scene.spoken_text.get("en", "")
            duration_sec = max(3.0, round(scene.timestamp_end_sec - scene.timestamp_start_sec, 2))

            audio_ready = False
            if spoken_line:
                try:
                    import edge_tts
                    async def _gen_speech():
                        comm = edge_tts.Communicate(
                            spoken_line,
                            primary_vp.voice_id,
                            rate=primary_vp.rate,
                            pitch=primary_vp.pitch,
                        )
                        await comm.save(audio_path)
                    asyncio.run(_gen_speech())
                    if os.path.exists(audio_path) and os.path.getsize(audio_path) > 100:
                        audio_ready = True
                except Exception:
                    audio_ready = False

            if not audio_ready:
                # Fallback to local audio synthesis via FFmpeg anullsrc (legacy offline mode)
                fallback_cmd = [
                    ffmpeg_exe, "-y",
                    "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                    "-t", str(duration_sec),
                    "-c:a", "libmp3lame", audio_path
                ]
                res_fb = subprocess.run(fallback_cmd, capture_output=True)
                if res_fb.returncode != 0:
                    fallback_cmd_alt = [
                        ffmpeg_exe, "-y",
                        "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                        "-t", str(duration_sec),
                        audio_path
                    ]
                    subprocess.run(fallback_cmd_alt, capture_output=True)

            # 3. Stitch Slide and Audio into Scene Clip with Aspect-Aware Ken Burns Motion
            cam = scene.camera_motion.lower()
            fps = render_fps
            num_frames = max(fps, int(duration_sec * fps))

            if "push" in cam or "zoom" in cam:
                vf_filter = (
                    f"zoompan=z='min(zoom+0.0008,1.15)':d={num_frames}:"
                    f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={render_w}x{render_h}:fps={fps}"
                )
            elif "tilt" in cam or "up" in cam:
                vf_filter = (
                    f"zoompan=z=1.12:d={num_frames}:"
                    f"x='iw/2-(iw/zoom/2)':y='(1-on/{num_frames})*(ih-ih/zoom)':s={render_w}x{render_h}:fps={fps}"
                )
            elif "pan" in cam or "right" in cam:
                vf_filter = (
                    f"zoompan=z=1.12:d={num_frames}:"
                    f"x='(on/{num_frames})*(iw-iw/zoom)':y='ih/2-(ih/zoom/2)':s={render_w}x{render_h}:fps={fps}"
                )
            else:
                vf_filter = (
                    f"zoompan=z='min(zoom+0.0005,1.10)':d={num_frames}:"
                    f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={render_w}x{render_h}:fps={fps}"
                )

            clip_cmd = [
                ffmpeg_exe, "-y",
                "-i", slide_path,
                "-i", audio_path,
                "-vf", vf_filter,
                "-c:v", "libx264",
                "-preset", "veryfast",
                "-c:a", "aac",
                "-b:a", "192k",
                "-pix_fmt", "yuv420p",
                "-shortest",
                clip_path
            ]
            res = subprocess.run(clip_cmd, capture_output=True)
            if res.returncode == 0 and os.path.exists(clip_path):
                clip_paths.append(clip_path)

        if not clip_paths:
            return {"status": "RENDER_FAILED", "error": "No clips generated"}

        # 4. Concatenate into video_base.mp4
        concat_list_path = os.path.join(clips_dir, "concat_list.txt")
        with open(concat_list_path, "w", encoding="utf-8") as f:
            for c in clip_paths:
                f.write(f"file '{pathlib.Path(c).resolve().as_posix()}'\n")

        video_base_path = os.path.join(output_dir, "video_base.mp4")
        concat_cmd = [
            ffmpeg_exe, "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", concat_list_path,
            "-c", "copy",
            video_base_path
        ]
        subprocess.run(concat_cmd, capture_output=True)

        final_master_path = os.path.join(output_dir, f"output_multiaudio_{manifest.manifest_id}.mp4")

        # 5. Synthesize procedural atmospheric soundscape (sub-bass harmonic drone)
        ambient_path = os.path.join(output_dir, "ambient_soundscape.mp3")
        try:
            dur = max(5, int(manifest.duration_sec))
            drone_cmd = [
                ffmpeg_exe, "-y",
                "-f", "lavfi", "-i", f"sine=frequency=55:sample_rate=44100:duration={dur}",
                "-f", "lavfi", "-i", f"sine=frequency=110:sample_rate=44100:duration={dur}",
                "-filter_complex", "[0:a][1:a]amix=inputs=2:weights=0.7 0.3,volume=0.08[out]",
                "-map", "[out]",
                "-c:a", "libmp3lame",
                ambient_path
            ]
            subprocess.run(drone_cmd, capture_output=True)
        except Exception:
            pass

        # Synthesize full audio tracks for all supported languages and mix with ducked ambient soundscape
        for lang in script_package.supported_languages:
            l_code = lang.value
            full_audio_path = os.path.join(output_dir, f"audio_{l_code}.mp3")
            full_text = "\n".join(s.spoken_text.get(l_code, "") for s in scenes if s.spoken_text.get(l_code))
            if not os.path.exists(full_audio_path) or os.path.getsize(full_audio_path) < 100:
                raw_speech_path = os.path.join(output_dir, f"raw_speech_{l_code}.mp3")
                try:
                    import edge_tts
                    vp = MultilingualVoiceSynthesizer.get_voice_profile(lang, "MALE")
                    async def _gen_full():
                        comm = edge_tts.Communicate(
                            full_text,
                            vp.voice_id,
                            rate=vp.rate,
                            pitch=vp.pitch,
                        )
                        await comm.save(raw_speech_path)
                    asyncio.run(_gen_full())
                except Exception:
                    pass

                # If speech exists, mix with ducked ambient pad
                if os.path.exists(raw_speech_path) and os.path.getsize(raw_speech_path) > 100:
                    if os.path.exists(ambient_path):
                        mix_cmd = [
                            ffmpeg_exe, "-y",
                            "-i", raw_speech_path,
                            "-i", ambient_path,
                            "-filter_complex", "[0:a]volume=1.0[v];[1:a]volume=0.07[bg];[v][bg]amix=inputs=2:duration=first[out]",
                            "-map", "[out]",
                            "-c:a", "libmp3lame",
                            full_audio_path
                        ]
                        subprocess.run(mix_cmd, capture_output=True)
                    else:
                        import shutil
                        shutil.copy2(raw_speech_path, full_audio_path)
                else:
                    # Fallback silent audio
                    subprocess.run([
                        ffmpeg_exe, "-y",
                        "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                        "-t", str(manifest.duration_sec),
                        "-c:a", "aac", full_audio_path
                    ], capture_output=True)

        # 6. Execute Multi-Audio Multiplexing
        import shlex
        cmd_tokens = shlex.split(manifest.multi_audio_mux_command)
        cmd_tokens[0] = ffmpeg_exe  # use resolved ffmpeg binary
        res_mux = subprocess.run(cmd_tokens, cwd=output_dir, capture_output=True)

        output_file = final_master_path if os.path.exists(final_master_path) else video_base_path
        return {
            "status": "RENDER_COMPLETE",
            "video_base_path": video_base_path,
            "final_master_path": output_file,
            "clips_count": len(clip_paths),
            "output_size_bytes": os.path.getsize(output_file) if os.path.exists(output_file) else 0,
            "ken_burns_motion": True,
            "ambient_soundscape_mixed": os.path.exists(ambient_path),
        }

    @staticmethod
    def synthesize_layered_underscore_wav(
        duration_sec: float,
        out_wav: str,
        sfx_events: Optional[List[Dict[str, Any]]] = None,
        sample_rate: int = 44100,
    ) -> str:
        """Synthesize multi-harmonic underscore pad plus beat-timed SFX hits cleanly offline."""
        from .acoustic_mastering import AcousticMasteringEngine
        if sfx_events or float(duration_sec) >= 2.0:
            return AcousticMasteringEngine.synthesize_mood_adaptive_bgm(
                duration_sec=duration_sec,
                out_wav=out_wav,
                sfx_events=sfx_events,
                sample_rate=sample_rate,
            )

        dur = max(1.0, float(duration_sec))
        n = int(dur * sample_rate)
        t = np.linspace(0.0, dur, n, endpoint=False)
        lfo = 0.55 + 0.45 * np.sin(2.0 * np.pi * 0.14 * t)
        pad = (
            0.38 * np.sin(2.0 * np.pi * 65.41 * t)
            + 0.25 * np.sin(2.0 * np.pi * 98.00 * t)
            + 0.18 * np.sin(2.0 * np.pi * 155.56 * t) * lfo
            + 0.12 * np.sin(2.0 * np.pi * 233.08 * t) * lfo
        ) * 0.18

        fade_n = min(n // 4, int(0.8 * sample_rate))
        if fade_n > 0:
            pad[:fade_n] *= np.linspace(0.0, 1.0, fade_n)
            pad[-fade_n:] *= np.linspace(1.0, 0.0, fade_n)

        for ev in (sfx_events or []):
            t0 = max(0.0, min(dur - 0.1, float(ev.get("time_sec", 0.0))))
            emo = str(ev.get("emotion_tag", "curiosity")).lower()
            idx0 = int(t0 * sample_rate)
            sfx_d = 0.45
            m = min(n - idx0, int(sfx_d * sample_rate))
            if m <= 10:
                continue
            ts = np.linspace(0.0, sfx_d, m, endpoint=False)
            decay = np.exp(-ts * 7.5)
            if emo in ("tension", "triumph"):
                hit = (0.75 * np.sin(2.0 * np.pi * 55.0 * ts * np.exp(-ts * 1.2)) + 0.25 * np.sin(2.0 * np.pi * 440.0 * ts)) * decay * 0.42
            elif emo in ("awe", "relief"):
                hit = (0.5 * np.sin(2.0 * np.pi * 523.25 * ts) + 0.5 * np.sin(2.0 * np.pi * 783.99 * ts)) * decay * 0.28
            else:
                hit = np.sin(2.0 * np.pi * (320.0 + 260.0 * ts) * ts) * decay * 0.24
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

    @classmethod
    def render_single_scene_clip(
        cls,
        *,
        image_path: str,
        audio_path: str,
        out_clip_path: str,
        duration_sec: float,
        width: int,
        height: int,
        fps: int,
        camera_motion: str = "slow_push_in",
        emotion_tag: str = "curiosity",
        is_first_scene: bool = False,
        is_last_scene: bool = False,
    ) -> str:
        """
        Render one scene clip cleanly matched to its exact audio duration, target resolution/fps,
        and pacing-matched transition (hard cuts for tension/humor/curiosity/triumph, smooth fades for reflective beats).
        """
        import os
        import subprocess

        ffmpeg_exe = cls.get_ffmpeg_exe()
        dur = max(0.5, float(duration_sec))
        num_frames = max(fps, int(round(dur * fps)))
        cam = (camera_motion or "slow_push_in").lower()

        emo = (emotion_tag or "curiosity").lower()
        zoom_step = 0.0011 if emo in ("tension", "curiosity", "humor", "triumph") else 0.0006
        if "pan" in cam or "right" in cam:
            motion = (
                f"zoompan=z=1.10:d={num_frames}:"
                f"x='(on/{num_frames})*(iw-iw/zoom)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}"
            )
        elif "tilt" in cam or "up" in cam:
            motion = (
                f"zoompan=z=1.10:d={num_frames}:"
                f"x='iw/2-(iw/zoom/2)':y='(1-on/{num_frames})*(ih-ih/zoom)':s={width}x{height}:fps={fps}"
            )
        elif "static" in cam:
            motion = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},fps={fps}"
        elif "relief" in emo or "awe" in emo:
            # Gentle pull-back reveal contrast on reflective scenes vs punch-in on intense beats
            motion = (
                f"zoompan=z='if(eq(on,1),1.14,max(zoom-{zoom_step},1.01))':d={num_frames}:"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}"
            )
        else:
            motion = (
                f"zoompan=z='min(zoom+{zoom_step},1.16)':d={num_frames}:"
                f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={width}x{height}:fps={fps}"
            )

        filters = [motion, "setsar=1"]
        if emo in ("sadness", "relief", "awe") and dur >= 1.5:
            if not is_first_scene:
                filters.append("fade=t=in:st=0:d=0.35")
            if not is_last_scene:
                st_out = max(0.5, round(dur - 0.35, 3))
                filters.append(f"fade=t=out:st={st_out}:d=0.35")
        elif emo in ("curiosity", "tension", "humor", "triumph") and dur >= 1.5 and not is_first_scene and "static" not in cam:
            # Crisp 120ms dark slate snap-in on hard pattern-interrupt cuts for viewer attention reset
            filters.append("fade=t=in:st=0:d=0.12:c=0x0E1624")

        vf_str = ",".join(filters)
        os.makedirs(os.path.dirname(os.path.abspath(out_clip_path)), exist_ok=True)
        # Single-frame zoompan needs NO -loop 1 (4x-6x faster); static motion uses low-rate loop
        input_flags = (
            ["-framerate", "2", "-loop", "1", "-t", f"{dur:.3f}", "-i", image_path]
            if "static" in cam
            else ["-i", image_path]
        )
        cmd = [
            ffmpeg_exe, "-y",
            *input_flags,
            "-i", audio_path,
            "-vf", vf_str,
            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "21",
            "-pix_fmt", "yuv420p",
            "-r", str(fps),
            "-c:a", "aac",
            "-ar", "44100",
            "-ac", "2",
            "-b:a", "192k",
            "-t", f"{dur:.3f}",
            out_clip_path,
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not os.path.exists(out_clip_path):
            raise RuntimeError(f"Scene clip render failed for {out_clip_path}: {res.stderr[-350:]}")
        return out_clip_path

    @classmethod
    def assemble_final_mp4(
        cls,
        *,
        scene_plan: List[Dict[str, Any]],
        timing_entries: List[Dict[str, Any]],
        output_dir: str,
        width: int = 1920,
        height: int = 1080,
        fps: int = 30,
        language_code: str = "en",
        channel_name: Optional[str] = None,
        logo_path: Optional[str] = None,
        burn_subtitles: bool = True,
        topic: str = "Documentary Production",
        dirty_scenes: Optional[List[int]] = None,
    ) -> Dict[str, Any]:
        """
        Stage 6 Editing & Assembly:
        Compiles scene clips + optional channel intro/outro branding + emotion-matched transitions +
        SFX & sidechain-ducked BGM + Indic-safe ASS/SRT captions -> final_video.mp4.
        """
        import json
        import os
        import pathlib
        import subprocess
        from .frame_renderer import LocalFrameRenderer

        if not scene_plan or len(scene_plan) != len(timing_entries):
            raise ValueError("scene_plan and timing_entries must be non-empty and equal length")

        ffmpeg_exe = cls.get_ffmpeg_exe()
        os.makedirs(output_dir, exist_ok=True)
        clips_dir = os.path.join(output_dir, "stage6_clips")
        os.makedirs(clips_dir, exist_ok=True)

        clip_paths: List[str] = []
        intro_offset_sec = 0.0
        final_timing_entries: List[Dict[str, Any]] = []
        sfx_events: List[Dict[str, Any]] = []

        if channel_name or (logo_path and os.path.exists(logo_path)):
            intro_png = os.path.join(clips_dir, "brand_intro.png")
            intro_wav = os.path.join(clips_dir, "brand_intro.wav")
            intro_mp4 = os.path.join(clips_dir, "clip_000_intro.mp4")
            if dirty_scenes is None or not os.path.exists(intro_mp4):
                LocalFrameRenderer.render_branded_card(
                    out_path=intro_png,
                    channel_name=channel_name or "CREATOR STUDIO",
                    headline=topic[:58],
                    subline="Original Research & Storytelling",
                    aspect_ratio=f"{width}:{height}",
                    resolution=f"{width}x{height}",
                    logo_path=logo_path,
                    is_outro=False,
                )
                # Keep intro audio silent so master mood-adaptive BGM swells cleanly without double-mixing
                from .acoustic_mastering import AcousticMasteringEngine
                AcousticMasteringEngine.build_continuous_speech_master([], intro_wav, intro_silence_sec=2.5)
                cls.render_single_scene_clip(
                    image_path=intro_png,
                    audio_path=intro_wav,
                    out_clip_path=intro_mp4,
                    duration_sec=2.5,
                    width=width,
                    height=height,
                    fps=fps,
                    camera_motion="static",
                    emotion_tag="awe",
                    is_first_scene=True,
                    is_last_scene=False,
                )
            clip_paths.append(intro_mp4)
            intro_offset_sec = cls.probe_media_info(intro_mp4)["duration_sec"]

        cursor_t = intro_offset_sec
        dirty_set = set(dirty_scenes) if dirty_scenes is not None else None
        reused_clips: List[int] = []
        rendered_clips: List[int] = []
        for idx, (sc_meta, t_entry) in enumerate(zip(scene_plan, timing_entries)):
            sc_num = int(sc_meta.get("scene_number", idx + 1))
            emo = str(sc_meta.get("emotion_tag", t_entry.get("emotion_tag", "curiosity"))).lower()
            clip_mp4 = os.path.join(clips_dir, f"clip_{sc_num:03d}.mp4")
            dur = float(t_entry["duration_sec"])
            should_render = (dirty_set is None) or (sc_num in dirty_set) or (not os.path.exists(clip_mp4))
            if should_render:
                cls.render_single_scene_clip(
                    image_path=sc_meta["image_path"],
                    audio_path=t_entry["normalized_wav_path"],
                    out_clip_path=clip_mp4,
                    duration_sec=dur,
                    width=width,
                    height=height,
                    fps=fps,
                    camera_motion=str(sc_meta.get("camera_motion", "slow_push_in")),
                    emotion_tag=emo,
                    is_first_scene=(idx == 0 and intro_offset_sec == 0.0),
                    is_last_scene=(idx == len(scene_plan) - 1 and not (channel_name or logo_path)),
                )
                rendered_clips.append(sc_num)
            else:
                reused_clips.append(sc_num)
            clip_paths.append(clip_mp4)
            real_clip_dur = cls.probe_media_info(clip_mp4)["duration_sec"] or dur

            updated_entry = dict(t_entry)
            updated_entry["start_sec"] = round(cursor_t, 3)
            updated_entry["end_sec"] = round(cursor_t + real_clip_dur, 3)
            updated_entry["transition_type"] = "fade" if emo in ("sadness", "relief", "awe") else "hard_cut"
            updated_entry["clip_path"] = clip_mp4
            final_timing_entries.append(updated_entry)

            sfx_events.append({"time_sec": round(cursor_t, 3), "emotion_tag": emo})
            cursor_t += real_clip_dur

        outro_dur_sec = 0.0
        if channel_name or (logo_path and os.path.exists(logo_path)):
            outro_png = os.path.join(clips_dir, "brand_outro.png")
            outro_wav = os.path.join(clips_dir, "brand_outro.wav")
            outro_mp4 = os.path.join(clips_dir, "clip_999_outro.mp4")
            if dirty_scenes is None or not os.path.exists(outro_mp4):
                LocalFrameRenderer.render_branded_card(
                    out_path=outro_png,
                    channel_name=channel_name or "CREATOR STUDIO",
                    headline="Subscribe & Share Your Verdict",
                    subline=topic[:58],
                    aspect_ratio=f"{width}:{height}",
                    resolution=f"{width}x{height}",
                    logo_path=logo_path,
                    is_outro=True,
                )
                from .acoustic_mastering import AcousticMasteringEngine
                AcousticMasteringEngine.build_continuous_speech_master([], outro_wav, intro_silence_sec=2.5)
                cls.render_single_scene_clip(
                    image_path=outro_png,
                    audio_path=outro_wav,
                    out_clip_path=outro_mp4,
                    duration_sec=2.5,
                    width=width,
                    height=height,
                    fps=fps,
                    camera_motion="static",
                    emotion_tag="relief",
                    is_first_scene=False,
                    is_last_scene=True,
                )
            clip_paths.append(outro_mp4)
            outro_dur_sec = cls.probe_media_info(outro_mp4)["duration_sec"] or 2.5
            cursor_t += outro_dur_sec

        concat_list = os.path.join(clips_dir, "concat_stage6.txt")
        with open(concat_list, "w", encoding="utf-8") as cf:
            for cp in clip_paths:
                cf.write(f"file '{pathlib.Path(cp).resolve().as_posix()}'\n")

        raw_concat_mp4 = os.path.join(clips_dir, "stage6_concat_raw.mp4")
        res_cat = subprocess.run([
            ffmpeg_exe, "-y", "-f", "concat", "-safe", "0", "-i", concat_list,
            "-c", "copy", raw_concat_mp4,
        ], capture_output=True, text=True)
        if res_cat.returncode != 0 or not os.path.exists(raw_concat_mp4):
            raise RuntimeError(f"Stage 6 concat failed: {res_cat.stderr[-350:]}")

        total_dur = cls.probe_media_info(raw_concat_mp4)["duration_sec"] or cursor_t

        from .acoustic_mastering import AcousticMasteringEngine
        speech_master_wav = os.path.join(clips_dir, "stage6_speech_master.wav")
        AcousticMasteringEngine.build_continuous_speech_master(
            [(t["normalized_wav_path"], float(t["end_sec"]) - float(t["start_sec"])) for t in final_timing_entries],
            out_wav=speech_master_wav,
            intro_silence_sec=intro_offset_sec,
            outro_silence_sec=outro_dur_sec,
        )
        bgm_wav = os.path.join(clips_dir, "stage6_bgm_sfx.wav")
        AcousticMasteringEngine.synthesize_mood_adaptive_bgm(
            total_dur,
            bgm_wav,
            timeline_segments=final_timing_entries,
            sfx_events=sfx_events,
        )

        cues = MultilingualVoiceSynthesizer.build_word_chunked_cues(final_timing_entries, words_per_cue=6)
        srt_path = os.path.join(output_dir, f"captions_{language_code}.srt")
        ass_path = os.path.join(output_dir, f"captions_{language_code}.ass")
        timing_map_path = os.path.join(output_dir, "audio_timing_map.json")
        with open(srt_path, "w", encoding="utf-8") as f:
            f.write(MultilingualVoiceSynthesizer.export_srt_content(cues))
        with open(ass_path, "w", encoding="utf-8") as f:
            f.write(MultilingualVoiceSynthesizer.export_ass_content(cues, width=width, height=height))
        with open(timing_map_path, "w", encoding="utf-8") as f:
            json.dump({
                "language": language_code,
                "intro_offset_sec": intro_offset_sec,
                "total_duration_sec": round(total_dur, 3),
                "scenes": final_timing_entries,
            }, f, indent=2, ensure_ascii=False)

        final_video_path = os.path.join(output_dir, "final_video.mp4")
        # Mux continuous PCM speech master [1:a] + emotion-adaptive BGM [2:a] cleanly (eliminates AAC clip concat drift)
        audio_fc = (
            "[2:a]volume=0.32[bgm];"
            "[bgm][1:a]sidechaincompress=threshold=0.02:ratio=6:attack=40:release=350[ducked];"
            "[1:a][ducked]amix=inputs=2:duration=first:normalize=0,"
            "loudnorm=I=-14:TP=-1.0:LRA=11[aout]"
        )

        if burn_subtitles and cues:
            ass_rel = pathlib.Path(ass_path).name
            cmd_final = [
                ffmpeg_exe, "-y",
                "-i", raw_concat_mp4,
                "-i", speech_master_wav,
                "-i", bgm_wav,
                "-filter_complex", f"[0:v]ass={ass_rel}[vout];{audio_fc}",
                "-map", "[vout]",
                "-map", "[aout]",
                "-c:v", "libx264",
                "-preset", "veryfast",
                "-crf", "20",
                "-pix_fmt", "yuv420p",
                "-c:a", "aac",
                "-b:a", "192k",
                "-shortest",
                final_video_path,
            ]
            res_fin = subprocess.run(cmd_final, cwd=output_dir, capture_output=True, text=True)
        else:
            cmd_final = [
                ffmpeg_exe, "-y",
                "-i", raw_concat_mp4,
                "-i", speech_master_wav,
                "-i", bgm_wav,
                "-i", srt_path,
                "-filter_complex", audio_fc,
                "-map", "0:v",
                "-map", "[aout]",
                "-map", "3:s",
                "-c:v", "copy",
                "-c:a", "aac",
                "-b:a", "192k",
                "-c:s", "mov_text",
                "-metadata:s:s:0", f"language={language_code}",
                "-shortest",
                final_video_path,
            ]
            res_fin = subprocess.run(cmd_final, cwd=output_dir, capture_output=True, text=True)

        if res_fin.returncode != 0 or not os.path.exists(final_video_path):
            raise RuntimeError(f"Stage 6 final master build failed: {res_fin.stderr[-400:]}")

        return {
            "final_video_path": final_video_path,
            "raw_concat_mp4": raw_concat_mp4,
            "srt_path": srt_path,
            "ass_path": ass_path,
            "timing_map_path": timing_map_path,
            "timing_entries": final_timing_entries,
            "intro_offset_sec": intro_offset_sec,
            "total_duration_sec": cls.probe_media_info(final_video_path)["duration_sec"] or total_dur,
            "clip_paths": clip_paths,
            "rendered_clips": rendered_clips,
            "reused_clips": reused_clips,
        }


class AutonomousVideoStudio:
    """
    High-level facade for autonomous sovereign video creation.
    Takes a single prompt and delivers a complete broadcast-ready production package.
    """

    @classmethod
    def produce_video_package(
        cls,
        topic_or_prompt: str,
        presentation_mode: VideoPresentationMode = VideoPresentationMode.FACELESS_DOCUMENTARY,
        target_duration_minutes: int = 3,
        languages: Optional[List[VideoLanguage]] = None,
        aspect_ratio: AspectRatio = AspectRatio.LANDSCAPE_16_9,
        export_dir: Optional[str] = None,
        render_video: bool = False,
    ) -> Dict[str, Any]:
        """
        Executes end-to-end studio pipeline:
        1. Script & Scene Architecture (ScriptArchitect)
        2. Multilingual Voice & Subtitle Synthesis (MultilingualVoiceSynthesizer)
        3. Video Assembly & Multi-Track Audio Multiplexing (VideoAssembler)
        4. Optional Batch Execution Script Generation
        5. Optional Local Binary Video Compilation via FFmpeg
        """
        # Step 1: Script & Storyboarding
        script_package = ScriptArchitect.create_script_package(
            topic_or_prompt=topic_or_prompt,
            presentation_mode=presentation_mode,
            target_duration_minutes=target_duration_minutes,
            languages=languages,
        )

        # Step 2: Render Spec Calibration
        from .frame_renderer import LocalFrameRenderer
        width, height = LocalFrameRenderer.parse_resolution(
            aspect_ratio.value if hasattr(aspect_ratio, "value") else str(aspect_ratio)
        )
        spec = VideoRenderSpec(
            aspect_ratio=aspect_ratio,
            resolution_width=width,
            resolution_height=height,
        )

        # Step 3: Render Manifest
        manifest = VideoAssembler.build_render_manifest(script_package, spec)

        # Step 4: Audio Ducking Profile
        ducking = MultilingualVoiceSynthesizer.calculate_ducked_audio_mix(
            float(script_package.target_duration_sec)
        )

        # Step 5: Optional Disk Export
        export_info = None
        if export_dir:
            export_info = VideoAssembler.generate_execution_scripts(
                manifest=manifest,
                script_package=script_package,
                output_dir=export_dir,
            )

        # Step 6: Optional Full Local Binary Video Rendering
        render_result = None
        if render_video and export_dir:
            render_result = VideoAssembler.render_complete_mp4(
                script_package=script_package,
                manifest=manifest,
                output_dir=export_dir,
            )

        return {
            "status": "PRODUCTION_READY",
            "package_id": script_package.package_id,
            "manifest_id": manifest.manifest_id,
            "title": script_package.title,
            "topic": script_package.topic,
            "presentation_mode": script_package.presentation_mode.value,
            "duration_minutes": target_duration_minutes,
            "duration_sec": script_package.target_duration_sec,
            "total_scenes": len(script_package.scenes),
            "supported_languages": [l.value for l in script_package.supported_languages],
            "word_counts": script_package.word_counts,
            "script_package": script_package.to_dict(),
            "render_manifest": manifest.to_dict(),
            "ducking_profile": ducking,
            "export_info": export_info,
            "render_result": render_result,
        }

    @classmethod
    def produce_cinema_from_scattered_notes(
        cls,
        raw_notes: str,
        target_duration_minutes: int = 3,
        presentation_mode: VideoPresentationMode = VideoPresentationMode.FACELESS_DOCUMENTARY,
        aspect_ratio: AspectRatio = AspectRatio.LANDSCAPE_16_9,
        export_dir: Optional[str] = None,
        render_video: bool = False,
    ) -> Dict[str, Any]:
        """
        Ingests scattered, unorganized raw text or notes and synthesizes a
        complete cinema production package with character continuity locking,
        3-act screenplay, multilingual audio manifests, and export runners.
        """
        from .story_distiller import StoryDistiller

        distiller = StoryDistiller()
        story_arc = distiller.distill_scattered_notes(
            raw_notes=raw_notes,
            duration_minutes=target_duration_minutes,
            presentation_mode=presentation_mode,
        )

        script_package = story_arc.script_package

        from .frame_renderer import LocalFrameRenderer
        width, height = LocalFrameRenderer.parse_resolution(
            aspect_ratio.value if hasattr(aspect_ratio, "value") else str(aspect_ratio)
        )
        spec = VideoRenderSpec(
            aspect_ratio=aspect_ratio,
            resolution_width=width,
            resolution_height=height,
        )

        manifest = VideoAssembler.build_render_manifest(script_package, spec)
        ducking = MultilingualVoiceSynthesizer.calculate_ducked_audio_mix(
            float(script_package.target_duration_sec)
        )

        export_info = None
        if export_dir:
            export_info = VideoAssembler.generate_execution_scripts(
                manifest=manifest,
                script_package=script_package,
                output_dir=export_dir,
            )

        render_result = None
        if render_video and export_dir:
            render_result = VideoAssembler.render_complete_mp4(
                script_package=script_package,
                manifest=manifest,
                output_dir=export_dir,
            )

        return {
            "status": "CINEMA_PRODUCTION_READY",
            "package_id": script_package.package_id,
            "manifest_id": manifest.manifest_id,
            "core_thesis": story_arc.core_thesis,
            "dramatic_hook": story_arc.dramatic_hook,
            "identified_characters": story_arc.identified_characters,
            "identified_locations": story_arc.identified_locations,
            "epistemic_anchors": story_arc.epistemic_anchors,
            "contested_flags": story_arc.contested_flags,
            "act_structure": {
                "act_1": story_arc.act_1_hook,
                "act_2": story_arc.act_2_conflict,
                "act_3": story_arc.act_3_resolution,
            },
            "duration_minutes": target_duration_minutes,
            "duration_sec": script_package.target_duration_sec,
            "total_scenes": len(script_package.scenes),
            "supported_languages": [l.value for l in script_package.supported_languages],
            "render_manifest": manifest.to_dict(),
            "ducking_profile": ducking,
            "export_info": export_info,
            "render_result": render_result,
            "learned_claims_count": len(story_arc.distilled_claims),
            "distilled_claims": [c.to_dict() if hasattr(c, "to_dict") else str(c) for c in story_arc.distilled_claims],
        }

