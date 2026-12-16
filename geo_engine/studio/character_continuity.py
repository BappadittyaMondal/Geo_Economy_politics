"""
Character and Environment Continuity Engine.
Ensures visual consistency across scenes by locking visual tokens, seeds,
and lighting archetypes for recurring characters and settings.
"""

from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional
import json
import os
import re
import hashlib


@dataclass
class CharacterAnchor:
    """Immutable visual and vocal anchor for a recurring character across scenes and series."""
    character_id: str
    name: str
    archetype: str
    visual_descriptor: str
    faceless_representation: str
    consistency_seed: int
    lighting_style: str = "cinematic chiaroscuro, 8k resolution, volumetric lighting"
    role: str = "RECURRING_SUBJECT"
    personality_voice_trait: str = "measured analytical tone"
    canonical_ref_image_path: Optional[str] = None
    series_id: str = "default"
    allow_facial_features: bool = False

    def get_prompt_fragment(self, faceless: Optional[bool] = None) -> str:
        """Return the locked visual prompt fragment for image/video generation."""
        use_faceless = (not self.allow_facial_features) if faceless is None else bool(faceless)
        rep = self.faceless_representation if use_faceless else (
            f"expressive portrait keeping identical costume/hair/build, voice vibe: {self.personality_voice_trait}"
        )
        ref_note = f", ref_sheet={os.path.basename(self.canonical_ref_image_path)}" if self.canonical_ref_image_path else ""
        return (
            f"[{self.character_id}: {self.visual_descriptor}, "
            f"role: {self.role}, representation: {rep}, "
            f"style: {self.lighting_style}, seed: {self.consistency_seed}{ref_note}]"
        )

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CharacterAnchor":
        return cls(
            character_id=str(data["character_id"]),
            name=str(data["name"]),
            archetype=str(data.get("archetype", "CUSTOM")),
            visual_descriptor=str(data.get("visual_descriptor") or data.get("physical_description") or ""),
            faceless_representation=str(data.get("faceless_representation", "dramatic backlit silhouette")),
            consistency_seed=int(data.get("consistency_seed", 424242)),
            lighting_style=str(data.get("lighting_style", "cinematic chiaroscuro, 8k resolution, volumetric lighting")),
            role=str(data.get("role", "RECURRING_SUBJECT")),
            personality_voice_trait=str(data.get("personality_voice_trait", "measured analytical tone")),
            canonical_ref_image_path=data.get("canonical_ref_image_path"),
            series_id=str(data.get("series_id", "default")),
            allow_facial_features=bool(data.get("allow_facial_features", False)),
        )


@dataclass
class EnvironmentAnchor:
    """Immutable visual anchor for a recurring scene environment."""
    environment_id: str
    name: str
    setting_type: str
    visual_descriptor: str
    color_palette: str
    camera_mood: str
    consistency_seed: int

    def get_prompt_fragment(self) -> str:
        """Return the locked environment prompt fragment."""
        return (
            f"[{self.environment_id}: {self.visual_descriptor}, "
            f"palette: {self.color_palette}, mood: {self.camera_mood}, seed: {self.consistency_seed}]"
        )


class CharacterContinuityEngine:
    """
    Manages character and environment consistency across a multi-scene film production.
    Enforces anti-hallucination and faceless compliance rules.
    """

    # Pre-calibrated archetypes for historical, economic, and civilizational entities
    CANONICAL_ARCHETYPES = {
        "sovereign_leader": {
            "archetype": "SOVEREIGN_LEADER",
            "visual_descriptor": "dignified statesman silhouette with formal ceremonial stole, standing before sovereign seal",
            "faceless": "shadow silhouette with subtle amber rim-lighting, no facial features depicted",
        },
        "warrior_monarch": {
            "archetype": "EPIC_WARRIOR_MONARCH",
            "visual_descriptor": "towering ancient monarch in ornate bronze and gold ceremonial cuirass armor, regal presence",
            "faceless": "heroic chiaroscuro silhouette, glowing armor highlights, back to camera or shadowed profile",
        },
        "central_banker": {
            "archetype": "FINANCIAL_CUSTODIAN",
            "visual_descriptor": "formal executive silhouette in dark tailored suit examining glowing balance sheet ledger",
            "faceless": "shadowed figure in minimalist glass boardroom, illuminated by financial data projections",
        },
        "vedic_rishi": {
            "archetype": "CIVILIZATIONAL_SAGE",
            "visual_descriptor": "venerable contemplative sage in saffron robes seated beside sacred fire altar, profound composure",
            "faceless": "serene silhouette beside sacred flames, golden smoke highlights, dignified posture",
        },
        "artisan_citizen": {
            "archetype": "SOVEREIGN_CITIZEN",
            "visual_descriptor": "skilled artisan or farmer standing in field or workshop, enduring industrious strength",
            "faceless": "warm amber backlit silhouette against golden harvest or forge embers",
        },
    }

    CANONICAL_ENVIRONMENTS = {
        "gold_vault": {
            "setting_type": "SOVEREIGN_TREASURY",
            "visual_descriptor": "massive subterranean granite vault with reinforced blast doors and stacked 24k gold bullion bars",
            "color_palette": "lustrous deep gold reflections against cold polished dark slate",
            "camera_mood": "reverent, impenetrable, heavy gravitas",
        },
        "maritime_chokepoint": {
            "setting_type": "STRATEGIC_WATERS",
            "visual_descriptor": "narrow maritime strait flanked by rugged arid coastal mountains with cargo supertankers in transit",
            "color_palette": "deep nautical navy, twilight amber and sunset crimson reflections",
            "camera_mood": "tense geopolitical friction, vast scale",
        },
        "ancient_citadel": {
            "setting_type": "PURANIC_CITADEL",
            "visual_descriptor": "colossal monolithic red sandstone and granite palace fortress carved into mountain peaks with brass braziers",
            "color_palette": "terracotta red, burnished bronze, dramatic twilight sky",
            "camera_mood": "epic civilizational majesty, timeless grandeur",
        },
        "financial_capitol": {
            "setting_type": "MODERN_METROPOLIS",
            "visual_descriptor": "towering neoclassical parliament and central bank facades silhouetted against glowing digital ticker data",
            "color_palette": "obsidian black, cold steel blue, glowing amber data lines",
            "camera_mood": "analytical forensic urgency, systemic crisis",
        },
    }

    def __init__(self):
        self.characters: Dict[str, CharacterAnchor] = {}
        self.environments: Dict[str, EnvironmentAnchor] = {}

    def register_or_derive_character(self, name: str, raw_context: str = "") -> CharacterAnchor:
        """Extract or create a locked character anchor from raw text context."""
        slug = re.sub(r"[^a-zA-Z0-9]+", "_", name.strip().lower())
        char_id = f"CHAR_{slug.upper()[:16]}"

        if char_id in self.characters:
            return self.characters[char_id]

        # Deterministic seed from name
        seed = int(hashlib.sha256(name.encode("utf-8")).hexdigest()[:8], 16) % 1000000

        # Match canonical archetype or derive
        matched_arch = "artisan_citizen"
        context_lower = (name + " " + raw_context).lower()

        if any(w in context_lower for w in ["king", "warrior", "vaali", "ravana", "caesar", "general", "army"]):
            matched_arch = "warrior_monarch"
        elif any(w in context_lower for w in ["ruler", "prime minister", "president", "emperor", "modi", "trump"]):
            matched_arch = "sovereign_leader"
        elif any(w in context_lower for w in ["bank", "fed", "treasury", "investor", "fund", "wall street"]):
            matched_arch = "central_banker"
        elif any(w in context_lower for w in ["rishi", "sage", "narada", "shankaracharya", "vedic", "guru"]):
            matched_arch = "vedic_rishi"

        template = self.CANONICAL_ARCHETYPES[matched_arch]

        anchor = CharacterAnchor(
            character_id=char_id,
            name=name,
            archetype=template["archetype"],
            visual_descriptor=f"{name.title()} as {template['visual_descriptor']}",
            faceless_representation=template["faceless"],
            consistency_seed=seed,
        )
        self.characters[char_id] = anchor
        return anchor

    def register_or_derive_environment(self, location_name: str, raw_context: str = "") -> EnvironmentAnchor:
        """Extract or create a locked environment anchor."""
        slug = re.sub(r"[^a-zA-Z0-9]+", "_", location_name.strip().lower())
        env_id = f"ENV_{slug.upper()[:16]}"

        if env_id in self.environments:
            return self.environments[env_id]

        seed = int(hashlib.sha256(location_name.encode("utf-8")).hexdigest()[:8], 16) % 1000000
        context_lower = (location_name + " " + raw_context).lower()

        matched_env = "financial_capitol"
        if any(w in context_lower for w in ["gold", "vault", "bullion", "treasury", "fort knox", "rbi"]):
            matched_env = "gold_vault"
        elif any(w in context_lower for w in ["sea", "strait", "ocean", "hormuz", "malacca", "tanker", "port"]):
            matched_env = "maritime_chokepoint"
        elif any(w in context_lower for w in ["kishkindha", "ayodhya", "lanka", "rome", "cave", "temple", "fort"]):
            matched_env = "ancient_citadel"

        template = self.CANONICAL_ENVIRONMENTS[matched_env]

        anchor = EnvironmentAnchor(
            environment_id=env_id,
            name=location_name,
            setting_type=template["setting_type"],
            visual_descriptor=f"{location_name.title()}: {template['visual_descriptor']}",
            color_palette=template["color_palette"],
            camera_mood=template["camera_mood"],
            consistency_seed=seed,
        )
        self.environments[env_id] = anchor
        return anchor

    def lock_scene_prompt(
        self,
        base_prompt: str,
        char_names: List[str],
        env_name: Optional[str] = None,
        aspect_ratio: str = "16:9",
        style_bible: Optional[str] = None,
        faceless: Optional[bool] = None,
        emotion_tag: Optional[str] = None,
    ) -> str:
        """
        Assemble a consistent visual prompt injecting locked character and environment tags.
        Supports dynamic aspect ratios (16:9, 9:16, 1:1) and portrait vs faceless continuity.
        """
        tokens = []
        if env_name:
            env = self.register_or_derive_environment(env_name)
            tokens.append(env.get_prompt_fragment())

        for cname in char_names:
            char = self.register_or_derive_character(cname)
            tokens.append(char.get_prompt_fragment(faceless=faceless))

        clean_aspect = (aspect_ratio or "16:9").strip()
        style_suffix = style_bible or "photorealistic, documentary grading"
        mood_clause = f", emotional atmosphere: {emotion_tag}" if emotion_tag else ""
        continuity_header = " | ".join(tokens)
        if continuity_header:
            return (
                f"{continuity_header} | Cinematic 4K scene: {base_prompt}, "
                f"{clean_aspect} aspect ratio, {style_suffix}{mood_clause}."
            )
        return (
            f"Cinematic 4K scene: {base_prompt}, {clean_aspect} aspect ratio, "
            f"{style_suffix}{mood_clause}."
        )


class CharacterBibleStore:
    """
    Persistent cross-video / series Character Reference Store.
    Synchronizes character visual descriptions, voice traits, seeds, and reference sheet paths
    across JSON, Markdown reference doc, and isolated EventStore SQLite tables.
    """

    DEFAULT_DIR = os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
        "data",
    )

    def __init__(
        self,
        json_path: Optional[str] = None,
        markdown_path: Optional[str] = None,
        db_path: Optional[str] = None,
        sync_sqlite: bool = True,
    ):
        self.json_path = json_path or os.path.join(self.DEFAULT_DIR, "character_bible.json")
        self.markdown_path = markdown_path or os.path.join(self.DEFAULT_DIR, "CHARACTER_REFERENCE_BIBLE.md")
        self.db_path = db_path
        self.sync_sqlite = sync_sqlite
        os.makedirs(os.path.dirname(os.path.abspath(self.json_path)), exist_ok=True)
        os.makedirs(os.path.dirname(os.path.abspath(self.markdown_path)), exist_ok=True)

    def load_all(self) -> Dict[str, CharacterAnchor]:
        """Load persisted character anchors from JSON (merged with SQLite if enabled)."""
        chars: Dict[str, CharacterAnchor] = {}
        if os.path.exists(self.json_path):
            try:
                with open(self.json_path, "r", encoding="utf-8") as f:
                    raw = json.load(f)
                if isinstance(raw, dict):
                    for cid, payload in raw.items():
                        if isinstance(payload, dict):
                            chars[cid] = CharacterAnchor.from_dict(payload)
            except Exception:
                pass
        if self.sync_sqlite:
            try:
                from geo_engine.storage.event_store import EventStore
                store = EventStore(db_path=self.db_path)
                for row in store.list_creator_characters(limit=500):
                    cid = row["character_id"]
                    if cid not in chars:
                        chars[cid] = CharacterAnchor.from_dict({
                            **row,
                            "visual_descriptor": row.get("physical_description", ""),
                            "faceless_representation": row.get("metadata", {}).get(
                                "faceless_representation", "dramatic backlit silhouette"
                            ),
                            "lighting_style": row.get("style_token") or "cinematic chiaroscuro, 8k resolution",
                            "allow_facial_features": row.get("metadata", {}).get("allow_facial_features", True),
                        })
            except Exception:
                pass
        return chars

    def upsert_character(
        self,
        name: str,
        role: str,
        physical_description: str,
        personality_voice_trait: str,
        *,
        series_id: str = "default",
        lighting_style: str = "cinematic chiaroscuro, high-contrast film grain",
        canonical_ref_image_path: Optional[str] = None,
        allow_facial_features: bool = True,
        archetype: str = "CREATOR_STORY_CHARACTER",
    ) -> CharacterAnchor:
        """Retrieve existing series character if already defined, or create and persist a locked anchor."""
        slug = re.sub(r"[^a-zA-Z0-9]+", "_", name.strip().lower()).strip("_") or "character"
        series_slug = re.sub(r"[^a-zA-Z0-9]+", "_", (series_id or "default").strip().lower()).strip("_")
        # Include series scope when non-default so series keep separate continuities while reusing inside the series
        char_id = (
            f"CHAR_{slug.upper()[:18]}"
            if series_slug in ("", "default")
            else f"CHAR_{series_slug[:6].upper()}_{slug.upper()[:14]}"
        )
        existing = self.load_all()
        if char_id in existing:
            cur = existing[char_id]
            updated = False
            if canonical_ref_image_path and not cur.canonical_ref_image_path:
                cur.canonical_ref_image_path = canonical_ref_image_path
                updated = True
            if role and cur.role == "RECURRING_SUBJECT":
                cur.role = role
                updated = True
            if updated:
                existing[char_id] = cur
                self.save_all(existing)
            return cur

        seed = int(hashlib.sha256(f"{series_slug}:{name.strip().lower()}".encode("utf-8")).hexdigest()[:8], 16) % 1000000
        anchor = CharacterAnchor(
            character_id=char_id,
            name=name.strip(),
            archetype=archetype,
            visual_descriptor=physical_description.strip(),
            faceless_representation=f"dramatic backlit silhouette of {physical_description.strip()}",
            consistency_seed=seed,
            lighting_style=lighting_style,
            role=role.strip() or "RECURRING_SUBJECT",
            personality_voice_trait=personality_voice_trait.strip() or "measured analytical tone",
            canonical_ref_image_path=canonical_ref_image_path,
            series_id=series_id or "default",
            allow_facial_features=allow_facial_features,
        )
        existing[char_id] = anchor
        self.save_all(existing)
        return anchor

    def save_all(self, chars: Dict[str, CharacterAnchor]) -> None:
        """Atomically persist character bible to JSON, Markdown doc, and isolated SQLite table."""
        payload = {cid: c.to_dict() for cid, c in sorted(chars.items())}
        with open(self.json_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

        md_lines = [
            "# Persistent Character Reference Bible",
            "",
            "Canonical visual & vocal character specifications preserved for cross-stage & multi-episode series continuity.",
            "",
            "| Character ID | Name | Series | Role | Seed | Physical Visual Description | Personality / Voice Trait | Ref Sheet |",
            "| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :--- |",
        ]
        for cid, c in sorted(chars.items()):
            desc = c.visual_descriptor.replace("|", "\\|")
            trait = c.personality_voice_trait.replace("|", "\\|")
            ref_name = os.path.basename(c.canonical_ref_image_path) if c.canonical_ref_image_path else "pending"
            md_lines.append(
                f"| `{cid}` | {c.name} | `{c.series_id}` | {c.role} | `{c.consistency_seed}` | {desc} | {trait} | `{ref_name}` |"
            )
        with open(self.markdown_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md_lines) + "\n")

        if self.sync_sqlite:
            try:
                from geo_engine.storage.event_store import EventStore
                store = EventStore(db_path=self.db_path)
                for cid, c in chars.items():
                    store.upsert_creator_character({
                        "character_id": cid,
                        "name": c.name,
                        "role": c.role,
                        "physical_description": c.visual_descriptor,
                        "personality_voice_trait": c.personality_voice_trait,
                        "archetype": c.archetype,
                        "style_token": c.lighting_style,
                        "consistency_seed": c.consistency_seed,
                        "canonical_ref_image_path": c.canonical_ref_image_path,
                        "series_id": c.series_id,
                        "metadata": {
                            "faceless_representation": c.faceless_representation,
                            "allow_facial_features": c.allow_facial_features,
                        },
                    })
            except Exception:
                pass
