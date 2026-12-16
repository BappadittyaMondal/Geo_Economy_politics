"""
Stage 4 Character Sheet & Scene Visual Asset Factory.
Builds deterministic/AI style-locked Character Reference Sheets and multi-layered
scene artwork bound to persistent CharacterBibleStore IDs and exact aspect/resolution specs.
"""

from __future__ import annotations

import hashlib
import os
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

from .character_continuity import CharacterAnchor, CharacterBibleStore, CharacterContinuityEngine
from .frame_renderer import LocalFrameRenderer
from .script_architect import SceneSegment


@dataclass
class VideoStyleBible:
    """Locked art direction across all scenes of a production."""
    art_style: str
    color_palette: str
    aspect_ratio: str
    resolution: str
    lighting_style: str
    style_seed: int

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


class Stage4VisualFactory:
    """
    Coordinates character reference sheet creation and per-scene visual generation
    with persistent character appearance locking across scenes and episodes.
    """

    EMOTION_PALETTES: Dict[str, Tuple[Tuple[int, int, int], Tuple[int, int, int], Tuple[int, int, int]]] = {
        "curiosity": ((12, 22, 46), (26, 46, 84), (245, 158, 11)),
        "tension": ((24, 10, 18), (58, 16, 26), (239, 68, 68)),
        "humor": ((28, 22, 44), (62, 42, 74), (249, 115, 22)),
        "awe": ((8, 28, 48), (18, 68, 102), (56, 189, 248)),
        "sadness": ((14, 18, 36), (32, 40, 74), (129, 140, 248)),
        "relief": ((10, 32, 36), (20, 72, 68), (20, 184, 166)),
        "triumph": ((26, 20, 10), (74, 54, 18), (250, 204, 21)),
    }

    @classmethod
    def derive_style_bible(
        cls,
        topic: str,
        aspect_ratio: str = "16:9",
        resolution: Optional[str] = None,
    ) -> VideoStyleBible:
        """Infer cohesive visual style bible from topic keywords."""
        low = (topic or "").lower()
        seed = int(hashlib.sha256((topic or "topic").encode("utf-8")).hexdigest()[:8], 16) % 1000000
        if any(w in low for w in ("history", "ancient", "chanakya", "empire", "vedic", "war", "king")):
            art_style = "dramatic historical graphic-novel illustration, painterly brushstrokes, rich amber chiaroscuro"
            color_palette = "burnished gold, warm terracotta, obsidian shadow"
            lighting = "torchlight rim glow and atmospheric volumetric dust"
        elif any(w in low for w in ("spy", "honey", "trap", "hack", "cyber", "secret", "intel", "crime")):
            art_style = "neo-noir investigative thriller illustration, crisp vector geometry, moody depth of field"
            color_palette = "midnight navy, tungsten amber, crimson alert highlights"
            lighting = "high-contrast Venetian blind shadows and neon backlight"
        elif any(w in low for w in ("finance", "economy", "debt", "gold", "market", "bank", "oil")):
            art_style = "sleek editorial documentary illustration, minimalist brutalist architecture, glass telemetry"
            color_palette = "obsidian slate, metallic bullion gold, cyan data lines"
            lighting = "razor-sharp cold overhead key light"
        else:
            art_style = "cinematic documentary semi-realistic illustration, crisp silhouettes, bold lighting composition"
            color_palette = "deep midnight slate, warm amber, electric azure"
            lighting = "dramatic volumetric rim lighting"

        w, h = LocalFrameRenderer.parse_resolution(aspect_ratio=aspect_ratio, resolution=resolution)
        return VideoStyleBible(
            art_style=art_style,
            color_palette=color_palette,
            aspect_ratio=aspect_ratio,
            resolution=f"{w}x{h}",
            lighting_style=lighting,
            style_seed=seed,
        )

    @staticmethod
    def _seed_accent_rgb(seed: int) -> Tuple[int, int, int]:
        r = 120 + (seed % 110)
        g = 110 + ((seed // 7) % 110)
        b = 130 + ((seed // 17) % 110)
        return (r, g, b)

    @classmethod
    def render_character_reference_sheet(
        cls,
        character: CharacterAnchor,
        out_path: str,
        style_bible: VideoStyleBible,
        visual_backend: str = "auto",
    ) -> str:
        """
        Ensure a persistent canonical reference image exists for the character.
        Uses cached file on disk if already valid, optionally tries Gemini Image API if configured,
        or synthesizes a high-contrast geometric/illustrated Character Portrait Card offline.
        """
        if character.canonical_ref_image_path and os.path.exists(character.canonical_ref_image_path):
            return character.canonical_ref_image_path

        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        prompt = (
            f"Character design turnaround sheet: {character.name}, role: {character.role}, "
            f"{character.visual_descriptor}, personality: {character.personality_voice_trait}. "
            f"Style: {style_bible.art_style}, palette: {style_bible.color_palette}, seed {character.consistency_seed}."
        )

        # Optional Cloud GenAI Image generation (strictly opt-in via GEMINI_API_KEY + online backend)
        if visual_backend == "gemini" or (
            visual_backend == "auto" and (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"))
        ):
            if cls._try_gemini_image(prompt=prompt, out_path=out_path, aspect_ratio="1:1"):
                return out_path

        # Offline Procedural Character Portrait Sheet (seed-locked silhouette + distinctive motif)
        size = 512
        img = Image.new("RGB", (size, size), (14, 20, 38))
        draw = ImageDraw.Draw(img)
        accent = cls._seed_accent_rgb(character.consistency_seed)

        # Concentric radial rim aura locked to character consistency_seed
        for rad, alpha in [(220, 28), (165, 45), (115, 70)]:
            tint = tuple(min(255, int(c * alpha / 100.0)) for c in accent)
            draw.ellipse([size // 2 - rad, size // 2 - rad, size // 2 + rad, size // 2 + rad], outline=tint, width=3)

        desc_low = (character.visual_descriptor + " " + character.role).lower()
        cx, cy = size // 2, size // 2 - 15

        # Shoulders & Coat/Robe geometry tailored to description
        if any(k in desc_low for k in ("sage", "ancient", "minister", "chanakya", "robe", "monk", "king")):
            draw.polygon([(cx - 145, size - 40), (cx - 85, cy + 55), (cx + 85, cy + 55), (cx + 145, size - 40)], fill=(45, 32, 24), outline=accent)
        else:
            draw.polygon([(cx - 150, size - 40), (cx - 95, cy + 58), (cx + 95, cy + 58), (cx + 150, size - 40)], fill=(28, 38, 60), outline=accent)
            # Lapel / collar accent
            draw.polygon([(cx - 42, cy + 58), (cx, cy + 135), (cx + 42, cy + 58)], fill=(20, 27, 46), outline=accent)

        # Head & Silhouette Contour
        draw.ellipse([cx - 56, cy - 82, cx + 56, cy + 36], fill=(32, 42, 66), outline=accent, width=4)
        # Visual distinctive cues (glasses / crown / headset / veil)
        if any(k in desc_low for k in ("glasses", "scientist", "analyst", "professor", "director")):
            draw.rectangle([cx - 38, cy - 32, cx - 8, cy - 14], outline=(245, 158, 11), width=3)
            draw.rectangle([cx + 8, cy - 32, cx + 38, cy - 14], outline=(245, 158, 11), width=3)
            draw.line([(cx - 8, cy - 23), (cx + 8, cy - 23)], fill=(245, 158, 11), width=3)
        elif any(k in desc_low for k in ("queen", "king", "crown", "emperor", "maharani")):
            draw.polygon([(cx - 42, cy - 75), (cx - 28, cy - 110), (cx, cy - 84), (cx + 28, cy - 110), (cx + 42, cy - 75)], fill=accent)

        # Seed & ID Lock Plate
        font_hdr = LocalFrameRenderer.get_system_font(20, bold=True)
        font_sub = LocalFrameRenderer.get_system_font(15, bold=False)
        draw.rectangle([20, size - 78, size - 20, size - 16], fill=(9, 13, 24), outline=accent, width=2)
        draw.text((34, size - 70), f"{character.name.upper()[:24]}  [{character.character_id}]", font=font_hdr, fill=accent)
        draw.text((34, size - 42), f"ROLE: {character.role[:22]} | SEED: {character.consistency_seed}", font=font_sub, fill=(226, 232, 240))

        img.save(out_path)
        return out_path

    @classmethod
    def _try_gemini_image(
        cls,
        prompt: str,
        out_path: str,
        aspect_ratio: str = "16:9",
        ref_image_paths: Optional[List[str]] = None,
    ) -> bool:
        """
        Attempt multi-reference image synthesis via Current-SDK client.interactions.create
        (gemini-nano-banana-2.1 supporting up to 14 reference images), with safe fallback.
        """
        try:
            import base64
            import io
            from google import genai
            from PIL import Image as PILImage

            api_key = (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY") or "").strip()
            if not api_key:
                return False

            # Current-SDK Interactions API path (gemini-nano-banana-2.1)
            client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
            interactions_api = getattr(client, "interactions", None)
            if interactions_api is not None and callable(getattr(interactions_api, "create", None)):
                input_blocks: List[Dict[str, Any]] = [{"type": "text", "text": prompt}]
                for rp in (ref_image_paths or [])[:14]:
                    if rp and os.path.exists(rp):
                        with open(rp, "rb") as rf:
                            b64 = base64.b64encode(rf.read()).decode("ascii")
                        input_blocks.append({"type": "image", "data": b64, "mime_type": "image/png"})
                interaction = interactions_api.create(
                    model="gemini-nano-banana-2.1",
                    input=input_blocks,
                    response_format={"type": "image", "aspect_ratio": aspect_ratio},
                )
                out_img = getattr(interaction, "output_image", None)
                if out_img and getattr(out_img, "data", None):
                    im = PILImage.open(io.BytesIO(base64.b64decode(out_img.data)))
                    im.save(out_path)
                    return True
                for out_item in getattr(interaction, "outputs", []) or []:
                    if getattr(out_item, "data", None):
                        im = PILImage.open(io.BytesIO(base64.b64decode(out_item.data)))
                        im.save(out_path)
                        return True

            # Secondary compatibility fallback for generate_content builds
            contents: List[Any] = [prompt]
            for rp in (ref_image_paths or [])[:6]:
                if rp and os.path.exists(rp):
                    contents.append(PILImage.open(rp))
            resp = client.models.generate_content(
                model="gemini-nano-banana-2.1",
                contents=contents,
            )
            for part in getattr(resp, "parts", []) or []:
                inline = getattr(part, "inline_data", None)
                if inline and getattr(inline, "data", None):
                    im = PILImage.open(io.BytesIO(inline.data))
                    im.save(out_path)
                    return True
        except Exception:
            return False
        return False

    @classmethod
    def render_procedural_scene_artwork(
        cls,
        *,
        scene_number: int,
        visual_prompt: str,
        emotion_tag: str,
        width: int,
        height: int,
        out_art_path: str,
        character_sheets: Optional[List[Tuple[CharacterAnchor, str]]] = None,
        style_seed: int = 4242,
    ) -> str:
        """
        Generate high-craft multi-layered atmospheric scene artwork offline (gradient + geometric depth +
        subject motifs + organic grain + locked character portrait cards), guaranteeing non-monochrome variance.
        """
        c_top, c_bot, c_acc = cls.EMOTION_PALETTES.get(
            (emotion_tag or "curiosity").lower(), cls.EMOTION_PALETTES["curiosity"]
        )
        # Smooth vector vertical sky/studio gradient via numpy + subtle seeded organic film grain
        y_idx = np.linspace(0.0, 1.0, height, dtype=np.float32)[:, None]
        x_idx = np.linspace(-1.0, 1.0, width, dtype=np.float32)[None, :]
        grad = np.zeros((height, width, 3), dtype=np.float32)
        for ch in range(3):
            grad[:, :, ch] = c_top[ch] * (1.0 - y_idx) + c_bot[ch] * y_idx

        # Radial spotlight centered around focal zone (x=0.0, y=0.45)
        dist_sq = (x_idx * 1.1) ** 2 + ((y_idx - 0.45) * 1.5) ** 2
        glow = np.exp(-dist_sq * 2.4) * 0.42
        for ch in range(3):
            grad[:, :, ch] = np.clip(grad[:, :, ch] + glow * c_acc[ch], 0, 255)

        rng = np.random.default_rng(style_seed + scene_number * 97)
        grain = rng.normal(0.0, 3.2, size=(height, width, 1)).astype(np.float32)
        arr = np.clip(grad + grain, 0, 255).astype(np.uint8)
        base = Image.fromarray(arr, mode="RGB")
        draw = ImageDraw.Draw(base, "RGBA")

        low_p = (visual_prompt or "").lower()
        horizon_y = int(height * 0.64)

        # Perspective Horizon / Architectural Silhouette / Cyber Grid Motif
        for i in range(1, 7):
            gy = horizon_y + int((height - horizon_y) * ((i / 6.0) ** 1.6))
            draw.line([(0, gy), (width, gy)], fill=(c_acc[0], c_acc[1], c_acc[2], 38), width=1)
        for j in range(-5, 6):
            x_bot = width // 2 + int(j * width * 0.24)
            draw.line([(width // 2, horizon_y), (x_bot, height)], fill=(c_acc[0], c_acc[1], c_acc[2], 32), width=1)

        if any(k in low_p for k in ("city", "command", "bunker", "building", "palace", "fortress", "patliputra", "server")):
            n_bars = 14
            bw = max(24, width // n_bars)
            for b_i in range(n_bars):
                bh = int(height * (0.09 + ((b_i * 37 + scene_number * 19 + style_seed) % 24) / 100.0))
                bx0 = b_i * bw + 4
                draw.rectangle([bx0, horizon_y - bh, bx0 + bw - 8, horizon_y], fill=(10, 14, 24, 195), outline=(c_acc[0], c_acc[1], c_acc[2], 65))
        elif any(k in low_p for k in ("map", "orbit", "globe", "ocean", "radar", "network", "quantum")):
            cx, cy = width // 2, int(height * 0.44)
            for rr in (min(width, height) // 7, min(width, height) // 4, int(min(width, height) * 0.34)):
                draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(c_acc[0], c_acc[1], c_acc[2], 95), width=2)
            draw.line([(cx - width // 4, cy), (cx + width // 4, cy)], fill=(c_acc[0], c_acc[1], c_acc[2], 70), width=1)

        # Composite locked Character Reference cards with each character's OWN seed-locked color seal
        if character_sheets:
            card_side = max(160, int(min(width, height) * 0.28))
            total_w = len(character_sheets[:2]) * card_side + max(0, len(character_sheets[:2]) - 1) * 28
            start_x = (width - total_w) // 2
            top_y = int(height * 0.19)
            badge_font = LocalFrameRenderer.get_system_font(max(12, int(card_side * 0.085)), bold=True)
            for idx, (char_anchor, ref_path) in enumerate(character_sheets[:2]):
                if ref_path and os.path.exists(ref_path):
                    try:
                        c_seed_rgb = cls._seed_accent_rgb(char_anchor.consistency_seed)
                        c_im = Image.open(ref_path).convert("RGB")
                        c_im = ImageOps.fit(c_im, (card_side, card_side), method=Image.Resampling.LANCZOS)
                        px = start_x + idx * (card_side + 28)
                        draw.rectangle(
                            [px - 5, top_y - 5, px + card_side + 5, top_y + card_side + 5],
                            outline=c_seed_rgb + (235,),
                            width=4,
                        )
                        base.paste(c_im, (px, top_y))
                        draw.rectangle(
                            [px, top_y + card_side + 4, px + card_side, top_y + card_side + 26],
                            fill=(10, 14, 24, 225),
                            outline=c_seed_rgb + (210,),
                            width=1,
                        )
                        draw.text(
                            (px + 8, top_y + card_side + 7),
                            f"{char_anchor.name[:18]} #{char_anchor.consistency_seed}",
                            font=badge_font,
                            fill=c_seed_rgb + (255,),
                        )
                    except Exception:
                        pass

        os.makedirs(os.path.dirname(os.path.abspath(out_art_path)), exist_ok=True)
        base.save(out_art_path)
        return out_art_path

    @classmethod
    def generate_stage4_visuals(
        cls,
        *,
        topic: str,
        scenes: List[Dict[str, Any]],
        character_sheet: List[Dict[str, Any]],
        output_dir: str,
        aspect_ratio: str = "16:9",
        resolution: Optional[str] = None,
        channel_name: Optional[str] = None,
        logo_path: Optional[str] = None,
        series_id: str = "default",
        visual_backend: str = "auto",
        bible_store: Optional[CharacterBibleStore] = None,
    ) -> Dict[str, Any]:
        """
        Execute Stage 4: generate/reuse locked Character Reference Sheets + prompt+plate per scene.
        """
        assets_dir = os.path.join(output_dir, "stage4_assets")
        chars_dir = os.path.join(assets_dir, "characters")
        scenes_dir = os.path.join(assets_dir, "scenes")
        os.makedirs(chars_dir, exist_ok=True)
        os.makedirs(scenes_dir, exist_ok=True)

        style_bible = cls.derive_style_bible(topic=topic, aspect_ratio=aspect_ratio, resolution=resolution)
        w, h = LocalFrameRenderer.parse_resolution(aspect_ratio=aspect_ratio, resolution=style_bible.resolution)
        continuity = CharacterContinuityEngine()
        store = bible_store or CharacterBibleStore()

        # 1. Resolve or create Character Reference Sheets & persist back to Bible
        char_lookup: Dict[str, Tuple[CharacterAnchor, str]] = {}
        char_prompts: List[Dict[str, Any]] = []
        for ch_meta in character_sheet:
            anchor = store.upsert_character(
                name=ch_meta["name"],
                role=ch_meta.get("role", "RECURRING_SUBJECT"),
                physical_description=ch_meta.get("physical_description", ""),
                personality_voice_trait=ch_meta.get("personality_voice_trait", "measured tone"),
                series_id=series_id,
                lighting_style=style_bible.lighting_style,
                allow_facial_features=True,
            )
            continuity.characters[anchor.character_id] = anchor
            ref_path = anchor.canonical_ref_image_path
            if not ref_path or not os.path.exists(ref_path):
                ref_path = os.path.join(chars_dir, f"ref_{anchor.character_id}.png")
                ref_path = cls.render_character_reference_sheet(
                    anchor, ref_path, style_bible=style_bible, visual_backend=visual_backend
                )
                anchor.canonical_ref_image_path = ref_path
                all_chars = store.load_all()
                all_chars[anchor.character_id] = anchor
                store.save_all(all_chars)
            with open(ref_path, "rb") as _rf:
                ref_sha12 = hashlib.sha256(_rf.read()).hexdigest()[:12]
            char_lookup[anchor.character_id] = (anchor, ref_path)
            char_lookup[anchor.name.lower()] = (anchor, ref_path)
            char_prompts.append({
                "character_id": anchor.character_id,
                "name": anchor.name,
                "consistency_seed": anchor.consistency_seed,
                "ref_image_path": ref_path,
                "ref_image_sha256": ref_sha12,
                "prompt_fragment": anchor.get_prompt_fragment(faceless=False),
            })

        # 2. Generate Scene Visual Prompts + Composed Image Plates
        scene_outputs: List[Dict[str, Any]] = []
        for idx, sc in enumerate(scenes, start=1):
            sc_num = int(sc.get("scene_number", idx))
            emo = str(sc.get("emotion_tag", "curiosity")).lower()
            sc_char_ids: List[str] = list(sc.get("character_ids") or [])
            matched_sheets: List[Tuple[CharacterAnchor, str]] = []
            matched_names: List[str] = []
            for cid in sc_char_ids:
                pair = char_lookup.get(cid) or char_lookup.get(cid.lower())
                if pair:
                    matched_sheets.append(pair)
                    matched_names.append(pair[0].name)

            # Fallback character matching if character names mentioned inside narration
            narration = str(sc.get("narration_text", ""))
            if not matched_sheets:
                nar_low = narration.lower()
                for key, pair in char_lookup.items():
                    if not key.startswith("CHAR_") and key in nar_low and pair not in matched_sheets:
                        matched_sheets.append(pair)
                        matched_names.append(pair[0].name)
                        sc_char_ids.append(pair[0].character_id)

            raw_vis = str(sc.get("visual_brief") or narration[:160])
            continuity_tokens = " | ".join(pair[0].get_prompt_fragment(faceless=False) for pair in matched_sheets)
            locked_prompt = (
                f"{continuity_tokens + ' | ' if continuity_tokens else ''}"
                f"Scene {sc_num} ({emo}): {raw_vis}. "
                f"Style: {style_bible.art_style}, palette: {style_bible.color_palette}, "
                f"lighting: {style_bible.lighting_style}, {aspect_ratio} aspect ratio, seed: {style_bible.style_seed + sc_num}."
            )

            art_path = os.path.join(scenes_dir, f"scene_{sc_num:03d}_art.png")
            plate_path = os.path.join(scenes_dir, f"scene_{sc_num:03d}_plate.png")

            # Optional Cloud Gemini multi-reference image synthesis
            cloud_ok = False
            if visual_backend == "gemini" or (
                visual_backend == "auto" and (os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY"))
            ):
                cloud_ok = cls._try_gemini_image(
                    prompt=locked_prompt,
                    out_path=art_path,
                    aspect_ratio=aspect_ratio,
                    ref_image_paths=[p[1] for p in matched_sheets],
                )
            if not cloud_ok:
                cls.render_procedural_scene_artwork(
                    scene_number=sc_num,
                    visual_prompt=locked_prompt,
                    emotion_tag=emo,
                    width=w,
                    height=h,
                    out_art_path=art_path,
                    character_sheets=matched_sheets,
                    style_seed=style_bible.style_seed,
                )

            import re as _re_vis
            seg = SceneSegment(
                scene_id=sc_num,
                timestamp_start_sec=0.0,
                timestamp_end_sec=float(sc.get("estimated_duration_sec", 8.0)),
                spoken_text={"en": narration},
                visual_prompt=locked_prompt,
                camera_motion=str(sc.get("camera_motion", "slow_push_in")),
                character_anchor=matched_names[0] if matched_names else None,
            )
            num_matches = _re_vis.findall(r"(\d+(?:\.\d+)?)\s*(%|x|B|Cr|bps)", narration)
            if num_matches:
                gauges = []
                for idx_m, (val_s, unit_s) in enumerate(num_matches[:2]):
                    v_f = min(100.0, max(1.0, float(val_s)))
                    mx_f = 100.0 if unit_s == "%" else max(100.0, v_f * 1.25)
                    gauges.append({"label": f"SIGNAL #{idx_m + 1}", "value": v_f, "max_value": mx_f, "unit": unit_s})
                setattr(seg, "telemetry_data", {"gauges": gauges})
            LocalFrameRenderer.render_scene_slide(
                scene=seg,
                scene_idx=sc_num,
                total_scenes=len(scenes),
                out_path=plate_path,
                topic=topic,
                aspect_ratio=aspect_ratio,
                resolution=f"{w}x{h}",
                bg_image_path=art_path,
                emotion_tag=emo,
                channel_name=channel_name,
                logo_path=logo_path,
                hide_default_watermark=True,
                minimal_text_overlay=True,
            )

            char_hash_map = {cp["character_id"]: cp["ref_image_sha256"] for cp in char_prompts}
            dedup_cids = list(dict.fromkeys(sc_char_ids))
            scene_outputs.append({
                "scene_number": sc_num,
                "emotion_tag": emo,
                "character_ids": dedup_cids,
                "character_ref_hashes": {cid: char_hash_map[cid] for cid in dedup_cids if cid in char_hash_map},
                "image_prompt": locked_prompt,
                "art_path": art_path,
                "image_path": plate_path,
                "camera_motion": seg.camera_motion,
            })

        return {
            "style_bible": style_bible.to_dict(),
            "character_sheets": char_prompts,
            "scene_visuals": scene_outputs,
        }
