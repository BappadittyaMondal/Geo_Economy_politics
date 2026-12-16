"""
Local Frame Renderer & Visual Plate Generator.
Renders broadcast-quality 1080p cinematic slides with telemetry typography,
dark gradient overlays, domain badges, and character/environment anchors.
Operates 100% offline with zero external network dependencies to eliminate black screens.
"""

import os
import re
import pathlib
from typing import Optional, Dict, Any, List, Tuple
from PIL import Image, ImageDraw, ImageFont, ImageOps

from .script_architect import SceneSegment


class LocalFrameRenderer:
    """
    Synthesizes crisp, high-contrast, broadcast-ready visual plates across
    16:9, 9:16, 1:1, and custom resolutions using Pillow.
    """

    EMOTION_ACCENTS: Dict[str, Tuple[int, int, int]] = {
        "curiosity": (245, 158, 11),
        "tension": (239, 68, 68),
        "humor": (249, 115, 22),
        "awe": (56, 189, 248),
        "sadness": (99, 102, 241),
        "relief": (20, 184, 166),
        "triumph": (34, 197, 94),
    }

    @classmethod
    def parse_resolution(
        cls,
        aspect_ratio: str = "16:9",
        resolution: Optional[str] = None,
    ) -> Tuple[int, int]:
        """Resolve exact even (width, height) pixel dimensions from explicit resolution or aspect ratio."""
        if resolution:
            m = re.match(r"^\s*(\d{3,4})\s*[xX×]\s*(\d{3,4})\s*$", str(resolution))
            if m:
                w = int(m.group(1))
                h = int(m.group(2))
                return (w - (w % 2), h - (h % 2))
            res_low = str(resolution).strip().lower()
            presets = {
                "1080p": {"16:9": (1920, 1080), "9:16": (1080, 1920), "1:1": (1080, 1080)},
                "720p": {"16:9": (1280, 720), "9:16": (720, 1280), "1:1": (720, 720)},
                "4k": {"16:9": (3840, 2160), "9:16": (2160, 3840), "1:1": (2160, 2160)},
            }
            if res_low in presets:
                return presets[res_low].get(aspect_ratio, presets[res_low]["16:9"])
        if aspect_ratio == "9:16":
            return (1080, 1920)
        if aspect_ratio == "1:1":
            return (1080, 1080)
        return (1920, 1080)

    @classmethod
    def get_system_font(cls, size: int, bold: bool = False, is_indic: bool = False) -> ImageFont.ImageFont:
        """Loads system TrueType font or falls back gracefully to default PIL font."""
        if is_indic:
            indic_paths = [
                "C:/Windows/Fonts/NirmalaB.ttf" if bold else "C:/Windows/Fonts/Nirmala.ttf",
                "C:/Windows/Fonts/mangal.ttf",
                "C:/Windows/Fonts/vrinda.ttf",
                "/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf" if bold else "/usr/share/fonts/truetype/freefont/FreeSerif.ttf",
                "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            ]
            for p in indic_paths:
                if os.path.exists(p):
                    try:
                        return ImageFont.truetype(p, size)
                    except Exception:
                        pass

        font_paths = [
            "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
            "C:/Windows/Fonts/segoeui.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
        for p in font_paths:
            if os.path.exists(p):
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    pass
        return ImageFont.load_default()

    @classmethod
    def render_scene_slide(
        cls,
        scene: SceneSegment,
        scene_idx: int,
        total_scenes: int,
        out_path: str,
        topic: str = "SOVEREIGN INTELLIGENCE",
        aspect_ratio: str = "16:9",
        bg_image_path: Optional[str] = None,
        resolution: Optional[str] = None,
        emotion_tag: Optional[str] = None,
        channel_name: Optional[str] = None,
        logo_path: Optional[str] = None,
        hide_default_watermark: bool = False,
        minimal_text_overlay: bool = False,
    ) -> str:
        """
        Renders a cinematic graphic plate for a single scene across 16:9, 9:16, 1:1, or custom resolution.
        """
        width, height = cls.parse_resolution(aspect_ratio=aspect_ratio, resolution=resolution)

        # 1. Base Canvas (aspect-preserving ImageOps.fit so 9:16 / 1:1 never distort)
        if isinstance(bg_image_path, str) and os.path.exists(bg_image_path):
            try:
                base = Image.open(bg_image_path).convert("RGB")
                base = ImageOps.fit(base, (width, height), method=Image.Resampling.LANCZOS)
            except Exception:
                base = Image.new("RGB", (width, height), (15, 23, 42))
        else:
            base = Image.new("RGB", (width, height), (10, 15, 28))

        # 2. Add subtle bottom gradient scrim for readability while preserving central artwork
        gradient = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw_grad = ImageDraw.Draw(gradient)
        vignette_start = int(height * (0.68 if minimal_text_overlay else 0.55))
        for y in range(vignette_start, height):
            alpha = int((190 if minimal_text_overlay else 245) * ((y - vignette_start) / float(max(1, height - vignette_start))))
            draw_grad.line([(0, y), (width, y)], fill=(8, 12, 22, alpha))
        base.paste(gradient, (0, 0), gradient)

        # 3. Typography & Graphics
        draw = ImageDraw.Draw(base)
        scale = min(width, height) / 1080.0
        font_badge = cls.get_system_font(max(14, int(20 * scale)), bold=True)
        font_title = cls.get_system_font(max(22, int(36 * scale)), bold=True)
        font_text = cls.get_system_font(max(18, int(25 * scale)), bold=False)
        font_mono = cls.get_system_font(max(13, int(18 * scale)), bold=True)

        margin_x = max(40, int(70 * scale))
        badge_top = max(30, int(50 * scale))
        accent_rgb = cls.EMOTION_ACCENTS.get((emotion_tag or "").lower(), (217, 119, 6))

        # Top emotion / domain pill badge (no redundant right-side counter duplicating SCENE XX/YY)
        badge_w = min(width - 2 * margin_x, max(240, int(380 * scale)))
        badge_h = max(32, int(42 * scale))
        badge_label = f"{emotion_tag.upper()} | SCENE {scene_idx:02d}/{total_scenes:02d}" if emotion_tag else "GEO-ECONOMIC & CIVILIZATIONAL"
        draw.rectangle([margin_x, badge_top, margin_x + badge_w, badge_top + badge_h], fill=accent_rgb)
        draw.text((margin_x + 14, badge_top + 7), badge_label, font=font_badge, fill=(255, 255, 255))

        # Optional custom logo overlay (top right corner or beside badge)
        if logo_path and os.path.exists(logo_path):
            try:
                logo_img = Image.open(logo_path).convert("RGBA")
                logo_side = max(44, int(72 * scale))
                logo_img = ImageOps.contain(logo_img, (logo_side * 2, logo_side), method=Image.Resampling.LANCZOS)
                lx = width - margin_x - logo_img.width
                ly = badge_top + badge_h + 12
                base.paste(logo_img, (lx, ly), logo_img)
                draw = ImageDraw.Draw(base)
            except Exception:
                pass

        # Character/Environment Anchor Tags if present (only when non-minimal overlay)
        if scene.character_anchor and not minimal_text_overlay and (margin_x + badge_w + 320 < width - margin_x):
            anchor_badge = f"ANCHOR: {scene.character_anchor.upper()[:20]}"
            draw.rectangle([margin_x + badge_w + 20, badge_top, margin_x + badge_w + 320, badge_top + badge_h], fill=(30, 41, 59))
            draw.text((margin_x + badge_w + 35, badge_top + 10), anchor_badge, font=font_mono, fill=(56, 189, 248))

        if not minimal_text_overlay:
            # Camera Motion Indicator
            cam_text = f"MOTION: {scene.camera_motion.upper()}"
            draw.text((max(margin_x, width - margin_x - int(240 * scale)), badge_top + 50), cam_text, font=font_mono, fill=(148, 163, 184))

            y_cursor = height - int(340 * scale)
            draw.text((margin_x, y_cursor), f"TOPIC: {topic[:55].upper()}", font=font_title, fill=accent_rgb)

            en_text = scene.spoken_text.get("en", scene.spoken_text.get("english", ""))
            if en_text:
                wrap_chars = max(36, int((width - 2 * margin_x) / (15 * scale)))
                en_lines = cls._wrap_text(en_text, max_chars=wrap_chars)
                y_cursor += int(54 * scale)
                for line in en_lines[:2]:
                    draw.text((margin_x, y_cursor), f"> {line}", font=font_text, fill=(255, 255, 255))
                    y_cursor += int(34 * scale)

            hi_text = scene.spoken_text.get("hi", scene.spoken_text.get("bn", scene.spoken_text.get("sa", "")))
            if hi_text and not cls.is_indic_text(hi_text):
                draw.text((margin_x, y_cursor + 8), f">> {hi_text[:80]}", font=font_text, fill=(226, 232, 240))
            elif hi_text:
                font_indic = cls.get_system_font(max(18, int(24 * scale)), bold=False, is_indic=True)
                draw.text((margin_x, y_cursor + 8), f">> {hi_text[:80]}...", font=font_indic, fill=(226, 232, 240))

        # 4. Optional Native Telemetry Infographic Overlay (enabled across 16:9, 9:16 Shorts & compact frames >=360px)
        telemetry = getattr(scene, "telemetry_data", None) or (bg_image_path if isinstance(bg_image_path, dict) else None)
        if isinstance(telemetry, dict) and width >= 360:
            info_w = min(460, max(160, int(width * 0.36)))
            info_x = width - margin_x - info_w
            info_y = max(badge_top + badge_h + 18, int(height * 0.13))
            if "gauges" in telemetry and isinstance(telemetry["gauges"], list):
                for g in telemetry["gauges"][:3]:
                    cls.render_horizontal_bar_gauge(
                        draw,
                        x=info_x,
                        y=info_y,
                        width=info_w,
                        height=28,
                        label=g.get("label", "METRIC"),
                        value=float(g.get("value", 0.0)),
                        max_value=float(g.get("max_value", 100.0)),
                        unit=g.get("unit", ""),
                        color=g.get("color", accent_rgb),
                    )
                    info_y += 68
            elif "balance_sheet" in telemetry and isinstance(telemetry["balance_sheet"], dict):
                bs = telemetry["balance_sheet"]
                cls.render_balance_sheet_metric_panel(
                    draw,
                    x=info_x,
                    y=info_y,
                    width=info_w,
                    height=160,
                    announced_usd_b=float(bs.get("announced", 10.0)),
                    realized_usd_b=float(bs.get("realized", 1.5)),
                    haircut_pct=float(bs.get("haircut", 85.0)),
                )
            elif "escalation" in telemetry and isinstance(telemetry["escalation"], dict):
                esc = telemetry["escalation"]
                cls.render_escalation_meter(
                    draw,
                    x=info_x,
                    y=info_y,
                    width=info_w,
                    height=45,
                    provocation_index=float(esc.get("provocation_index", 0.5)),
                    threat_tier=str(esc.get("threat_tier", "ELEVATED")),
                )

        # Bottom Branding / Watermark (replaces Geo_Engine branding cleanly when channel_name set or suppressed)
        if channel_name:
            draw.line([(margin_x, height - 64), (width - margin_x, height - 64)], fill=(71, 85, 105), width=1)
            draw.text(
                (margin_x, height - 48),
                f"{channel_name.upper()} | ORIGINAL DOCUMENTARY PRODUCTION",
                font=font_mono,
                fill=(226, 232, 240),
            )
        elif not hide_default_watermark:
            draw.line([(margin_x, height - 70), (width - margin_x, height - 70)], fill=(71, 85, 105), width=1)
            draw.text(
                (margin_x, height - 55),
                "GEO_ENGINE SOVEREIGN STUDIO | BROADCAST MASTER 1080p | ZERO-HALLUCINATION",
                font=font_mono,
                fill=(148, 163, 184),
            )

        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        base.save(out_path)
        return out_path

    @staticmethod
    def is_indic_text(text: str) -> bool:
        return any(0x0900 <= ord(ch) <= 0x09FF for ch in (text or ""))

    @classmethod
    def render_branded_card(
        cls,
        out_path: str,
        channel_name: str,
        headline: str,
        subline: str = "",
        aspect_ratio: str = "16:9",
        resolution: Optional[str] = None,
        logo_path: Optional[str] = None,
        is_outro: bool = False,
    ) -> str:
        """Render an intro or outro branding slate for a user channel and logo."""
        width, height = cls.parse_resolution(aspect_ratio=aspect_ratio, resolution=resolution)
        base = Image.new("RGB", (width, height), (12, 18, 34) if not is_outro else (16, 14, 28))
        draw = ImageDraw.Draw(base)
        scale = min(width, height) / 1080.0

        # Geometric border accent
        pad = max(36, int(56 * scale))
        accent = (245, 158, 11) if not is_outro else (56, 189, 248)
        draw.rectangle([pad, pad, width - pad, height - pad], outline=accent, width=max(3, int(5 * scale)))

        y_mid = height // 2 - int(80 * scale)
        if logo_path and os.path.exists(logo_path):
            try:
                logo = Image.open(logo_path).convert("RGBA")
                max_side = max(90, int(170 * scale))
                logo = ImageOps.contain(logo, (max_side, max_side), method=Image.Resampling.LANCZOS)
                base.paste(logo, ((width - logo.width) // 2, y_mid - logo.height - 24), logo)
                draw = ImageDraw.Draw(base)
            except Exception:
                pass

        font_chan = cls.get_system_font(max(32, int(54 * scale)), bold=True)
        font_head = cls.get_system_font(max(22, int(34 * scale)), bold=True, is_indic=cls.is_indic_text(headline))
        font_sub = cls.get_system_font(max(16, int(24 * scale)), bold=False, is_indic=cls.is_indic_text(subline))

        draw.text((width // 2, y_mid), channel_name.upper()[:42], font=font_chan, fill=accent, anchor="mm")
        draw.text((width // 2, y_mid + int(68 * scale)), headline[:64], font=font_head, fill=(255, 255, 255), anchor="mm")
        if subline:
            draw.text((width // 2, y_mid + int(118 * scale)), subline[:80], font=font_sub, fill=(203, 213, 225), anchor="mm")

        os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
        base.save(out_path)
        return out_path

    @classmethod
    def render_horizontal_bar_gauge(
        cls,
        draw: ImageDraw.ImageDraw,
        x: int,
        y: int,
        width: int,
        height: int,
        label: str,
        value: float,
        max_value: float,
        unit: str = "",
        color: tuple = (245, 158, 11),
        bg_color: tuple = (30, 41, 59)
    ) -> None:
        """Renders a procedural horizontal progress gauge with label and percentage/value text."""
        font_label = cls.get_system_font(16, bold=True)
        font_val = cls.get_system_font(16, bold=True)

        ratio = max(0.0, min(1.0, value / max_value if max_value > 0 else 0.0))
        fill_w = int(width * ratio)

        # Draw Label & Metric Header
        unit_str = f" {unit}" if unit else ""
        metric_str = f"{value:.1f}/{max_value:.1f}{unit_str} ({int(ratio * 100)}%)"
        draw.text((x, y - 22), label.upper(), font=font_label, fill=(203, 213, 225))
        draw.text((x + width - 140, y - 22), metric_str, font=font_val, fill=(245, 158, 11))

        # Background Track
        draw.rectangle([x, y, x + width, y + height], fill=bg_color)
        # Active Progress Fill
        if fill_w > 0:
            draw.rectangle([x, y, x + fill_w, y + height], fill=color)
        # Border
        draw.rectangle([x, y, x + width, y + height], outline=(71, 85, 105), width=1)

    @classmethod
    def render_balance_sheet_metric_panel(
        cls,
        draw: ImageDraw.ImageDraw,
        x: int,
        y: int,
        width: int,
        height: int,
        announced_usd_b: float,
        realized_usd_b: float,
        haircut_pct: float = 85.0
    ) -> None:
        """Renders an epistemic balance sheet panel contrasting announced vs realized CapEx."""
        font_hdr = cls.get_system_font(18, bold=True)
        font_metric = cls.get_system_font(24, bold=True)
        font_sub = cls.get_system_font(14, bold=False)

        # Panel Background
        draw.rectangle([x, y, x + width, y + height], fill=(15, 23, 42), outline=(71, 85, 105), width=1)
        # Header
        draw.rectangle([x, y, x + width, y + 36], fill=(30, 41, 59))
        draw.text((x + 16, y + 8), "FORENSIC BALANCE SHEET HAIRCUT AUDIT", font=font_hdr, fill=(56, 189, 248))

        # Announced Column
        draw.text((x + 20, y + 50), "ANNOUNCED MOU", font=font_sub, fill=(148, 163, 184))
        draw.text((x + 20, y + 74), f"${announced_usd_b:.1f}B", font=font_metric, fill=(239, 68, 68))

        # Realized Column
        draw.text((x + 260, y + 50), f"REALIZED ({100-haircut_pct:.0f}% CAPEX)", font=font_sub, fill=(148, 163, 184))
        draw.text((x + 260, y + 74), f"${realized_usd_b:.1f}B", font=font_metric, fill=(34, 197, 94))

        # Bottom Haircut Status Tag
        draw.line([(x + 16, y + 118), (x + width - 16, y + 118)], fill=(51, 65, 85), width=1)
        draw.text(
            (x + 20, y + 128),
            f"EPISTEMIC RULE: {haircut_pct:.0f}% HAIRCUT APPLIED ON UNFINANCED PR MOUs",
            font=font_sub,
            fill=(245, 158, 11)
        )

    @classmethod
    def render_escalation_meter(
        cls,
        draw: ImageDraw.ImageDraw,
        x: int,
        y: int,
        width: int,
        height: int,
        provocation_index: float,
        threat_tier: str
    ) -> None:
        """Renders a multi-segmented visual threat and escalation index meter."""
        font_lbl = cls.get_system_font(16, bold=True)
        draw.text((x, y - 22), f"ESCALATION INDEX: {provocation_index:.2f} [{threat_tier}]", font=font_lbl, fill=(239, 68, 68))

        # 4 Color Segments
        seg_w = width // 4
        colors = [(34, 197, 94), (234, 179, 8), (249, 115, 22), (239, 68, 68)]
        for i, col in enumerate(colors):
            draw.rectangle([x + i * seg_w, y, x + (i + 1) * seg_w - 4, y + height], fill=(30, 41, 59), outline=(71, 85, 105))
            if provocation_index >= (i + 1) * 0.25:
                draw.rectangle([x + i * seg_w, y, x + (i + 1) * seg_w - 4, y + height], fill=col)
            elif provocation_index > i * 0.25:
                part_ratio = (provocation_index - i * 0.25) / 0.25
                draw.rectangle([x + i * seg_w, y, x + i * seg_w + int((seg_w - 4) * part_ratio), y + height], fill=col)

    @classmethod
    def _wrap_text(cls, text: str, max_chars: int = 80) -> List[str]:
        """Simple word-wrap helper."""
        words = text.split()
        lines = []
        current_line = []
        current_len = 0
        for w in words:
            if current_len + len(w) + 1 <= max_chars:
                current_line.append(w)
                current_len += len(w) + 1
            else:
                if current_line:
                    lines.append(" ".join(current_line))
                current_line = [w]
                current_len = len(w)
        if current_line:
            lines.append(" ".join(current_line))
        return lines
