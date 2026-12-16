"""
Autonomous 7-Stage YouTube Video Production Agent.
Coordinates Stages 1-7 sequentially with strict Pydantic validation gates,
bounded stage regeneration, isolated series Character Bible persistence,
QDT non-commutative hook optimization, and Stage 7 surgical segment repair.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import re
import subprocess
import time
import wave
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from PIL import Image, ImageStat
from pydantic import BaseModel, Field

from geo_engine.lenses.deep_tech import QuantumInformationSieve
from geo_engine.storage.event_store import EventStore
from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.video.transcript_engine import VideoTranscriptEngine

from .character_continuity import CharacterBibleStore
from .frame_renderer import LocalFrameRenderer
from .script_architect import VideoLanguage
from .video_assembler import VideoAssembler
from .visual_factory import Stage4VisualFactory
from .voice_synthesizer import MultilingualVoiceSynthesizer


EMOTION_VOCABULARY: Tuple[str, ...] = (
    "curiosity",
    "tension",
    "humor",
    "awe",
    "sadness",
    "relief",
    "triumph",
)


class PipelineInputs(BaseModel):
    """Strict 5-input creator contract plus inferred operational parameters."""
    topic: str = Field(..., min_length=2)
    target_length_min: float = Field(default=3.0, ge=0.5, le=45.0)
    aspect_ratio: str = Field(default="16:9")
    resolution: Optional[str] = Field(default=None)
    fps: int = Field(default=30, ge=15, le=60)
    channel_name: Optional[str] = Field(default=None)
    logo_path: Optional[str] = Field(default=None)
    # Inferred / internal runtime controls
    language: Optional[str] = Field(default=None)
    max_exposition_sec: Optional[float] = Field(default=None)
    burn_subtitles: bool = Field(default=True)
    series_id: str = Field(default="default")
    tts_backend: str = Field(default="auto")
    voice_preset: str = Field(default="human")
    clause_modulation: bool = Field(default=True)
    visual_backend: str = Field(default="auto")
    allow_online_research: bool = Field(default=False)
    allow_geo_brain: bool = Field(default=True)
    output_dir: Optional[str] = Field(default=None)
    db_path: Optional[str] = Field(default=None)
    bible_dir: Optional[str] = Field(default=None)


class Stage1ResearchOutput(BaseModel):
    """Stage 1 structured research and single-paragraph creative angle."""
    topic: str
    domain_profile: str
    language_code: str
    key_facts: List[str] = Field(default_factory=list)
    lesser_known_angles: List[str] = Field(default_factory=list)
    existing_popular_videos: List[Dict[str, str]] = Field(default_factory=list)
    curiosity_gaps: List[str] = Field(default_factory=list)
    creative_angle: str
    core_question_or_promise: str
    kb_discourse_ids: List[str] = Field(default_factory=list)
    kb_discourse_sections: List[int] = Field(default_factory=list)

    def validate_gate(self) -> Tuple[bool, List[str]]:
        errs: List[str] = []
        if len(self.key_facts) < 3:
            errs.append("Stage 1 requires >= 3 verified/curated key facts.")
        angle_words = len((self.creative_angle or "").split())
        if angle_words < 22:
            errs.append(f"Stage 1 creative_angle too short ({angle_words} words; need 1 full paragraph >= 22 words).")
        if "\n\n" in (self.creative_angle or "").strip():
            errs.append("Stage 1 creative_angle must be a single concise paragraph.")
        if not (self.core_question_or_promise or "").strip():
            errs.append("Stage 1 missing core_question_or_promise.")
        if not self.curiosity_gaps:
            errs.append("Stage 1 missing audience curiosity_gaps.")
        return len(errs) == 0, errs


class ScriptScene(BaseModel):
    """Canonical Stage 2/3 scene item."""
    scene_number: int
    narration_text: str
    emotion_tag: str
    estimated_duration_sec: float
    beat_role: str = "RISING_BEAT"
    character_ids: List[str] = Field(default_factory=list)
    visual_brief: str = ""
    camera_motion: str = "slow_push_in"
    is_callback: bool = False


class DraftScriptOutput(BaseModel):
    """Stage 2 structured scene list."""
    target_length_sec: float
    scenes: List[ScriptScene] = Field(default_factory=list)

    def validate_gate(self) -> Tuple[bool, List[str]]:
        errs: List[str] = []
        if len(self.scenes) < 4:
            errs.append(f"Stage 2 requires >= 4 scenes, got {len(self.scenes)}.")
            return False, errs
        hook = self.scenes[0]
        if not (5.0 <= hook.estimated_duration_sec <= 15.0):
            errs.append(f"Stage 2 hook duration {hook.estimated_duration_sec}s must be strictly within [5s, 15s].")
        hook_low = hook.narration_text.strip().lower()
        for slow_prefix in ("welcome everyone", "hello everyone", "today we will discuss", "in this video we are going to"):
            if hook_low.startswith(slow_prefix):
                errs.append(f"Stage 2 hook violates no-slow-intro rule (starts with '{slow_prefix}').")
        prev_emo = None
        for sc in self.scenes:
            if not sc.narration_text.strip():
                errs.append(f"Scene {sc.scene_number} narration_text is empty.")
            if sc.emotion_tag not in EMOTION_VOCABULARY:
                errs.append(f"Scene {sc.scene_number} invalid emotion_tag '{sc.emotion_tag}'.")
            if prev_emo is not None and sc.emotion_tag == prev_emo:
                errs.append(f"Consecutive scenes share identical emotion '{sc.emotion_tag}' at scene {sc.scene_number}.")
            prev_emo = sc.emotion_tag
        if not any(s.beat_role == "CLIMAX_PAYOFF" for s in self.scenes):
            errs.append("Stage 2 missing CLIMAX_PAYOFF scene.")
        if not any(s.beat_role == "CTA_OUTRO" for s in self.scenes):
            errs.append("Stage 2 missing CTA_OUTRO scene.")
        return len(errs) == 0, errs


class CharacterSpec(BaseModel):
    """4-field character specification required by Stage 3 + persistent ID."""
    character_id: str
    name: str
    role: str
    physical_description: str
    personality_voice_trait: str


class PacingMapEntry(BaseModel):
    """Stage 3 pacing diagnostic entry."""
    scene_number: int
    emotion_tag: str
    duration_sec: float
    beat_role: str
    transition_type: str
    is_callback: bool = False


class ReorganizedStoryOutput(BaseModel):
    """Stage 3 outputs: revised scenes, character sheet, pacing map, QDT diagnostics."""
    revised_scenes: List[ScriptScene]
    character_sheet: List[CharacterSpec]
    pacing_map: List[PacingMapEntry]
    hook_promoted_from_scene: Optional[int] = None
    qdt_order_delta: float = 0.0
    emotion_entropy_ratio: float = 0.0
    max_exposition_cap_sec: float = 20.0
    callbacks_verified: bool = False
    safety_warnings: List[str] = Field(default_factory=list)

    def validate_gate(self) -> Tuple[bool, List[str]]:
        errs: List[str] = []
        if not self.revised_scenes or len(self.revised_scenes) != len(self.pacing_map):
            errs.append("Stage 3 mismatch between revised_scenes and pacing_map.")
        if not self.character_sheet:
            errs.append("Stage 3 must extract at least 1 character entry in character_sheet.")
        prev_emo = None
        for sc in self.revised_scenes:
            if sc.emotion_tag not in EMOTION_VOCABULARY:
                errs.append(f"Stage 3 scene {sc.scene_number} invalid emotion '{sc.emotion_tag}'.")
            if prev_emo is not None and sc.emotion_tag == prev_emo:
                errs.append(f"Stage 3 consecutive emotion repeat at scene {sc.scene_number}: '{sc.emotion_tag}'.")
            if sc.estimated_duration_sec > self.max_exposition_cap_sec + 1.5:
                errs.append(
                    f"Stage 3 scene {sc.scene_number} ({sc.estimated_duration_sec}s) exceeds max_exposition_sec {self.max_exposition_cap_sec}s."
                )
            prev_emo = sc.emotion_tag
        if len(self.revised_scenes) >= 4 and not self.callbacks_verified:
            errs.append("Stage 3 missing required mid/climax callbacks to opening hook.")
        return len(errs) == 0, errs


class AutonomousCreatorPipeline:
    """
    Coordinates the 7-stage autonomous video production agent cleanly with isolated
    Character Bible persistence, QDT hook optimization, audio-first NLE, and Stage 7 repair.
    """

    # ------------------------------------------------------------------
    # Input Inference Helpers (Rules: ask only 5 inputs, infer everything else)
    # ------------------------------------------------------------------
    @staticmethod
    def infer_parameters(inputs: PipelineInputs) -> Dict[str, Any]:
        topic = inputs.topic.strip()
        low = topic.lower()

        # Infer language cleanly: Sanskrit/Devanagari markers, Bengali glyphs, Hindi glyphs/cues, else English
        lang = inputs.language
        if not lang:
            has_deva = any(0x0900 <= ord(c) <= 0x097F for c in topic)
            has_beng = any(0x0980 <= ord(c) <= 0x09FF for c in topic)
            if (has_deva and ("ः" in topic or "संस्कृत" in topic or "sanskrit" in low)) or re.search(r"\b(sanskrit|sanskritam)\b", low):
                lang = "sa"
            elif has_beng or re.search(r"\b(bengali|bangla)\b", low):
                lang = "bn"
            elif has_deva or any(
                w in low for w in ("hindi", "hinglish", "vigyan", "bharat", "jasoosi", "chanakya")
            ):
                lang = "hi"
            else:
                lang = "en"

        # Infer tighter attention-holding exposition cap {{n}} seconds by pacing bracket
        max_expo = inputs.max_exposition_sec
        if max_expo is None:
            if inputs.target_length_min <= 1.2:
                max_expo = 8.5
            elif inputs.target_length_min <= 10.0:
                max_expo = 12.0
            else:
                max_expo = 15.0

        w, h = LocalFrameRenderer.parse_resolution(aspect_ratio=inputs.aspect_ratio, resolution=inputs.resolution)
        return {
            "language": lang,
            "max_exposition_sec": float(max_expo),
            "width": w,
            "height": h,
            "fps": int(inputs.fps),
            "aspect_ratio": inputs.aspect_ratio,
        }

    # ------------------------------------------------------------------
    # STAGE 1: RESEARCH & CREATIVE ANGLE
    # ------------------------------------------------------------------
    @classmethod
    def run_stage1_research(
        cls,
        topic: str,
        *,
        language_code: str = "en",
        db_path: Optional[str] = None,
        allow_online_research: bool = False,
        allow_geo_brain: bool = True,
        attempt: int = 1,
    ) -> Stage1ResearchOutput:
        """Research key facts from EventStore KB + read-only 20-lens GeoEngine + safe gap analysis."""
        low = topic.lower()
        store = EventStore(db_path=db_path)

        # Pull verified discourses cleanly from 220 KB discourses (filtered by real topic overlap, never random generic words)
        generic_query_stops = {
            "about", "video", "story", "with", "bangla", "bengali", "hindi", "sanskrit",
            "explanation", "documentary", "what", "when", "where", "which", "does", "from",
            "into", "over", "under", "real", "truth", "secret", "hidden", "survive", "space",
            "backfire", "domestic", "work", "make", "behind", "happens", "these", "those",
        }
        tokens = [
            w for w in re.findall(r"[A-Za-z\u0900-\u09FF]{4,}", topic)
            if w.lower() not in generic_query_stops
        ]
        kb_hits_raw: List[Dict[str, Any]] = []
        seen_sec = set()
        for tok in tokens[:5]:
            for hit in store.search_knowledge_discourses(query=tok, limit=3):
                sec_n = hit.get("section_number")
                if sec_n not in seen_sec:
                    seen_sec.add(sec_n)
                    kb_hits_raw.append(hit)
            if len(kb_hits_raw) >= 6:
                break

        # Domain classification (multilingual EN/HI/BN/SA triggers, prioritizing domain-defining forensic cues)
        if any(w in low for w in (
            "honey trap", "spy", "espionage", "blackmail", "mossad", "drdo", "kaamopadha", "upadha", "jasoosi", "insider trap",
            "हनी ट्रैप", "जासूसी", "ब्लैकमेल", "गुप्तचर", "কূটনীতি", "गुप्तचर", "कूटनीति", "গুপ্তচর", "ফাঁদ",
        )):
            domain_profile = "ESPIONAGE_PSYCHOLOGY"
        elif any(w in low for w in (
            "tariff", "gold", "debt", "bank", "currency", "economy", "inflation", "rupee", "trade war", "sanction", "brics", "fiscal", "capex", "export",
            "टैरिफ", "सोना", "मुद्रा", "अर्थव्यवस्था", "महंगाई", "रुपया", "व्यापार", "শুল্ক", "সোনা", "অর্থনীতি", "মুদ্রা", "টাকা", "বাণিজ্য", "कोष", "सुवर्ण",
        )):
            domain_profile = "GEOECONOMIC_FORENSICS"
        elif any(w in low for w in (
            "quantum", "ai", "semiconductor", "chip", "satellite", "space", "isro", "tardigrade", "biology", "science", "physics", "dna", "cell", "microbe", "crispr", "genome", "ocean", "climate", "fusion",
            "अंतरिक्ष", "विज्ञान", "क्वांटम", "जीव", "डीएनए", "মহাকাশ", "টার্ডিগ্রেড", "বিজ্ঞান", "কোয়ান্টাম", "প্রযুক্তি", "জীববিজ্ঞান", "अन्तरिक्ष", "क्वाण्टम",
        )):
            domain_profile = "DEEP_TECH_SCIENCE"
        elif any(w in low for w in (
            "history", "ancient", "vedic", "sinauli", "ramayan", "mahabharat", "empire", "civilization", "sanatan", "dharma", "itihasa", "archaeology", "ashoka", "gupta", "chola",
            "इतिहास", "सभ्यता", "प्राचीन", "सिनौली", "वेद", "महाभारत", "রাमायण", "ইতিহাস", "সভ্যতা", "প্রাচীন", "সিনৌলি", "पुरातत्त्व", "इतिहासः",
        )):
            domain_profile = "CIVILIZATIONAL_ITIHASA"
        elif any(w in low for w in ("chanakya", "cyber", "intelligence", "चाणक्य", "চাণক্য")):
            domain_profile = "ESPIONAGE_PSYCHOLOGY"
        else:
            domain_profile = "MULTIDOMAIN_EDUTAINMENT"

        # Score and retain ONLY domain/topic-relevant KB hits so science/tech topics never ingest unrelated politics
        kb_hits: List[Dict[str, Any]] = []
        tok_lows = [t.lower() for t in tokens]
        for hit in kb_hits_raw:
            htxt = f"{hit.get('title', '')} {hit.get('key_thesis', '')} {hit.get('domain_category', '')}".lower()
            overlap = sum(1 for t in tok_lows if t in htxt)
            cat_low = str(hit.get("domain_category", "")).lower()
            min_overlap = 2 if domain_profile in ("DEEP_TECH_SCIENCE", "MULTIDOMAIN_EDUTAINMENT") else 1
            if overlap >= min_overlap or any(
                (domain_profile == "ESPIONAGE_PSYCHOLOGY" and k in cat_low) for k in ("espionage", "intel", "upadha")
            ):
                kb_hits.append(hit)
            if len(kb_hits) >= 4:
                break

        # Read-only 20-lens GeoEngine intelligence bridge (strict persist_encounter=False -> zero DB leakage)
        geo_brain_facts: List[str] = []
        if allow_geo_brain and domain_profile in ("GEOECONOMIC_FORENSICS", "ESPIONAGE_PSYCHOLOGY", "CIVILIZATIONAL_ITIHASA"):
            try:
                from geo_engine.core.query_parser import QueryParser
                from geo_engine.core.models import SummitEvent
                from geo_engine.arbitration.synthesizer import SummitSynthesizer

                sq = QueryParser.parse(topic)
                s_ev = SummitEvent(
                    title=topic[:96],
                    summit_name=getattr(sq, "target_summit", "") or topic[:96],
                    year=int(getattr(sq, "year", 2026) or 2026),
                    event_type=str(getattr(sq, "event_type", "SUMMIT") or "SUMMIT"),
                    target_countries=list(getattr(sq, "target_countries", []) or ["India"]),
                    metadata={"raw_prompt": topic},
                )
                rep = SummitSynthesizer.synthesize_report(
                    s_ev,
                    fixture_mode=False,
                    verify_claims=False,
                    learn_from_session=False,
                    persist_encounter=False,
                )
                tok_checks = [t.lower() for t in tokens if len(t) >= 4]
                plain_v = str((rep.layman_intuitive_summary or {}).get("plain_verdict") or "").strip()
                clean_pv = re.sub(r"\[[^\]]+\]", "", plain_v).strip()[:220]
                if clean_pv and len(clean_pv) >= 24 and any(t in clean_pv.lower() for t in tok_checks):
                    geo_brain_facts.append(clean_pv)
                for ns in (rep.negative_space_synopsis or [])[:3]:
                    clean_ns = re.sub(r"\[[^\]]+\]", "", str(ns or "")).strip()
                    if (
                        len(clean_ns) >= 24
                        and clean_ns not in geo_brain_facts
                        and any(t in clean_ns.lower() for t in tok_checks)
                    ):
                        geo_brain_facts.append(clean_ns[:220])
            except Exception:
                pass

        # Safe optional online popular-video gap differentiation (STRICT non-simulated guard)
        popular_videos: List[Dict[str, str]] = []
        if allow_online_research:
            try:
                import urllib.parse
                import urllib.request
                q = urllib.parse.quote_plus(topic)
                url = f"https://www.youtube.com/results?search_query={q}"
                req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=8) as resp:
                    html_txt = resp.read().decode("utf-8", errors="ignore")
                vid_matches = re.findall(r'"videoId":"([A-Za-z0-9_-]{11})".{0,350}?"title":\{"runs":\[\{"text":"([^"]+)"', html_txt)
                seen_v = set()
                for vid, vtitle in vid_matches:
                    if vid not in seen_v:
                        seen_v.add(vid)
                        popular_videos.append({
                            "video_id": vid,
                            "title": vtitle[:120],
                            "typical_gap": "Stops at headlines without tracing root incentive mechanism or actionable defense.",
                        })
                    if len(popular_videos) >= 3:
                        break
            except Exception:
                pass

        if not popular_videos:
            popular_videos = [
                {
                    "video_id": "BENCHMARK_SURVEY",
                    "title": f"Standard surface-level explainers on {topic[:48]}",
                    "typical_gap": "Recites surface trivia chronologically without an emotional paradox or practical citizen takeaway.",
                },
                {
                    "video_id": "HEADLINE_RECAP",
                    "title": f"News commentary around {topic[:48]}",
                    "typical_gap": "Misses deeper civilizational continuity, cognitive bias, and structural balance-sheet incentives.",
                },
            ]

        key_facts: List[str] = []
        if language_code == "en":
            def _clean_tts_fact(raw_txt: str) -> str:
                txt = re.sub(r"\[[^\]]+\]|`[^`]*`|\*+|#+\s*", "", raw_txt or "")
                txt = re.sub(r"\s+", " ", txt).strip(" -:*")
                if re.search(r"\bVideo\s+\d+\b|\(Channel:", txt, flags=re.IGNORECASE):
                    return ""
                return txt[:220]

            for kb in kb_hits[:3]:
                cleaned_kb = _clean_tts_fact(kb.get("key_thesis") or "")
                if cleaned_kb and len(cleaned_kb) >= 24:
                    key_facts.append(cleaned_kb)
            for gf in geo_brain_facts[:2]:
                cleaned_gf = _clean_tts_fact(gf)
                if cleaned_gf and len(cleaned_gf) >= 24 and len(key_facts) < 3 and cleaned_gf not in key_facts:
                    key_facts.append(cleaned_gf)

        domain_facts_localized: Dict[str, Dict[str, List[str]]] = {
            "ESPIONAGE_PSYCHOLOGY": {
                "en": [
                    "Chanakya's Arthashastra codified fourfold Upadha-Pariksha (Dharma, Artha, Kama, Bhaya) ~2,300 years ago to expose cognitive and romantic leverage inside state offices.",
                    "Modern insider compromises consistently exploit ego isolation and gradual micro-commitments rather than instant cash bribes.",
                    "Institutional countermeasures require behavioral red-flag detection paired with strict compartmentalized need-to-know access.",
                ],
                "hi": [
                    "चाणक्य ने 2300 साल पहले अर्थशास्त्र में उपधा-परीक्षा (धर्म, अर्थ, काम, भय) से मानसिक कमजोरी पकड़ने का सूत्र दिया था।",
                    "आधुनिक अंदरूनी सेंध पैसों से ज्यादा अकेलेपन, अहंकार और धीरे-धीरे बढ़ाए गए भरोसे का फायदा उठाती है।",
                    "बचाव के लिए व्यवहारिक सतर्कता और संवेदनशील जानकारी की सख्त सीमाबंदी दोनों एक साथ जरूरी हैं।",
                ],
                "bn": [
                    "প্রায় দুই হাজার তিনশো বছর আগে চাণক্যের অর্থশাস্ত্রে ধর্ম, অর্থ, কাম ও ভয়—এই চারটি উপধা-পরীক্ষার মাধ্যমে গোপন মানসিক দুর্বলতা চিহ্নিত করার সূত্র লেখা হয়েছিল।",
                    "আধুনিক গুপ্তচরবৃত্তি নগদ টাকার চেয়ে বেশি ব্যবহার করে একাকীত্ব, অহংকার এবং ধীরে ধীরে বাড়ানো মানসিক নির্ভরতা।",
                    "নিরাপত্তা নিশ্চিত করতে আচরণগত সতর্কতা এবং সংবেদনশীল তথ্যের কঠোর স্তরভিত্তিক সুরক্ষা একসঙ্গে প্রয়োজন।",
                ],
                "sa": [
                    "त्रयोविंशतिशतवर्षेभ्यः पूर्वं चाणक्यः अर्थशास्त्रे धर्मार्थकामभयैः चतुर्विधां उपधापरीक्षां निर्दिष्टवान्।",
                    "आधुनिक-अन्तःसन्धिषु धनलोभात् अधिकं अहंकारः एकाकिता च गुप्तचरैः उपयुज्यते।",
                    "सुरक्षायै व्यवहारजागरूकता गोपनीयतन्त्राणां च दृढं विभाजनम् उभयं आवश्यकम्।",
                ],
            },
            "GEOECONOMIC_FORENSICS": {
                "en": [
                    "Headline diplomatic pledges frequently mask huge settlement haircut gaps between ceremonial memorandums and disbursed industrial CapEx.",
                    "Central bank physical gold repatriation signals declining trust in external custodian ledger freezes under financial sanctions.",
                    "Tariff escalations and debt compounding reshape physical manufacturing supply chains long before currency headlines catch up.",
                ],
                "hi": [
                    "बड़े शिखर सम्मेलनों की घोषणाओं और जमीन पर आने वाली वास्तविक पूंजी के बीच अक्सर भारी अंतर छिपा रहता है।",
                    "केंद्रीय बैंकों द्वारा सोने की भौतिक वापसी बाहरी वित्तीय प्रतिबंधों और कस्टोडियन जोखिम से अविश्वास का संकेत देती है।",
                    "टैरिफ विवाद और कर्ज का दबाव मुद्रा बाजार से पहले ही वास्तविक विनिर्माण और सप्लाई चेन का नक्शा बदल देते हैं।",
                ],
                "bn": [
                    "বড় বাণিজ্য চুক্তির শিরোনাম আর বাস্তবে জমা পড়া মূলধনের হিসাবের মধ্যে প্রায়ই বিশাল ফাঁক লুকিয়ে থাকে।",
                    "বিভিন্ন কেন্দ্রীয় ব্যাংকের ভৌত সোনা দেশে ফিরিয়ে আনা বিদেশি আর্থিক নিষেধাজ্ঞার প্রতি গভীর অনাস্থার স্পষ্ট ইঙ্গিত।",
                    "শুল্ক যুদ্ধ এবং ঋণের চাপ কাগজের মুদ্রার আগেই বাস্তব উৎপাদন শৃঙ্খল ও বন্দর বাণিজ্যের মানচিত্র বদলে দেয়।",
                ],
                "sa": [
                    "घोषित-वाणिज्यसन्धिषु वास्तविक-पुञ्जीप्रवाहेषु च महान् भेदः प्रायः प्रच्छन्नो भवति।",
                    "केन्द्रीयकोषैः सुवर्णस्य स्वदेशप्रत्यानयनं बाह्यनियन्त्रणानां प्रति अविश्वासं सूचयति।",
                    "शुल्कयुद्धं ऋणभारश्च वास्तविक-उत्पादनशृङ्खलां मुद्राबाजारतः पूर्वमेव परिवर्तयतः।",
                ],
            },
            "DEEP_TECH_SCIENCE": {
                "en": [
                    "Extreme cellular desiccation proteins and DNA-shielding molecular complexes stabilize fragile structures under lethal radiation or space vacuum.",
                    "Breakthrough systems engineering solves single-point thermal, radiation, and cryptographic failures before catastrophic failure locks in.",
                    "Durable frontier science bridges natural biological stress adaptations directly with resilient synthetic and quantum architectures.",
                ],
                "hi": [
                    "अत्यंत प्रतिकूल अंतरिक्ष या विकिरण वातावरण में सूक्ष्म जैविक प्रोटीन और डीएनए सुरक्षा तंत्र कोशिकाओं को कांच जैसी स्थिर अवस्था में बचा लेते हैं।",
                    "आधुनिक डीप-टेक इंजीनियरिंग संकट आने से पहले ही सिंगल-पॉइंट विफलता, रेडिएशन और क्वांटम खतरे का तोड़ तैयार करती है।",
                    "प्राकृतिक जैविक लचीलापन ही भविष्य की मजबूत सामग्री, अंतरिक्ष मिशन और क्वांटम सुरक्षा की सबसे बड़ी प्रेरणा बनता है।",
                ],
                "bn": [
                    "মহাকাশের প্রচণ্ড শূন্যতা বা চরম বিকিরণের মধ্যেও বিশেষ কোষীয় প্রোটিন ও ডিএনএ সুরক্ষা বলয় প্রাণকে কাচের মতো স্থির অবস্থায় বাঁচিয়ে রাখে।",
                    "আধুনিক গভীর বিজ্ঞান ও প্রযুক্তি বড় বিপর্যয় ঘটার আগেই একক ব্যর্থতা, তাপীয় চাপ এবং কোয়ান্টাম ঝুঁকির সমাধান খোঁজে।",
                    "প্রকৃতির এই সূক্ষ্ম জৈবিক কৌশলই আজকের মহাকাশ গবেষণা এবং টেকসই প্রযুক্তি নির্মাণের মূল প্রেরণা হয়ে উঠেছে।",
                ],
                "sa": [
                    "अतिदारुण-अन्तरिक्षशून्येषु विशिष्ट-प्रोटीनकवचं जैविककोषान् अद्भुतस्थिरतया रक्षति।",
                    "आधुनिक-गहनविज्ञानं महाविपत्तेः पूर्वमेव एकबिन्दु-भङ्गस्य क्वाण्टमसङ्कटस्य च समाधानं निर्मिमीते।",
                    "प्रकृतेः एषा सूक्ष्म-जीवविद्या एव नूतन-अन्तरिक्षप्रौद्योगिक्याः आधारशिला वर्तते।",
                ],
            },
            "CIVILIZATIONAL_ITIHASA": {
                "en": [
                    "Material archaeology—from Bronze Age chariot burials at Sinauli to planned hydraulic cities—grounds textual memory in physical evidence.",
                    "Enduring civilizations survive external shocks because local institutional knowledge passes directly across generations beyond court chronicles.",
                    "Auditing primary inscriptions and material strata separately reveals where colonial or secondary translations distorted original context.",
                ],
                "hi": [
                    "सिनौली के रथों और प्राचीन जल-प्रबंधन जैसी पुरातात्विक खोजें लिखित इतिहास को ठोस भौतिक प्रमाण से जोड़ती हैं।",
                    "स्थायी सभ्यताएं बाहरी आघात झेल पाती हैं क्योंकि उनका ज्ञान केवल दरबारों तक नहीं बल्कि समाज की जड़ों में जीवित रहता है।",
                    "प्राथमिक शिलालेखों और पुरातत्व की अलग-अलग जांच करने से बाद के अनुवादों में हुई विकृतियां साफ पकड़ में आती हैं।",
                ],
                "bn": [
                    "সিনৌলির রথ থেকে শুরু করে প্রাচীন নগর-পরিকল্পনার প্রত্নতাত্ত্বিক প্রমাণ লিখিত ইতিহাসকে সরাসরি মাটির নিচের বাস্তব সাক্ষ্যের সাথে যুক্ত করে।",
                    "দীর্ঘস্থায়ী সভ্যতাগুলো বাইরের আঘাত সহ্য করে টিকে থাকে কারণ তাদের জ্ঞান শুধু রাজদরবারে নয়, সাধারণ মানুষের জীবনে প্রবাহিত থাকে।",
                    "মূল শিলালিপি ও ভৌত স্তরের পৃথক বিশ্লেষণ করলে পরবর্তীকালের অনুবাদে ঢুকে পড়া বিকৃতিগুলো স্পষ্ট ধরা পড়ে।",
                ],
                "sa": [
                    "सिनौली-रथादि-पुरातत्त्वप्रमाणानि प्राचीनं लिखितेतिहासं प्रत्यक्षभू-साक्ष्येण सह योजयन्ति।",
                    "शाश्वतसभ्यताः बाह्याघातेषु अपि तिष्ठन्ति यतः तासां ज्ञानपरम्परा जनसमाजे जीवति।",
                    "मूलशिलालेखानां पृथक् परीक्षणेन परवर्ती-व्याख्यानेषु जाताः भ्रमाः स्पष्टं प्रकटीभवन्ति।",
                ],
            },
            "MULTIDOMAIN_EDUTAINMENT": {
                "en": [
                    f"Surface explanations around {topic[:60]} focus on dramatic headlines while overlooking the quiet mechanism shaping every outcome.",
                    "Cross-checking independent evidence streams almost always reveals a sharp split between popular myth and measurable reality.",
                    "Once you map the hidden cause-and-effect loop cleanly, complex events become predictable rather than overwhelming.",
                ],
                "hi": [
                    f"{topic[:48]} पर सतही चर्चा सिर्फ सुर्खियों पर रुक जाती है, जबकि असली कारण पर्दे के पीछे की संरचना में छिपा होता है।",
                    "अलग-अलग स्वतंत्र प्रमाणों को मिलाते ही लोकप्रिय धारणा और जमीनी वास्तविकता के बीच का फर्क साफ दिखने लगता है।",
                    "जैसे ही आप असली कारण-परिणाम की कड़ी समझ लेते हैं, उलझी हुई घटना भी बिल्कुल साफ नजर आने लगती है।",
                ],
                "bn": [
                    f"{topic[:48]} নিয়ে সাধারণ আলোচনায় শুধু বাইরের চমক দেখা যায়, অথচ আসল চালিকাশক্তি লুকিয়ে থাকে ভেতরের কাঠামোয়।",
                    "স্বাধীন প্রমাণগুলো পাশাপাশি মিলিয়ে দেখলেই প্রচলিত ধারণা আর বাস্তব সত্যের মধ্যকার তফাত স্পষ্ট হয়ে ওঠে।",
                    "একবার মূল কারণ আর ফলাফলের এই গোপন সূত্র ধরতে পারলে জটিল ঘটনাও একদম পরিষ্কার হয়ে যায়।",
                ],
                "sa": [
                    f"{topic[:42]} विषये बाह्यचर्चा केवलं दृश्यफलं पश्यति, किन्तु वास्तविकं कारणं आन्तरिकतन्त्रे निहितं भवति।",
                    "स्वतन्त्रप्रमाणानां तुलनया लोकप्रवादस्य वास्तविकतथ्यस्य च भेदः स्पष्टो जायते।",
                    "यदा मूलकार्यकारणभावः ज्ञायते तदा जटिलोऽपि विषयः सुस्पष्टः प्रतीयते।",
                ],
            },
        }
        loc_facts = domain_facts_localized.get(domain_profile, domain_facts_localized["MULTIDOMAIN_EDUTAINMENT"]).get(
            language_code,
            domain_facts_localized.get(domain_profile, domain_facts_localized["MULTIDOMAIN_EDUTAINMENT"])["en"],
        )
        for df in loc_facts:
            if len(key_facts) < 4 and df not in key_facts:
                key_facts.append(df)

        localized_meta = {
            "hi": {
                "angles": [
                    "आधुनिक घटना को उसके वास्तविक वैज्ञानिक, आर्थिक या ऐतिहासिक मूल तंत्र से जोड़ता है।",
                    "अदृश्य कारण-परिणाम और मानव निर्णय के पीछे छिपे असली दबाव को उजागर करता है।",
                    "सीधी तारीखों के बजाय चौंकाने वाले विरोधाभास से कहानी शुरू कर अंत तक जिज्ञासा बनाए रखता है।",
                ],
                "gaps": [
                    f"{topic[:45]} में असली बदलाव ऊपर दिखने वाली सुर्खियों से पहले भीतर ही भीतर कैसे शुरू होता है?",
                    "कौन-सा मूलभूत सिद्धांत पूरे घटनाक्रम का नतीजा बहुत पहले ही तय कर देता है?",
                ],
                "promise": f"{topic} के पीछे काम कर रहे असली तंत्र और छिपे सच को साफ-साफ कैसे समझा जाए?",
                "angle": (
                    f"ज्यादातर वीडियो {topic} को सिर्फ ऊपरी सुर्खियों या रटे-रटाए तथ्यों तक सीमित रखते हैं। "
                    f"हमारा यह विश्लेषण एक चौंकाने वाले विरोधाभास से शुरू होकर सीधे जमीनी प्रमाण और मूल सिद्धांत से जुड़ता है, "
                    f"जहां हर दृश्य दिखाता है कि असली खेल सतह के नीचे के ठोस कारणों का होता है, ताकि दर्शक एक स्पष्ट समझ लेकर लौटें।"
                ),
            },
            "bn": {
                "angles": [
                    "উপরের শিরোনাম ছাড়িয়ে ঘটনার মূল বৈজ্ঞানিক, অর্থনৈতিক বা ঐতিহাসিক সূত্রকে সামনে আনে।",
                    "মানুষের সিদ্ধান্ত ও ব্যবস্থার ভেতরে লুকিয়ে থাকা অদৃশ্য চালিকাশক্তি পরিষ্কার করে দেখায়।",
                    "একঘেয়ে বিবরণের বদলে বিস্ময়কর বৈপরীত্য দিয়ে শুরু করে শেষ পর্যন্ত দর্শকের মনোযোগ ধরে রাখে।",
                ],
                "gaps": [
                    f"{topic[:45]} নিয়ে বাইরে যা দেখা যায় আর ভেতরে যা ঘটে, তার মধ্যে এত বড় ফারাক কেন?",
                    "কোন মৌলিক সূত্রটি আগে থেকেই পুরো ঘটনার পরিণতি নির্ধারণ করে দেয়?",
                ],
                "promise": f"{topic}-এর আড়ালে লুকিয়ে থাকা আসল কারণ ও কার্যকর বাস্তব সূত্র কী?",
                "angle": (
                    f"বেশিরভাগ ভিডিও {topic} নিয়ে শুধু ওপরের খবর বা পরিচিত তথ্য পুনরাবৃত্তি করে, কিন্তু মূল কারণ ব্যাখ্যা করে না। "
                    f"আমাদের এই প্রামাণ্য উপস্থাপনা শুরু হয় এক অবিশ্বাস্য বাস্তব বৈপরীত্য দিয়ে, যা ধীরে ধীরে প্রমাণনির্ভর বিশ্লেষণের মাধ্যমে "
                    f"ভেতরের আসল কাঠামো ও বৈজ্ঞানিক-ঐতিহাসিক সত্য উন্মোচন করে, যাতে দর্শক স্পষ্ট বাস্তব ধারণা নিয়ে ফিরতে পারেন।"
                ),
            },
            "sa": {
                "angles": [
                    "बाह्यवार्ताः अतिक्रम्य विषयस्य मूलभूतं वैज्ञानिकम् आर्थिकम् ऐतिहासिकं वा तत्त्वं प्रकाशयति।",
                    "निर्णयप्रक्रियायाः पृष्ठतः स्थितां अदृश्यां प्रेरणां प्रमाणसहितं विशदयति।",
                    "शुष्ककालक्रमं त्यक्त्वा जिज्ञासाजनकेन विरोधाभासेन आरभ्य अन्ते स्पष्टं निष्कर्षं ददाति।",
                ],
                "gaps": [
                    f"{topic[:40]} विषये दृश्यमानफलस्य वास्तविककारणस्य च मध्ये महान् भेदः कथं जायते?",
                    "कः मौलिकः सिद्धान्तः पूर्वमेव अन्तिमपरिणामं सूचयति?",
                ],
                "promise": f"{topic} इत्यस्य पृष्ठतः विद्यमानं वास्तविकं कारणं तत्त्वज्ञानं च किम्?",
                "angle": (
                    f"सामान्यानि विवरणानि {topic} विषये केवलं बाह्यतथ्यानि वदन्ति, किन्तु मूलतत्त्वं न स्पृशन्ति। "
                    f"अयं प्रस्तुतिः एकस्मात् विस्मयकर-विरोधाभासात् आरभ्य क्रमेण प्रमाणैः सह आन्तरिकसंरचनां "
                    f"मौलिकसिद्धान्तांश्च प्रकाशयति, येन प्रेक्षकाः विषयस्य गम्भीरं यथार्थं च अवबोधं प्राप्नुवन्ति।"
                ),
            },
            "en": {
                "angles": [
                    "Connects modern outcomes back to their unexpected structural, biological, or historical origin mechanism.",
                    "Separates visible headlines from the silent balance-sheet, physical, or behavioral constraint underneath.",
                    "Reverses textbook sequence by opening inside the sharpest paradox before unpacking the mechanism.",
                ],
                "gaps": [
                    f"Why does the real mechanism behind '{topic[:45]}' work so differently from surface commentary?",
                    "What foundational first-principles pattern silently predicts the outcome long before headlines catch up?",
                ],
                "promise": f"What hidden mechanism truly drives {topic}, and how does seeing it change the whole picture?",
                "angle": (
                    f"While typical explainers on {topic} recite familiar points in predictable order, this story flips the lens: "
                    f"it opens cold inside a sharp real-world paradox, traces the hidden causal engine backward to verifiable primary evidence, "
                    f"escalates across contrasting perspectives without losing momentum, and delivers a crystal-clear framework viewers can immediately verify."
                ),
            },
        }
        l_meta = localized_meta.get(language_code, localized_meta["en"])

        return Stage1ResearchOutput(
            topic=topic,
            domain_profile=domain_profile,
            language_code=language_code,
            key_facts=key_facts,
            lesser_known_angles=l_meta["angles"],
            existing_popular_videos=popular_videos,
            curiosity_gaps=l_meta["gaps"],
            creative_angle=l_meta["angle"],
            core_question_or_promise=l_meta["promise"],
            kb_discourse_ids=[],
            kb_discourse_sections=[int(k["section_number"]) for k in kb_hits if k.get("section_number") is not None],
        )

    # ------------------------------------------------------------------
    # STAGE 2: EMOTION-ALTERNATING SCRIPTWRITER (10-15s Hook, No 10m Clamp)
    # ------------------------------------------------------------------
    @classmethod
    def _try_gemini_stage2_script(
        cls,
        research: Stage1ResearchOutput,
        *,
        target_sec: float,
        n_scenes: int,
    ) -> Optional[DraftScriptOutput]:
        """Optional Gemini 4 Interactions scriptwriter enrichment when GEMINI_API_KEY + live research active."""
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            return None
        try:
            from google import genai
            client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
            interactions_api = getattr(client, "interactions", None)
            if interactions_api is None or not callable(getattr(interactions_api, "create", None)):
                return None
            prompt = (
                f"Write a {n_scenes}-scene YouTube narration script totaling ~{int(target_sec)}s in language "
                f"'{research.language_code}' on topic '{research.topic}' (domain={research.domain_profile}). "
                f"Creative angle: {research.creative_angle}. Key facts: {'; '.join(research.key_facts[:3])}. "
                f"Return strict JSON with key 'scenes' where each element has exact fields: "
                f"scene_number (1..{n_scenes}), narration_text (conversational human cadence with rhetorical pauses '—' and '?'), "
                f"emotion_tag (strictly non-consecutive choices from {list(EMOTION_VOCABULARY)}), "
                f"estimated_duration_sec (hook scene 1 must be 8..13s), beat_role (HOOK, SETUP, RISING_BEAT, CLIMAX_PAYOFF, CTA_OUTRO), "
                f"visual_brief, camera_motion."
            )
            resp = interactions_api.create(
                model="gemini-4-hydrogen",
                input=prompt,
                response_format={"type": "json_object"},
            )
            raw_text = ""
            if getattr(resp, "outputs", None):
                for out_item in resp.outputs:
                    txt = getattr(out_item, "text", None)
                    if txt:
                        raw_text += txt
            raw_text = (raw_text or getattr(resp, "text", "") or "").strip()
            if not raw_text:
                return None
            m = re.search(r"\{.*\}", raw_text, flags=re.DOTALL)
            if not m:
                return None
            payload = json.loads(m.group(0))
            scenes = [ScriptScene(**sc) for sc in (payload.get("scenes") or [])]
            draft = DraftScriptOutput(target_length_sec=target_sec, scenes=scenes)
            ok, _errs = draft.validate_gate()
            return draft if ok else None
        except Exception:
            return None

    @classmethod
    def run_stage2_scriptwriter(
        cls,
        research: Stage1ResearchOutput,
        *,
        target_length_min: float = 3.0,
        attempt: int = 1,
        allow_online_llm: bool = False,
    ) -> DraftScriptOutput:
        """
        Synthesize numbered scenes grounded in Stage 1 angle & facts across 1m..45m targets.
        Supports English, Hindi, Bengali (bn), and Sanskrit (sa) with domain-authentic hooks.
        """
        target_sec = max(30.0, float(target_length_min) * 60.0)
        lang = research.language_code if research.language_code in ("en", "hi", "bn", "sa") else "en"
        domain = research.domain_profile
        facts = research.key_facts
        raw_topic = research.topic.strip()
        clean_topic = re.sub(
            r"\b(in\s+)?(bengali|bangla|hindi|sanskrit|explanation|documentary)\b",
            "",
            raw_topic,
            flags=re.IGNORECASE,
        ).strip(" |:-") or raw_topic
        topic_short = clean_topic[:72]
        topic_clause = re.sub(r"^(how|why|what|when|can)\s+", "", topic_short, flags=re.IGNORECASE).strip() or topic_short
        promise = research.core_question_or_promise

        # Determine scene count cleanly across 0.5m..45m (Shorts <=65s use 4-5 tight beats)
        short_mode = target_sec <= 65.0
        min_scenes = 4 if short_mode else 6
        avg_beat = 8.5 if short_mode else (11.5 if target_sec <= 120 else (14.0 if target_sec <= 600 else 18.0))
        n_scenes = max(min_scenes, min(140, int(round((target_sec - 10.0) / avg_beat)) + 1))

        if allow_online_llm:
            gemini_draft = cls._try_gemini_stage2_script(research, target_sec=target_sec, n_scenes=n_scenes)
            if gemini_draft is not None:
                return gemini_draft

        def _clip_fact(txt: str, max_len: int = 125) -> str:
            t = re.sub(r"\s+", " ", (txt or "").strip())
            if not short_mode or len(t) <= max_len:
                return t
            # Split cleanly on real sentence boundaries (never break at Dr., Prof., e.g., i.e.)
            sents = re.split(r"(?<!\bDr)(?<!\bMr)(?<!\bMs)(?<!\bProf)(?<!e\.g)(?<!i\.e)\.\s+", t)
            first = (sents[0] or t).strip()
            if len(first) <= max_len:
                return first if first.endswith((".", "!", "?", "।")) else first + "."
            cut = first[:max_len].rsplit(" ", 1)[0].rstrip(",;:-")
            return cut + "."

        f0 = _clip_fact(facts[0])
        f1 = _clip_fact(facts[1] if len(facts) > 1 else research.lesser_known_angles[0])
        f2 = _clip_fact(facts[2] if len(facts) > 2 else research.lesser_known_angles[-1])

        topic_clause_bn = re.sub(r"\s*(কীভাবে|কিভাবে|কেন)\s*", " ", topic_short).strip() or topic_short
        topic_clause_hi = re.sub(r"\s*(कैसे|क्यों)\s*", " ", topic_short).strip() or topic_short
        topic_clause_sa = re.sub(r"\s*(कथम्|कथं|किमर्थम्)\s*", " ", topic_short).strip() or topic_short

        emotion_cycle_long = ["curiosity", "tension", "awe", "humor", "sadness", "relief", "triumph"]

        hook_by_domain_lang: Dict[str, Dict[str, str]] = {
            "ESPIONAGE_PSYCHOLOGY": {
                "en": f"Wait—why did top insiders who knew every security rule still surrender critical secrets inside {topic_clause}, without taking a single dollar?",
                "hi": f"जरा रुकिए—बिना एक पैसा लिए और बिना किसी बंदूक के, बड़े-बड़े विशेषज्ञ {topic_clause_hi} के जाल में आखिर कैसे फंस जाते हैं?",
                "bn": f"এক মুহূর্ত থামুন—কোনো অস্ত্র বা নগদ টাকা ছাড়াই, অভিজ্ঞ বিশেষজ্ঞরা কীভাবে {topic_clause_bn}-এর গোপন ফাঁদে পা দেন?",
                "sa": f"क्षणं तिष्ठतु—अस्त्रं धनं वा विना, निपुणाः अपि {topic_clause_sa} इत्यस्य गूढजाले कथं पतन्ति?",
            },
            "GEOECONOMIC_FORENSICS": {
                "en": f"Wait—{topic_clause}: why does the real treasury balance sheet move in the exact opposite direction of the public applause?",
                "hi": f"जरा सोचिए—{topic_clause_hi} को लेकर जब बड़े-बड़े समझौतों की सुर्खियां बनती हैं, तो असली बैलेंस शीट ठीक उल्टी कहानी क्यों दिखाती है?",
                "bn": f"একটু ভেবে দেখুন—{topic_clause_bn} নিয়ে যখন বড় শিরোনাম তৈরি হয়, তখন আসল অর্থনীতির খাতায় ঠিক উল্টো ছবি ফুটে ওঠে কেন?",
                "sa": f"विचारयतु तावत्—{topic_clause_sa} विषये यदा महाघोषणाः श्रूयन्ते, तदा वास्तविकः कोषलेखः विपरीतमेव सत्यं कथं कथयति?",
            },
            "DEEP_TECH_SCIENCE": {
                "en": f"Wait—{topic_clause}: how does this natural phenomenon shatter the physical limits that destroy almost every ordinary system?",
                "hi": f"जरा ठहरिए—जहां सामान्य विज्ञान के सारे नियम हार मान लेते हैं, वहां {topic_clause_hi} का यह तंत्र आखिर काम कैसे करता है?",
                "bn": f"এক মুহূর্ত থামুন—সাধারণ প্রকৃতির সব সীমা যেখানে ভেঙে পড়ে, সেখানে {topic_clause_bn} কীভাবে অসম্ভবকে সম্ভব করে তোলে?",
                "sa": f"क्षणं पश्यतु—यत्र सामान्यनियमाः भज्यन्ते, तत्र {topic_clause_sa} इत्यस्य अद्भुता शक्तिः कथं कार्यं करोति?",
            },
            "CIVILIZATIONAL_ITIHASA": {
                "en": f"Wait—{topic_clause}: how did physical ground evidence overturn what standard textbooks repeated for decades?",
                "hi": f"जरा रुकिए—{topic_clause_hi} से जुड़ा जमीनी प्रमाण वह सच कैसे सामने लाया, जिसे दशकों तक किताबों से बाहर रखा गया था?",
                "bn": f"একবার ভাবুন তো—{topic_clause_bn} ঘিরে মাটির নিচে পাওয়া বাস্তব প্রমাণ দশকের পর দশক ধরে চলা পাঠ্যবইয়ের ধারণাকে বদলে দিল কীভাবে?",
                "sa": f"विचारयतु—{topic_clause_sa} विषये प्रत्यक्षभू-प्रमाणं बहुवर्षीयं प्रचलितं व्याख्यानं कथं परिवर्तयति?",
            },
            "MULTIDOMAIN_EDUTAINMENT": {
                "en": f"Wait—what if almost everything people repeat about {topic_clause} misses the one silent lever steering the whole story?",
                "hi": f"जरा रुकिए—{topic_clause_hi} के बारे में जो बात सबसे आम लगती है, असल में वही सबसे बड़े छिपे सच से ध्यान भटकाती है—कैसे?",
                "bn": f"এক মুহূর্ত থামুন—{topic_clause_bn} সম্পর্কে সবচেয়ে চেনা কথাটাই কীভাবে আসল গোপন কারণটাকে আড়াল করে রাখে?",
                "sa": f"क्षणं शृणुतु—{topic_clause_sa} विषये यत् सर्वपरिचितं भाति, तदेव कथं मुख्यं गूढतत्त्वं आच्छादयति?",
            },
        }
        humor_by_domain_lang: Dict[str, Dict[str, str]] = {
            "ESPIONAGE_PSYCHOLOGY": {
                "en": "Here is the ironic twist: billion-dollar firewalls get guarded around the clock, while the human vanity door stands wide open.",
                "hi": "कमाल की विडंबना देखिए—करोड़ों के डिजिटल ताले लगाकर लोग मीठी बातों और अहंकार का दरवाजा खुला छोड़ देते हैं।",
                "bn": "মজার বৈপরীত্য দেখুন—কোটি টাকার ডিজিটাল তালা লাগিয়েও মানুষ প্রশংসার সামান্য ফাঁকটুকু খোলা রেখে দেয়।",
                "sa": "अद्भुतो विरोधाभासः—कोटि-सुरक्षाकवचैः रक्षितेऽपि द्वारे, अहंकारस्य लघुद्वारं सदैव उद्घाटितं तिष्ठति।",
            },
            "DEEP_TECH_SCIENCE": {
                "en": "The wild irony? Nature cracked this engineering bottleneck millions of years ago using microscopic molecular scaffolding we are still trying to copy.",
                "hi": "रोचक बात यह है कि जिस समस्या से आधुनिक प्रयोगशालाएं जूझ रही हैं, प्रकृति ने करोड़ों साल पहले उसका सूक्ष्म और सटीक हल निकाल लिया था।",
                "bn": "সবচেয়ে মজার ব্যাপার কী জানেন? আজকের গবেষণাগার যে সমস্যার সমাধান খুঁজছে, প্রকৃতি লক্ষ লক্ষ বছর আগেই তার নিখুঁত নকশা বানিয়ে ফেলেছে।",
                "sa": "विचित्रं तथ्यम् एतत्—यां समस्यां आधुनिक-प्रयोगशालाः अन्विषन्ति, तस्याः समाधानं प्रकृतिः पुरा एव अकरोत्।",
            },
            "GEOECONOMIC_FORENSICS": {
                "en": "Notice the comedic math on stage: grand press releases pledge billions in ink, while audited treasury ledgers move real capital in quiet vaults.",
                "hi": "मंच का विरोधाभास देखिए—बयान अरबों के छपते हैं, जबकि असली तिजोरियां चुपचाप दूसरे रास्ते से संतुलन बनाती हैं।",
                "bn": "মজার হিসাব দেখুন—মঞ্চে হাজার কোটির প্রতিশ্রুতি লেখা হয়, অথচ আসল ভল্টের চাকা ঘোরে একদম নীরবে, অন্য খাতে।",
                "sa": "कौतुकम् इदम्—मञ्चे विशालघोषणाः क्रियन्ते, किन्तु वास्तविककोषः निभृतम् अन्येन मार्गेण चलति।",
            },
        }

        visual_motion_by_domain = {
            "DEEP_TECH_SCIENCE": [
                ("Extreme macro dark-field microscope scan with bioluminescent cellular structure", "slow_push_in"),
                ("Clean high-contrast laboratory telemetry display pulsing under blue rim lighting", "pan_right"),
                ("Cosmic nebula transitioning smoothly into crystalline molecular lattice visualization", "tilt_up"),
                ("Comparison infographic of fragile glass shell beside resilient microscopic bio-armor", "slow_push_in"),
                ("Solitary dark ocean trench lit faintly by scientific probe beam", "pan_right"),
                ("Crisp structural diagram illuminating resilient molecular shield activation", "tilt_up"),
                ("Dawn light breaking over Earth curvature seen cleanly from orbital view", "slow_push_in"),
            ],
            "GEOECONOMIC_FORENSICS": [
                ("High-contrast sovereign treasury ledger desk beside physical gold ingot under tungsten beam", "slow_push_in"),
                ("Global maritime shipping chokepoint monitor pulsing with freight corridor indicators", "pan_right"),
                ("Cross-border trade corridor map merging historical coin weights with real-time settlement arcs", "tilt_up"),
                ("Oversized ceremonial press podium contrasted against tiny physical vault meter", "slow_push_in"),
                ("Dim factory floor silhouette beside empty container cranes in evening mist", "pan_right"),
                ("Illuminated balance-sheet matrix separating nominal pledges from settled capital lines", "tilt_up"),
                ("Golden sunrise over busy domestic manufacturing plant and fortified seaport", "slow_push_in"),
            ],
        }
        default_visuals = [
            ("Close-up moody investigation board with high-contrast focal markers under sharp tungsten light", "slow_push_in"),
            ("Dark strategic command monitor displaying crisp causal warning traces", "pan_right"),
            ("Grand historical architecture merging cleanly into modern precision telemetry map", "tilt_up"),
            ("Dramatic juxtaposition between towering security gate and subtle overlooked lever", "slow_push_in"),
            ("Somber twilight horizon framing solitary observant thinker walking forward", "pan_right"),
            ("Fog parting across clean illuminated blueprint highlighting exact breakthrough node", "tilt_up"),
            ("Golden dawn rising over confident strategic citadel horizon", "slow_push_in"),
        ]
        vis_list = visual_motion_by_domain.get(domain, default_visuals)
        humor_line = (
            humor_by_domain_lang.get(domain, {}).get(lang)
            or {
                "en": "Here is the twist nobody expects: the loudest headline distraction usually hides the simplest structural lever.",
                "hi": "दिलचस्प मोड़ यह है कि जो शोर सबसे ज्यादा सुनाई देता है, वही अक्सर सबसे सीधे और बड़े कारण को ढक लेता है।",
                "bn": "সবচেয়ে অবাক করা মোড় এটাই—যে শব্দটা সবচেয়ে জোরে শোনা যায়, সেটাই প্রায়ই আসল সহজ সূত্রটাকে আড়াল করে রাখে।",
                "sa": "आश्चर्यकरः मोड़ः अयम्—यः कोलाहलः उच्चैः श्रूयते, स एव प्रायः सरलतत्त्वं गोपयति।",
            }[lang]
        )

        body_copy_by_lang = {
            "en": {
                "hook": hook_by_domain_lang.get(domain, hook_by_domain_lang["MULTIDOMAIN_EDUTAINMENT"])["en"],
                "setup": f0 if short_mode else f"{f0} Now look closer—the real chain reaction points straight toward {promise}",
                "awe": f"Trace the deeper layer carefully: {f1}",
                "humor": humor_line,
                "sadness": f"Yet real systems pay the hidden price when blind spots stay ignored—{f2}",
                "relief": f"Once that hidden rule snaps into focus, uncertainty drops away: {research.lesser_known_angles[1] if len(research.lesser_known_angles) > 1 else 'clear structure replaces guesswork.'}",
                "outro": f"Understanding {topic_short} starts with reading beneath the surface story. Look at the evidence twice—and share what signal stood out to you.",
                "fact_prefix": "Look deeper at layer",
            },
            "hi": {
                "hook": hook_by_domain_lang.get(domain, hook_by_domain_lang["MULTIDOMAIN_EDUTAINMENT"])["hi"],
                "setup": f"जमीन पर असल तस्वीर बिल्कुल अलग है: {f0}" if short_mode else f"जमीन पर असल तस्वीर सुर्खियों से बिल्कुल अलग है। {f0} यहीं से मुख्य गुत्थी खुलती है।",
                "awe": f"अब इसका गहरा वैज्ञानिक और ऐतिहासिक आधार देखिए: {f1}",
                "humor": humor_line,
                "sadness": f"जब इस बुनियादी सच को अनदेखा किया जाता है, तो असली कीमत चुकानी पड़ती है—{f2}",
                "relief": "जैसे ही आप इस पूरे पैटर्न को जोड़कर देखते हैं, धुंध छंट जाती है और ठोस समाधान सामने दिखने लगता है।",
                "outro": f"{topic_short} की असली समझ तभी बनती है जब आप शोर के पीछे के प्रमाण देखते हैं। ध्यान से सोचिए—आपको सबसे मजबूत संकेत कौन-सा लगा?",
                "fact_prefix": "अगली परत देखिए",
            },
            "bn": {
                "hook": hook_by_domain_lang.get(domain, hook_by_domain_lang["MULTIDOMAIN_EDUTAINMENT"])["bn"],
                "setup": f"বাস্তব ছবিটা বাইরের শিরোনামের চেয়ে অনেক গভীর: {f0}" if short_mode else f"বাস্তব ছবিটা ওপরের কথার চেয়ে অনেক গভীর। {f0} এখান থেকেই শুরু হয় আসল অনুসন্ধান।",
                "awe": f"এবার এর পেছনের মূল ভিত্তিটা দেখুন—{f1}",
                "humor": humor_line,
                "sadness": f"এই নীরব সূত্রটা উপেক্ষা করলে তার দাম মেটাতে হয় চড়াভাবে—{f2}",
                "relief": "একবার পুরো নকশাটা পরিষ্কার চোখে ধরতে পারলে, সমস্ত ধোঁয়াশা কেটে গিয়ে স্পষ্ট সমাধান সামনে চলে আসে।",
                "outro": f"{topic_short}-কে সত্যিই বুঝতে হলে বাইরের চমকের নিচে লুকানো প্রমাণ পড়তে শিখতে হবে। আপনার চোখে সবচেয়ে জরুরি সূত্র কোনটি?",
                "fact_prefix": "পরের স্তরটি দেখুন",
            },
            "sa": {
                "hook": hook_by_domain_lang.get(domain, hook_by_domain_lang["MULTIDOMAIN_EDUTAINMENT"])["sa"],
                "setup": f"यथार्थचित्रं बाह्यवार्तायाः गभीरतरं वर्तते: {f0}" if short_mode else f"यथार्थचित्रं बाह्यघोषणायाः गभीरतरं वर्तते। {f0} इतः एव मूलानुसन्धानं प्रवर्तते।",
                "awe": f"अधुना अस्य गूढं मूलतत्त्वं अवलोकयतु—{f1}",
                "humor": humor_line,
                "sadness": f"यदा एतत् सूक्ष्मसत्यं उपेक्ष्यते, तदा गम्भीरं फलं दृश्यते—{f2}",
                "relief": "यदा सम्पूर्णं सूत्रं स्पष्टं भवति, तदा संशयः नश्यति स्पष्टः उपायश्च प्रकाशते।",
                "outro": f"{topic_short} सम्यक् अवगन्तुं बाह्यावरणस्य अधः स्थितानि प्रमाणानि द्रष्टव्यानि। सत्येन सह चिन्तयतु।",
                "fact_prefix": "अग्रिमं स्तरं पश्यतु",
            },
        }
        copy_map = body_copy_by_lang[lang]
        base = [
            {"role": "HOOK", "emotion": "curiosity", "text": copy_map["hook"], "visual": vis_list[0][0], "motion": vis_list[0][1]},
            {"role": "SETUP", "emotion": "tension", "text": copy_map["setup"], "visual": vis_list[1][0], "motion": vis_list[1][1]},
            {"role": "RISING_BEAT", "emotion": "awe", "text": copy_map["awe"], "visual": vis_list[2][0], "motion": vis_list[2][1]},
            {"role": "RISING_BEAT", "emotion": "humor", "text": copy_map["humor"], "visual": vis_list[3][0], "motion": vis_list[3][1]},
            {"role": "RISING_BEAT", "emotion": "sadness", "text": copy_map["sadness"], "visual": vis_list[4][0], "motion": vis_list[4][1]},
            {"role": "CLIMAX_PAYOFF", "emotion": "relief", "text": copy_map["relief"], "visual": vis_list[5][0], "motion": vis_list[5][1]},
            {"role": "CTA_OUTRO", "emotion": "triumph", "text": copy_map["outro"], "visual": vis_list[6][0], "motion": vis_list[6][1]},
        ]

        scenes: List[ScriptScene] = []
        hook_dur = min(13.5, max(8.5, round(len(base[0]["text"].split()) / 2.2, 2)))
        scenes.append(ScriptScene(
            scene_number=1,
            narration_text=base[0]["text"],
            emotion_tag=base[0]["emotion"],
            estimated_duration_sec=hook_dur,
            beat_role="HOOK",
            visual_brief=base[0]["visual"],
            camera_motion=base[0]["motion"],
        ))

        remaining_sec = max(20.0, target_sec - hook_dur)
        middle_count = n_scenes - 2
        body_templates = base[1:-1]

        angle_pool = {
            "en": [
                "First, examine the silent structural trigger:",
                "Now trace the hidden incentive chain:",
                "Compare the public headline against hard numbers:",
                "Look one layer deeper at the behavioral blind spot:",
                "Notice how historical precedent predicted this twist:",
                "Measure the delayed cost paid behind closed doors:",
                "Audit the asymmetry between rhetoric and execution:",
                "Strip away noise to isolate the primary lever:",
                "Follow the real resource flow underneath:",
                "See why conventional wisdom misread the timing:",
                "Verify the structural breaking point firsthand:",
                "Connect this overlooked clue back to the core pattern:",
            ],
            "hi": [
                "सबसे पहले छिपे हुए बुनियादी कारण को समझिए—",
                "अब पर्दे के पीछे की प्रोत्साहन श्रृंखला देखिए—",
                "बाहरी दावों की तुलना जमीनी आंकड़ों से कीजिए—",
                "यहीं पर मानवीय मनोविज्ञान की असली चूक पकड़ में आती है—",
                "इतिहास का पुराना पैटर्न ठीक यही संकेत पहले दे चुका था—",
                "इस अनदेखी की असली कीमत जमीन पर चुकानी पड़ती है—",
                "अब कथनी और ठोस कार्रवाई के अंतर को तौलिए—",
                "शोर हटाकर केवल निर्णायक तथ्य पर नजर टिकाइए—",
                "संसाधनों और पूंजी के असली प्रवाह का पीछा कीजिए—",
                "देखिए विशेषज्ञ समय का यह मोड़ क्यों चूक गए—",
                "संकट का असली कमजोर बिंदु यहीं उजागर होता है—",
                "इस बिखरे हुए संकेत को मुख्य सूत्र से जोड़िए—",
            ],
            "bn": [
                "প্রথমে ঘটনার পেছনের নীরব কাঠামোটা দেখুন—",
                "এবার পর্দার আড়ালের আসল স্বার্থের সমীকরণ মিলিয়ে নিন—",
                "বাইরের শিরোনামের সাথে বাস্তব তথ্যের ফারাকটা মাপুন—",
                "ঠিক এই জায়গাতেই মানুষের চেনা ভুলটা ধরা পড়ে—",
                "ইতিহাসের পুরোনো নজির কিন্তু আগেই এই ইঙ্গিত দিয়েছিল—",
                "এই অসতর্কতার চড়া দাম কীভাবে দিতে হয় দেখুন—",
                "মুখের কথা আর বাস্তব প্রমাণের তফাতটা স্পষ্ট—",
                "সব কোলাহল সরিয়ে মূল চালিকাশক্তিটি চিহ্নিত করুন—",
                "সম্পদ ও তথ্যের প্রকৃত প্রবাহ কোন দিকে বইছে দেখুন—",
                "কেন প্রচলিত বিশ্লেষণ আসল মুহূর্তটা ধরতে ব্যর্থ হলো—",
                "পুরো ব্যবস্থার দুর্বলতম বিন্দুটা এখানেই উন্মোচিত হয়—",
                "এই সূত্রটিকে আবার মূল প্রশ্নের সাথে মিলিয়ে দেখুন—",
            ],
            "sa": [
                "प्रथमं गूढं मूलसंरचनां पश्यतु—",
                "अधुना आन्तरिकं प्रेरणासूत्रं विचिन्तयतु—",
                "बाह्यघोषणानां वास्तविकप्रमाणैः सह तुलनां करोतु—",
                "अत्रैव मानवीयविचारस्य सूक्ष्मा त्रुटिः दृश्यते—",
                "ऐतिहासिकं प्रमाणम् अपि पूर्वमेव एतत् सूचितवत्—",
                "अस्य उपेक्षायाः गम्भीरं परिणामं लक्ष्यतु—",
                "वचनस्य यथार्थकर्मणश्च भेदं परीक्षताम्—",
                "बाह्यकोलाहलं त्यक्त्वा मुख्यं कारणं पश्यतु—",
                "साधनप्रवाहस्य वास्तविकं दिशां अन्विषतु—",
                "कथं सामान्या दृष्टिः अत्र भ्रान्ता जाता—",
                "सम्पूर्णतन्त्रस्य दुर्बलबिन्दुः अत्र प्रकाशते—",
                "एतत् लक्षणं मूलप्रश्नेन सह संयोजयतु—",
            ],
        }
        evidence_pool = list(dict.fromkeys(list(facts) + list(research.lesser_known_angles) + list(research.curiosity_gaps)))

        for idx in range(middle_count):
            sc_num = idx + 2
            if idx == middle_count - 1:
                tmpl = body_templates[-1]
                role = "CLIMAX_PAYOFF"
            else:
                tmpl = body_templates[idx % (len(body_templates) - 1)]
                role = "SETUP" if idx == 0 else "RISING_BEAT"

            emo = tmpl["emotion"]
            if scenes and emo == scenes[-1].emotion_tag:
                cand = [e for e in emotion_cycle_long if e != scenes[-1].emotion_tag]
                emo = cand[idx % len(cand)]

            # Rotate varied narrative openers beyond cycle 1 so long-form videos never repeat verbatim beats
            if idx < len(body_templates) - 1 or idx == middle_count - 1:
                narration_body = tmpl["text"]
                if idx >= len(body_templates) - 1:
                    fact_item = evidence_pool[idx % max(1, len(evidence_pool))]
                    narration_body = f"{narration_body} {copy_map['fact_prefix']}: {fact_item}"
            else:
                lead = angle_pool.get(lang, angle_pool["en"])[idx % len(angle_pool["en"])]
                fact_item = evidence_pool[idx % max(1, len(evidence_pool))]
                narration_body = f"{lead} {fact_item}"

            est_dur = round(max(6.0, remaining_sec / max(1, middle_count + 1)), 2)
            scenes.append(ScriptScene(
                scene_number=sc_num,
                narration_text=narration_body.strip(),
                emotion_tag=emo,
                estimated_duration_sec=est_dur,
                beat_role=role,
                visual_brief=tmpl["visual"],
                camera_motion=tmpl["motion"],
            ))

        outro_tmpl = base[-1]
        outro_emo = outro_tmpl["emotion"]
        if scenes and outro_emo == scenes[-1].emotion_tag:
            outro_emo = "awe" if scenes[-1].emotion_tag != "awe" else "relief"
        outro_dur = min(15.0, max(6.0, round(remaining_sec / max(1, middle_count + 1), 2)))
        scenes.append(ScriptScene(
            scene_number=len(scenes) + 1,
            narration_text=outro_tmpl["text"],
            emotion_tag=outro_emo,
            estimated_duration_sec=outro_dur,
            beat_role="CTA_OUTRO",
            visual_brief=outro_tmpl["visual"],
            camera_motion=outro_tmpl["motion"],
        ))

        return DraftScriptOutput(target_length_sec=target_sec, scenes=scenes)

    # ------------------------------------------------------------------
    # STAGE 3: STORY REORGANIZER (QDT Hook Ranker, n-sec Exposition Cap,
    #          Callbacks, Shannon Entropy, 4-Field Persistent Character Bible)
    # ------------------------------------------------------------------
    @classmethod
    def _score_hook_with_qdt(cls, scene: ScriptScene) -> float:
        """
        Score a scene's opening hook strength via Born-Luders QDT non-commutative projection order.
        Measures how strongly Curiosity/Paradox collapses listener attention before dry setup.
        """
        txt = scene.narration_text
        low = txt.lower()
        q_cues = 1 if (
            "?" in txt or "क्यों" in txt or "कैसे" in txt or "रुकि" in txt
            or "কীভাবে" in txt or "কেন" in txt or "থামুন" in txt
            or "कथम्" in txt or "तिष्ठतु" in txt or "पश्यतु" in txt
            or "why" in low or "wait" in low
        ) else 0
        concrete_cues = sum(1 for k in ("without", "बिना", "never", "dollar", "पैसा", "secret", "nuclear", "trillion", "2300", "ছাড়াই", "গোপন", "विना") if k in low)
        amp_hook = min(0.95, 0.40 + 0.28 * q_cues + 0.14 * concrete_cues + (0.15 if scene.emotion_tag in ("curiosity", "tension") else 0.0))
        amp_setup = 0.72 if q_cues == 0 else 0.45
        theta = 1.25 if (q_cues > 0 or concrete_cues > 0) else 0.35
        qdt = QuantumInformationSieve.calculate_non_commutative_projection_order(
            amp_primary=amp_hook,
            amp_secondary=amp_setup,
            phase_shift_rad=theta,
            order="FIRST_THEN_SECOND",
        )
        # Penalize slow opening greetings heavily
        if any(low.strip().startswith(p) for p in ("welcome everyone", "hello everyone", "today we will", "let us examine")):
            return 0.05
        return min(1.0, round(float(qdt["selected_probability"]) + float(qdt["non_commutative_order_delta"]), 4))

    @classmethod
    def _extract_characters(
        cls,
        *,
        topic: str,
        research: Stage1ResearchOutput,
        scenes: List[ScriptScene],
        series_id: str,
        bible_store: CharacterBibleStore,
    ) -> List[CharacterSpec]:
        """Extract dynamic real/persona/narrator characters with 4 fields and persist to Character Bible."""
        combined = f"{topic} | {' | '.join(research.key_facts)} | {' | '.join(s.narration_text for s in scenes)}"
        low = combined.lower()

        known_cast: List[Tuple[str, str, str, str, Tuple[str, ...]]] = [
            (
                "Acharya Chanakya",
                "Ancient Master Strategist",
                "sharp-eyed bearded ancient scholar in draped ochre shawl inside sandstone Patliputra chamber",
                "calm razor-sharp aphoristic tone",
                ("chanakya", "चाणक्य", "patliputra", "पाटलिपुत्र", "arthashastra", "kaamopadha", "kautilya"),
            ),
            (
                "Benjamin Bishop",
                "Compromised Defense Insider",
                "silver-haired senior contractor in dark polo beside classified naval blueprint",
                "guarded stressed whisper",
                ("bishop", "बिशप", "pacific command"),
            ),
            (
                "Mordechai Vanunu",
                "Nuclear Whistleblower",
                "tense technician in dark canvas jacket clutching vintage 35mm camera on London street",
                "nervous earnest conviction",
                ("vanunu", "वानुनू", "dimona", "दिमोना"),
            ),
            (
                "Dr. Pradeep Kurulkar",
                "Senior Missile Scientist",
                "senior bespectacled aerospace research director in formal blazer inside defense lab corridor",
                "authoritative senior scientist tone",
                ("kurulkar", "कुरूलकर", "drdo"),
            ),
            (
                "Dr. S. Jaishankar",
                "Foreign Policy Strategist",
                "composed diplomatic statesman in dark tailored suit and spectacles at multilateral summit lectern",
                "calm crisp analytical authority",
                ("jaishankar", "जयशंकर"),
            ),
            (
                "Ajit Doval",
                "National Security Strategist",
                "sharp veteran intelligence chief in dark formal bandhgala inside strategic situation room",
                "measured unyielding calm",
                ("doval", "डोभाल"),
            ),
            (
                "Dr. Vikram Sarabhai",
                "Space Science Pioneer",
                "visionary physicist in classic crisp formal wear beside sleek rocket assembly blueprint",
                "warm inspiring clarity",
                ("sarabhai", "साराभाई", "isro"),
            ),
        ]

        specs: List[CharacterSpec] = []
        for name, role, phys, voice_trait, cues in known_cast:
            if cues and not any(c in low for c in cues):
                continue
            anchor = bible_store.upsert_character(
                name=name,
                role=role,
                physical_description=phys,
                personality_voice_trait=voice_trait,
                series_id=series_id,
                allow_facial_features=True,
            )
            specs.append(CharacterSpec(
                character_id=anchor.character_id,
                name=anchor.name,
                role=anchor.role,
                physical_description=anchor.visual_descriptor,
                personality_voice_trait=anchor.personality_voice_trait,
            ))

        # Strict honorific/person extraction only (prevents topic nouns like 'How Tardigrades' or 'India Export')
        non_person_nouns = {
            "Section", "Tariffs", "Tardigrades", "Space", "Vacuum", "Radiation", "Export",
            "Resilience", "Headline", "Quantum", "Defense", "Strategic", "Economy", "Solar",
            "Chokepoint", "Protocol", "Matrix", "India", "China", "Russia", "America",
            "Once", "Core", "Look", "Here", "This", "That", "There", "These", "When", "Why", "Wait", "What", "How",
        }
        honorific_pat = (
            r"\b(?:Dr\.|Prof\.|Professor|Captain|Capt\.|Gen\.|Col\.|President|Director|Scientist|Researcher|Minister)\s+"
            r"([A-Z][a-z]{2,}(?:\s+[A-Z][a-z]{2,})?)"
        )
        for person_name in re.findall(honorific_pat, combined):
            parts_p = person_name.split()
            if any(p in non_person_nouns for p in parts_p) or len(specs) >= 4:
                continue
            if any(person_name.lower() in s.name.lower() or s.name.lower() in person_name.lower() for s in specs):
                continue
            anchor = bible_store.upsert_character(
                name=person_name,
                role="Subject Expert",
                physical_description=f"{person_name}, sharply attired domain specialist in moody studio portrait lighting",
                personality_voice_trait="measured authoritative focus",
                series_id=series_id,
                allow_facial_features=True,
            )
            specs.append(CharacterSpec(
                character_id=anchor.character_id,
                name=anchor.name,
                role=anchor.role,
                physical_description=anchor.visual_descriptor,
                personality_voice_trait=anchor.personality_voice_trait,
            ))

        # Domain-calibrated recurring Storyteller Anchor if no specific actors appeared
        if not specs:
            if research.domain_profile == "DEEP_TECH_SCIENCE":
                host = ("Dr. Kavya Rao", "Science Storyteller", "sharp research host in slate jacket beside holographic telemetry projection", "curious warm engaging cadence")
            else:
                host = ("Vikram Analyst", "Investigative Host", "sharp documentary host in matte slate jacket under warm rim light holding evidence dossier", "articulate conversational storyteller")
            anchor = bible_store.upsert_character(
                name=host[0],
                role=host[1],
                physical_description=host[2],
                personality_voice_trait=host[3],
                series_id=series_id,
                allow_facial_features=True,
            )
            specs.append(CharacterSpec(
                character_id=anchor.character_id,
                name=anchor.name,
                role=anchor.role,
                physical_description=anchor.visual_descriptor,
                personality_voice_trait=anchor.personality_voice_trait,
            ))

        return specs

    @classmethod
    def run_stage3_reorganizer(
        cls,
        draft: DraftScriptOutput,
        *,
        topic: str,
        research: Stage1ResearchOutput,
        max_exposition_sec: float = 20.0,
        series_id: str = "default",
        db_path: Optional[str] = None,
        bible_dir: Optional[str] = None,
    ) -> ReorganizedStoryOutput:
        """
        Reorganize Stage 2 draft: rank/promote best hook (QDT), split exposition > {{n}}s,
        inject hook callbacks, enforce emotion entropy, extract 4-field Character Bible, and run creator safety audit.
        """
        scenes = [s.model_copy(deep=True) for s in draft.scenes]

        # 1. Hook Strength Ranking via QDT non-commutative projection score
        hook_scores = [(i, cls._score_hook_with_qdt(s)) for i, s in enumerate(scenes[:-1])]
        best_idx, best_score = max(hook_scores, key=lambda x: x[1])
        cur_score = hook_scores[0][1]
        promoted_from: Optional[int] = None
        if best_idx > 0 and best_score > cur_score + 0.08:
            promoted_scene = scenes.pop(best_idx)
            promoted_from = promoted_scene.scene_number
            promoted_scene.beat_role = "HOOK"
            promoted_scene.estimated_duration_sec = min(14.0, max(7.0, promoted_scene.estimated_duration_sec))
            if scenes and scenes[0].beat_role == "HOOK":
                scenes[0].beat_role = "SETUP"
            scenes.insert(0, promoted_scene)

        # Normalize QDT delta report for transparency
        qdt_info = QuantumInformationSieve.calculate_non_commutative_projection_order(
            amp_primary=max(0.1, best_score),
            amp_secondary=0.50,
            phase_shift_rad=1.25,
        )

        # 2. Enforce max_exposition_sec {{n}} cap by splitting long blocks
        expanded: List[ScriptScene] = []
        cap = max(8.0, float(max_exposition_sec))
        for sc in scenes:
            if sc.estimated_duration_sec <= cap:
                expanded.append(sc)
                continue
            parts_needed = max(2, int(math.ceil(sc.estimated_duration_sec / cap)))
            sentences = [p.strip() for p in re.split(r"(?<=[.!?।])\s+", sc.narration_text) if p.strip()]
            if len(sentences) < parts_needed:
                words = sc.narration_text.split()
                chunk_w = max(4, math.ceil(len(words) / parts_needed))
                chunks = [" ".join(words[k:k + chunk_w]) for k in range(0, len(words), chunk_w)]
            else:
                chunks = [
                    " ".join(sentences[i::parts_needed])
                    for i in range(parts_needed)
                    if sentences[i::parts_needed]
                ]
            dur_each = round(sc.estimated_duration_sec / max(1, len(chunks)), 2)
            for c_idx, ch_txt in enumerate(chunks):
                sub = sc.model_copy(deep=True)
                sub.narration_text = ch_txt
                sub.estimated_duration_sec = dur_each
                if c_idx > 0 and sub.beat_role == "HOOK":
                    sub.beat_role = "SETUP"
                expanded.append(sub)

        # 3. Guarantee non-consecutive identical emotions AND healthy Shannon Entropy R_H
        for i in range(1, len(expanded)):
            if expanded[i].emotion_tag == expanded[i - 1].emotion_tag:
                nxt_forbidden = expanded[i + 1].emotion_tag if i + 1 < len(expanded) else None
                cands = [e for e in EMOTION_VOCABULARY if e != expanded[i - 1].emotion_tag and e != nxt_forbidden]
                expanded[i].emotion_tag = cands[i % len(cands)] if cands else EMOTION_VOCABULARY[(i + 2) % len(EMOTION_VOCABULARY)]

        # 4. Inject micro callbacks (midpoint + climax) referencing original Hook/Promise across all 4 languages
        clean_anchor = re.sub(
            r"\b(in\s+)?(bengali|bangla|hindi|sanskrit|explanation|documentary)\b",
            "",
            research.topic.split("|")[0],
            flags=re.IGNORECASE,
        ).strip(" |:-") or research.topic.split("|")[0].strip()
        hook_anchor_phrase = clean_anchor[:42]
        mid_idx = max(1, len(expanded) // 2)
        if len(expanded) >= 4:
            cb_by_lang = {
                "hi": (
                    f" याद कीजिए शुरुआती सवाल—{hook_anchor_phrase} में यही छुपा सच आगे पूरी तस्वीर बदलता है।",
                    f" और इसी से हमारे शुरुआती सवाल का जवाब मिलता है कि {research.core_question_or_promise}",
                    ("शुरुआती सवाल",),
                ),
                "bn": (
                    f" মনে করে দেখুন শুরুর প্রশ্নটা—{hook_anchor_phrase}-এর এই গোপন সূত্রই পুরো ছবিটা বদলে দেয়।",
                    f" আর এখান থেকেই আমাদের শুরুর প্রশ্নের স্পষ্ট উত্তর মেলে: {research.core_question_or_promise}",
                    ("শুরুর প্রশ্নের", "শুরুর প্রশ্ন"),
                ),
                "sa": (
                    f" स्मरतु आरम्भिकं प्रश्नम्—{hook_anchor_phrase} विषये इदमेव गूढतत्त्वं सर्वं परिवर्तयति।",
                    f" एतेन च आरम्भिकस्य प्रश्नस्य समाधानं लभ्यते: {research.core_question_or_promise}",
                    ("आरम्भिकस्य", "आरम्भिकं"),
                ),
                "en": (
                    f" Notice how this ties directly back to our opening paradox around {hook_anchor_phrase}.",
                    f" And that answers our opening riddle cleanly: {research.core_question_or_promise}",
                    ("opening",),
                ),
            }
            mid_cb, end_cb, cb_markers = cb_by_lang.get(research.language_code, cb_by_lang["en"])

            if hook_anchor_phrase.lower() not in expanded[mid_idx].narration_text.lower():
                expanded[mid_idx].narration_text = expanded[mid_idx].narration_text.rstrip() + mid_cb
            expanded[mid_idx].is_callback = True

            climax_idxs = [idx for idx, s in enumerate(expanded) if s.beat_role == "CLIMAX_PAYOFF"]
            end_cb_idx = climax_idxs[0] if climax_idxs else max(1, len(expanded) - 2)
            cur_end_low = expanded[end_cb_idx].narration_text.lower()
            if not any(m in cur_end_low for m in cb_markers):
                expanded[end_cb_idx].narration_text = expanded[end_cb_idx].narration_text.rstrip() + end_cb
            expanded[end_cb_idx].is_callback = True

        # Re-number sequentially 1..K
        for idx, sc in enumerate(expanded, start=1):
            sc.scene_number = idx

        # 5. Extract Characters & persist into CharacterBibleStore (isolated from claims)
        effective_db = db_path or os.environ.get("GEO_ENGINE_DB_PATH")
        b_dir = bible_dir or (os.path.dirname(effective_db) if effective_db else None)
        bible = CharacterBibleStore(
            json_path=os.path.join(b_dir, "character_bible.json") if b_dir else None,
            markdown_path=os.path.join(b_dir, "CHARACTER_REFERENCE_BIBLE.md") if b_dir else None,
            db_path=db_path,
            sync_sqlite=True,
        )
        char_sheet = cls._extract_characters(
            topic=topic,
            research=research,
            scenes=expanded,
            series_id=series_id,
            bible_store=bible,
        )
        for idx, sc in enumerate(expanded):
            if char_sheet:
                matched = [c.character_id for c in char_sheet if c.name.lower() in sc.narration_text.lower()]
                sc.character_ids = matched if matched else [char_sheet[idx % len(char_sheet)].character_id]

        # 6. Creator Safety Check via EvidenceSanitizer (allow preventive helpline discussions!)
        full_script = " ".join(s.narration_text for s in expanded)
        safety_warnings: List[str] = []
        vitriol = [t for t in EvidenceSanitizer.ABUSIVE_VITRIOL_TERMS if EvidenceSanitizer.contains_boundary_term(full_script, t)]
        if vitriol:
            raise ValueError(f"Stage 3 blocked by EvidenceSanitizer vitriol safeguard: {vitriol}")
        bribe = EvidenceSanitizer.detect_bribery_normalization(full_script)
        if bribe.get("bribery_normalization_detected"):
            safety_warnings.append("BRIBERY_CONTEXT_REVIEW")
        harm = EvidenceSanitizer.detect_astro_fear_and_self_harm(full_script)
        if harm.get("physical_self_harm_detected") and not any(
            ok in full_script.lower() for ok in ("helpline", "14416", "हेल्पलाइन", "बचाव", "awareness", "prevent")
        ):
            raise ValueError("Stage 3 blocked by self-harm hazard check.")

        # 7. Shannon Emotion Entropy calculation & Pacing Map assembly
        total_d = sum(s.estimated_duration_sec for s in expanded) or 1.0
        emo_weights: Dict[str, float] = {e: 0.0 for e in EMOTION_VOCABULARY}
        pacing_map: List[PacingMapEntry] = []
        for s in expanded:
            emo_weights[s.emotion_tag] = emo_weights.get(s.emotion_tag, 0.0) + s.estimated_duration_sec
            tr_type = "fade" if s.emotion_tag in ("sadness", "relief", "awe") else "hard_cut"
            pacing_map.append(PacingMapEntry(
                scene_number=s.scene_number,
                emotion_tag=s.emotion_tag,
                duration_sec=s.estimated_duration_sec,
                beat_role=s.beat_role,
                transition_type=tr_type,
                is_callback=s.is_callback,
            ))

        entropy = 0.0
        for e, w_d in emo_weights.items():
            p_e = w_d / total_d
            if p_e > 1e-4:
                entropy -= p_e * math.log2(p_e)
        entropy_ratio = round(entropy / math.log2(len(EMOTION_VOCABULARY)), 4)

        return ReorganizedStoryOutput(
            revised_scenes=expanded,
            character_sheet=char_sheet,
            pacing_map=pacing_map,
            hook_promoted_from_scene=promoted_from,
            qdt_order_delta=float(qdt_info["non_commutative_order_delta"]),
            emotion_entropy_ratio=entropy_ratio,
            max_exposition_cap_sec=cap,
            callbacks_verified=any(s.is_callback for s in expanded),
            safety_warnings=safety_warnings,
        )

    # ------------------------------------------------------------------
    # STAGE 7: DETERMINISTIC QA PASS & SURGICAL SEGMENT REPAIR
    # ------------------------------------------------------------------
    @classmethod
    def run_stage7_qa_check(
        cls,
        *,
        final_video_path: str,
        raw_speech_video_path: Optional[str] = None,
        timing_map_path: str,
        ass_path: str,
        stage3: ReorganizedStoryOutput,
        stage4: Dict[str, Any],
        target_length_sec: float,
        target_width: int,
        target_height: int,
        target_fps: int,
        allow_long_runtime_variance: bool = True,
    ) -> Dict[str, Any]:
        """
        Verify rendered final_video.mp4 against all Stage 7 criteria:
        A/V sync, pre-BGM speech RMS & silence gaps, per-scene caption accuracy,
        strict character-image consistency, resolution/fps/runtime.
        """
        meta = VideoAssembler.probe_media_info(final_video_path)
        defects: List[Dict[str, Any]] = []

        if not meta["exists"] or not meta["has_video"] or not meta["has_audio"]:
            defects.append({"scene_number": 1, "fault_stage": "STAGE_6_CLIP", "reason": "Missing video or audio stream in final_video.mp4"})

        if meta["exists"]:
            if meta["width"] != target_width or meta["height"] != target_height:
                defects.append({
                    "scene_number": 1,
                    "fault_stage": "STAGE_6_CLIP",
                    "reason": f"Resolution mismatch: got {meta['width']}x{meta['height']}, expected {target_width}x{target_height}",
                })
            if abs(meta["fps"] - target_fps) > 0.6:
                defects.append({
                    "scene_number": 1,
                    "fault_stage": "STAGE_6_CLIP",
                    "reason": f"FPS mismatch: got {meta['fps']}, expected {target_fps}",
                })

        # Load Stage 5/6 timing map and verify clip sync, speech RMS energy, and character-image consistency
        timing_data = json.loads(open(timing_map_path, "r", encoding="utf-8").read()) if os.path.exists(timing_map_path) else {"scenes": []}
        scene_entries = timing_data.get("scenes", [])
        scene_visuals = {int(v["scene_number"]): v for v in stage4.get("scene_visuals", [])}
        char_sheets_by_id = {c["character_id"]: c for c in stage4.get("character_sheets", []) if c.get("character_id")}
        stage3_chars_by_scene = {s.scene_number: list(s.character_ids) for s in stage3.revised_scenes}
        flagged_voice_scenes = set()

        for entry in scene_entries:
            sc_num = int(entry["scene_number"])
            cp = entry.get("clip_path", "")
            c_meta = VideoAssembler.probe_media_info(cp) if cp else {"exists": False, "duration_sec": 0.0}
            wav_dur = float(entry.get("duration_sec", 0.0))
            if not c_meta["exists"] or abs(float(c_meta["duration_sec"]) - wav_dur) > 0.25:
                defects.append({
                    "scene_number": sc_num,
                    "fault_stage": "STAGE_6_CLIP",
                    "reason": f"Scene {sc_num} clip/audio sync drift ({c_meta.get('duration_sec')}s vs {wav_dur}s)",
                })

            # Per-scene normalized speech WAV RMS verification (music bed cannot mask silent voice!)
            wav_path = entry.get("normalized_wav_path", "")
            if not wav_path or not os.path.exists(wav_path):
                flagged_voice_scenes.add(sc_num)
                defects.append({"scene_number": sc_num, "fault_stage": "STAGE_5_VOICE", "reason": f"Scene {sc_num} normalized WAV missing"})
            else:
                try:
                    with wave.open(wav_path, "rb") as wf:
                        raw_pcm = wf.readframes(wf.getnframes())
                        arr = np.frombuffer(raw_pcm, dtype=np.int16).astype(np.float64) / 32768.0
                        rms = float(np.sqrt(np.mean(arr ** 2))) if arr.size > 0 else 0.0
                        rms_db = 20.0 * math.log10(max(1e-9, rms))
                        if rms_db < -42.0:
                            flagged_voice_scenes.add(sc_num)
                            defects.append({
                                "scene_number": sc_num,
                                "fault_stage": "STAGE_5_VOICE",
                                "reason": f"Scene {sc_num} silent/under-level speech WAV (RMS={rms_db:.1f}dB < -42dB)",
                            })
                except Exception as exc:
                    flagged_voice_scenes.add(sc_num)
                    defects.append({"scene_number": sc_num, "fault_stage": "STAGE_5_VOICE", "reason": f"Scene {sc_num} unreadable WAV: {exc}"})

            # Strict Character-to-Image Consistency & Visual Health Check
            vis = scene_visuals.get(sc_num)
            if not vis or not os.path.exists(vis.get("image_path", "")):
                defects.append({"scene_number": sc_num, "fault_stage": "STAGE_4_IMAGE", "reason": f"Scene {sc_num} image missing"})
            else:
                try:
                    with Image.open(vis["image_path"]) as im:
                        stat = ImageStat.Stat(im.convert("RGB"))
                        if max(stat.stddev) < 4.0:
                            defects.append({
                                "scene_number": sc_num,
                                "fault_stage": "STAGE_4_IMAGE",
                                "reason": f"Scene {sc_num} monochrome/corrupt frame (stddev={max(stat.stddev):.2f})",
                            })
                except Exception as exc:
                    defects.append({"scene_number": sc_num, "fault_stage": "STAGE_4_IMAGE", "reason": f"Scene {sc_num} image unreadable: {exc}"})

                expected_cids = stage3_chars_by_scene.get(sc_num, [])
                actual_cids = list(vis.get("character_ids", []))
                if expected_cids and set(expected_cids) != set(actual_cids):
                    defects.append({
                        "scene_number": sc_num,
                        "fault_stage": "STAGE_4_IMAGE",
                        "reason": f"Scene {sc_num} character mismatch: stage3={expected_cids} vs stage4={actual_cids}",
                    })
                for cid in actual_cids:
                    sheet_info = char_sheets_by_id.get(cid)
                    if not sheet_info or cid not in vis.get("image_prompt", ""):
                        defects.append({
                            "scene_number": sc_num,
                            "fault_stage": "STAGE_4_IMAGE",
                            "reason": f"Scene {sc_num} missing locked character sheet/prompt '{cid}'",
                        })
                    elif not sheet_info.get("ref_image_path") or not os.path.exists(sheet_info["ref_image_path"]):
                        defects.append({
                            "scene_number": sc_num,
                            "fault_stage": "STAGE_4_IMAGE",
                            "reason": f"Scene {sc_num} character sheet image missing on disk for '{cid}'",
                        })
                    else:
                        expected_sha = sheet_info.get("ref_image_sha256")
                        scene_hashes = vis.get("character_ref_hashes") or {}
                        if expected_sha and scene_hashes.get(cid) != expected_sha:
                            defects.append({
                                "scene_number": sc_num,
                                "fault_stage": "STAGE_4_IMAGE",
                                "reason": f"Scene {sc_num} character-to-image hash mismatch for '{cid}': got {scene_hashes.get(cid)} != {expected_sha}",
                            })

        # Unmasked Pre-BGM Speech Gap Scan via FFmpeg silencedetect (> 1.2s below -48dB inside scene speech bounds)
        speech_scan_target = raw_speech_video_path if (raw_speech_video_path and os.path.exists(raw_speech_video_path)) else final_video_path
        if os.path.exists(speech_scan_target):
            ff = VideoAssembler.get_ffmpeg_exe()
            sd = subprocess.run(
                [ff, "-i", speech_scan_target, "-af", "silencedetect=noise=-48dB:d=1.2", "-f", "null", "-"],
                capture_output=True, text=True,
            )
            starts = [float(x) for x in re.findall(r"silence_start:\s*([\d\.]+)", sd.stderr or "")]
            ends = [float(x) for x in re.findall(r"silence_end:\s*([\d\.]+)", sd.stderr or "")]
            speech_start = float(scene_entries[0].get("start_sec", 0.0)) if scene_entries else 0.0
            speech_end = float(scene_entries[-1].get("end_sec", 0.0)) if scene_entries else 0.0
            for idx_s, s_t in enumerate(starts):
                e_t = ends[idx_s] if idx_s < len(ends) else speech_end
                mid = (s_t + e_t) / 2.0
                if mid < speech_start or mid > speech_end:
                    continue  # skip optional instrumental branded intro/outro gaps
                owning_scene = 1
                for entry in scene_entries:
                    if float(entry.get("start_sec", 0.0)) <= mid <= float(entry.get("end_sec", 0.0)) + 0.1:
                        owning_scene = int(entry["scene_number"])
                        break
                if owning_scene not in flagged_voice_scenes:
                    flagged_voice_scenes.add(owning_scene)
                    defects.append({
                        "scene_number": owning_scene,
                        "fault_stage": "STAGE_5_VOICE",
                        "reason": f"Silent gap detected in speech bus ({s_t:.2f}s -> {e_t:.2f}s) inside scene {owning_scene}",
                    })

        # Per-Scene & Global Caption Completeness Verification (strip ASS override braces before word count)
        ass_txt = open(ass_path, "r", encoding="utf-8").read() if os.path.exists(ass_path) else ""
        dialogue_lines = [l for l in ass_txt.splitlines() if l.startswith("Dialogue:")]

        def _parse_ass_sec(t_str: str) -> float:
            try:
                h, m, s = t_str.strip().split(":")
                return int(h) * 3600 + int(m) * 60 + float(s)
            except Exception:
                return 0.0

        scene_cue_words: Dict[int, int] = {s.scene_number: 0 for s in stage3.revised_scenes}
        caption_words = 0
        for line in dialogue_lines:
            parts = line.split(",", 9)
            if len(parts) < 10:
                continue
            t_mid = (_parse_ass_sec(parts[1]) + _parse_ass_sec(parts[2])) / 2.0
            clean_txt = re.sub(r"\{[^}]*\}", "", parts[9])
            w_cnt = len(clean_txt.split())
            caption_words += w_cnt
            for entry in scene_entries:
                if float(entry.get("start_sec", 0.0)) <= t_mid <= float(entry.get("end_sec", 0.0)) + 0.15:
                    sn = int(entry["scene_number"])
                    scene_cue_words[sn] = scene_cue_words.get(sn, 0) + w_cnt
                    break

        spoken_words = sum(len(s.narration_text.split()) for s in stage3.revised_scenes)
        cov = round(caption_words / max(1, spoken_words), 4)
        if cov < 0.85:
            worst_scene = min(
                stage3.revised_scenes,
                key=lambda s: scene_cue_words.get(s.scene_number, 0) / max(1, len(s.narration_text.split())),
            ).scene_number
            defects.append({
                "scene_number": worst_scene,
                "fault_stage": "STAGE_5_VOICE",
                "reason": f"Caption word coverage low ({cov:.2%} < 85%; lowest scene={worst_scene})",
            })

        # Runtime check against target_length_sec
        if not allow_long_runtime_variance and meta["exists"]:
            tol = max(8.0, target_length_sec * 0.35)
            if abs(meta["duration_sec"] - target_length_sec) > tol:
                defects.append({
                    "scene_number": len(stage3.revised_scenes),
                    "fault_stage": "STAGE_5_VOICE",
                    "reason": f"Runtime {meta['duration_sec']}s outside target {target_length_sec}s +/- {tol}s",
                })

        return {
            "passed": len(defects) == 0,
            "defects": defects,
            "media_info": meta,
            "caption_coverage": cov,
            "checked_scenes": len(scene_entries),
        }

    # ------------------------------------------------------------------
    # END-TO-END ORCHESTRATION WITH BOUNDED RETRIES & SURGICAL REPAIR
    # ------------------------------------------------------------------
    @classmethod
    def run_pipeline(
        cls,
        inputs: PipelineInputs,
        *,
        qa_defect_injector: Optional[Any] = None,
    ) -> Dict[str, Any]:
        """
        Execute complete Stages 1->7 pipeline producing `final_video.mp4` + structured `changelog`.
        """
        inferred = cls.infer_parameters(inputs)
        lang_code = inferred["language"]
        lang_enum = {
            "en": VideoLanguage.ENGLISH,
            "hi": VideoLanguage.HINDI,
            "bn": VideoLanguage.BENGALI,
            "sa": VideoLanguage.SANSKRIT,
        }.get(lang_code, VideoLanguage.ENGLISH)

        slug = re.sub(r"[^a-zA-Z0-9]+", "_", inputs.topic.strip().lower()).strip("_")[:24] or "video"
        job_id = f"JOB-{hashlib.sha256(f'{inputs.topic}:{time.time()}'.encode('utf-8')).hexdigest()[:8].upper()}"
        out_dir = inputs.output_dir or os.path.join("studio_output", f"{slug}_{job_id.lower()}")
        os.makedirs(out_dir, exist_ok=True)

        changelog: Dict[str, Any] = {
            "job_id": job_id,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "inputs": inputs.model_dump(),
            "inferred": inferred,
            "stages": {},
            "repairs": [],
        }

        # --- STAGE 1 (with quality gate + retry) ---
        s1: Optional[Stage1ResearchOutput] = None
        for attempt in range(1, 4):
            cand1 = cls.run_stage1_research(
                inputs.topic,
                language_code=lang_code,
                db_path=inputs.db_path,
                allow_online_research=inputs.allow_online_research,
                allow_geo_brain=inputs.allow_geo_brain,
                attempt=attempt,
            )
            ok1, errs1 = cand1.validate_gate()
            if ok1:
                s1 = cand1
                changelog["stages"]["stage_1_research"] = {
                    "attempts": attempt,
                    "domain": s1.domain_profile,
                    "facts_count": len(s1.key_facts),
                    "kb_sections": s1.kb_discourse_sections,
                    "core_question_or_promise": s1.core_question_or_promise,
                }
                break
            if attempt == 3:
                raise RuntimeError(f"Stage 1 failed quality gate after 3 attempts: {errs1}")

        assert s1 is not None

        # --- STAGE 2 (with quality gate + retry) ---
        s2: Optional[DraftScriptOutput] = None
        for attempt in range(1, 4):
            cand2 = cls.run_stage2_scriptwriter(
                s1,
                target_length_min=inputs.target_length_min,
                attempt=attempt,
                allow_online_llm=inputs.allow_online_research,
            )
            ok2, errs2 = cand2.validate_gate()
            if ok2:
                s2 = cand2
                changelog["stages"]["stage_2_scriptwriter"] = {
                    "attempts": attempt,
                    "scene_count": len(s2.scenes),
                    "hook_duration_sec": s2.scenes[0].estimated_duration_sec,
                }
                break
            if attempt == 3:
                raise RuntimeError(f"Stage 2 failed quality gate after 3 attempts: {errs2}")

        assert s2 is not None

        # --- STAGE 3 (reorganizer + persistent character bible) ---
        s3 = cls.run_stage3_reorganizer(
            s2,
            topic=inputs.topic,
            research=s1,
            max_exposition_sec=inferred["max_exposition_sec"],
            series_id=inputs.series_id,
            db_path=inputs.db_path,
            bible_dir=inputs.bible_dir,
        )
        ok3, errs3 = s3.validate_gate()
        if not ok3:
            raise RuntimeError(f"Stage 3 failed quality gate: {errs3}")
        changelog["stages"]["stage_3_reorganizer"] = {
            "revised_scene_count": len(s3.revised_scenes),
            "characters_extracted": [c.name for c in s3.character_sheet],
            "hook_promoted_from_scene": s3.hook_promoted_from_scene,
            "qdt_order_delta": s3.qdt_order_delta,
            "emotion_entropy_ratio": s3.emotion_entropy_ratio,
        }

        # --- STAGE 4 (character ref sheets + per-scene visuals) ---
        effective_db = inputs.db_path or os.environ.get("GEO_ENGINE_DB_PATH")
        b_dir = inputs.bible_dir or (os.path.dirname(effective_db) if effective_db else None)
        bible = CharacterBibleStore(
            json_path=os.path.join(b_dir, "character_bible.json") if b_dir else None,
            markdown_path=os.path.join(b_dir, "CHARACTER_REFERENCE_BIBLE.md") if b_dir else None,
            db_path=inputs.db_path,
            sync_sqlite=True,
        )
        s4 = Stage4VisualFactory.generate_stage4_visuals(
            topic=inputs.topic,
            scenes=[sc.model_dump() for sc in s3.revised_scenes],
            character_sheet=[c.model_dump() for c in s3.character_sheet],
            output_dir=out_dir,
            aspect_ratio=inferred["aspect_ratio"],
            resolution=f"{inferred['width']}x{inferred['height']}",
            channel_name=inputs.channel_name,
            logo_path=inputs.logo_path,
            series_id=inputs.series_id,
            visual_backend=inputs.visual_backend,
            bible_store=bible,
        )
        changelog["stages"]["stage_4_visuals"] = {
            "style_seed": s4["style_bible"]["style_seed"],
            "character_sheets_count": len(s4["character_sheets"]),
            "scene_plates_rendered": len(s4["scene_visuals"]),
        }

        # --- STAGE 5 (per-scene emotion TTS + LUFS normalization + timing map) ---
        def _infer_speaker_gender(char_obj: Optional[CharacterSpec]) -> str:
            if char_obj is None:
                return "MALE"
            c_txt = f"{char_obj.name} {char_obj.role} {char_obj.physical_description}".lower()
            if any(k in c_txt for k in ("kavya", "priya", "ananya", "swara", "neerja", "tanishaa", "female", "woman", "sister", "maharani", "queen", "devi")):
                return "FEMALE"
            return "MALE"

        audio_dir = os.path.join(out_dir, "stage5_audio")
        char_by_id = {c.character_id: c for c in s3.character_sheet}
        timing_entries: List[Dict[str, Any]] = []
        cursor_s5 = 0.0
        for sc in s3.revised_scenes:
            spk_char = char_by_id.get(sc.character_ids[0]) if (sc.character_ids and sc.character_ids[0] in char_by_id) else None
            trait = spk_char.personality_voice_trait if spk_char else ""
            spk_gender = _infer_speaker_gender(spk_char)
            t_res = MultilingualVoiceSynthesizer.synthesize_scene_audio_clip(
                scene_id=sc.scene_number,
                text=sc.narration_text,
                out_dir=audio_dir,
                language=lang_enum,
                gender=spk_gender,
                emotion_tag=sc.emotion_tag,
                personality_voice_trait=trait,
                tts_backend=inputs.tts_backend,
                duration_hint_sec=sc.estimated_duration_sec if inputs.tts_backend == "synthetic_fixture" else None,
                voice_preset=inputs.voice_preset,
                clause_modulation=inputs.clause_modulation,
            )
            t_res["narration_text"] = sc.narration_text
            t_res["start_sec"] = round(cursor_s5, 3)
            t_res["end_sec"] = round(cursor_s5 + t_res["duration_sec"], 3)
            cursor_s5 += t_res["duration_sec"]
            timing_entries.append(t_res)

        changelog["stages"]["stage_5_voiceover"] = {
            "language": lang_code,
            "voice_preset": inputs.voice_preset,
            "voice_id": timing_entries[0]["voice_id"] if timing_entries else "",
            "clause_modulation": inputs.clause_modulation,
            "total_clauses_synthesized": sum(int(t.get("clause_count", 1)) for t in timing_entries),
            "max_pitch_span_hz": max((int(t.get("pitch_span_hz", 0)) for t in timing_entries), default=0),
            "max_rate_span_pct": max((int(t.get("rate_span_pct", 0)) for t in timing_entries), default=0),
            "clips_synthesized": len(timing_entries),
            "total_voice_duration_sec": round(cursor_s5, 3),
        }

        # Optional test hook to inject a controlled single-scene fault prior to initial assembly/QA
        if qa_defect_injector is not None:
            qa_defect_injector(out_dir=out_dir, stage3=s3, stage4=s4, timing_entries=timing_entries)

        # --- STAGE 6 (assembly -> final_video.mp4) ---
        s6 = VideoAssembler.assemble_final_mp4(
            scene_plan=s4["scene_visuals"],
            timing_entries=timing_entries,
            output_dir=out_dir,
            width=inferred["width"],
            height=inferred["height"],
            fps=inferred["fps"],
            language_code=lang_code,
            channel_name=inputs.channel_name,
            logo_path=inputs.logo_path,
            burn_subtitles=inputs.burn_subtitles,
            topic=inputs.topic,
        )
        changelog["stages"]["stage_6_assembly"] = {
            "final_video_path": s6["final_video_path"],
            "total_duration_sec": s6["total_duration_sec"],
            "intro_offset_sec": s6["intro_offset_sec"],
        }

        # --- STAGE 7 (QA check + surgical single-segment repair loop) ---
        qa_report = cls.run_stage7_qa_check(
            final_video_path=s6["final_video_path"],
            raw_speech_video_path=s6.get("raw_concat_mp4"),
            timing_map_path=s6["timing_map_path"],
            ass_path=s6["ass_path"],
            stage3=s3,
            stage4=s4,
            target_length_sec=inputs.target_length_min * 60.0,
            target_width=inferred["width"],
            target_height=inferred["height"],
            target_fps=inferred["fps"],
        )

        repair_round = 0
        while not qa_report["passed"] and repair_round < 2:
            repair_round += 1
            repaired_scenes = set()
            for defect in qa_report["defects"]:
                sc_num = int(defect["scene_number"])
                fault = defect["fault_stage"]
                sc_idx = max(0, min(len(s3.revised_scenes) - 1, sc_num - 1))
                sc_obj = s3.revised_scenes[sc_idx]

                if fault == "STAGE_4_IMAGE":
                    # Regenerate ONLY Scene sc_num's visual plate cleanly
                    partial_s4 = Stage4VisualFactory.generate_stage4_visuals(
                        topic=inputs.topic,
                        scenes=[sc_obj.model_dump()],
                        character_sheet=[c.model_dump() for c in s3.character_sheet],
                        output_dir=out_dir,
                        aspect_ratio=inferred["aspect_ratio"],
                        resolution=f"{inferred['width']}x{inferred['height']}",
                        channel_name=inputs.channel_name,
                        logo_path=inputs.logo_path,
                        series_id=inputs.series_id,
                        visual_backend=inputs.visual_backend,
                        bible_store=bible,
                    )
                    s4["scene_visuals"][sc_idx] = partial_s4["scene_visuals"][0]
                elif fault == "STAGE_5_VOICE":
                    # Regenerate ONLY Scene sc_num's voice WAV cleanly
                    spk_char = char_by_id.get(sc_obj.character_ids[0]) if (sc_obj.character_ids and sc_obj.character_ids[0] in char_by_id) else None
                    trait = spk_char.personality_voice_trait if spk_char else ""
                    new_t = MultilingualVoiceSynthesizer.synthesize_scene_audio_clip(
                        scene_id=sc_obj.scene_number,
                        text=sc_obj.narration_text,
                        out_dir=audio_dir,
                        language=lang_enum,
                        gender=_infer_speaker_gender(spk_char),
                        emotion_tag=sc_obj.emotion_tag,
                        personality_voice_trait=trait,
                        tts_backend=inputs.tts_backend,
                        duration_hint_sec=sc_obj.estimated_duration_sec if inputs.tts_backend == "synthetic_fixture" else None,
                        voice_preset=inputs.voice_preset,
                        clause_modulation=inputs.clause_modulation,
                    )
                    new_t["narration_text"] = sc_obj.narration_text
                    timing_entries[sc_idx] = new_t

                repaired_scenes.add(sc_num)
                changelog["repairs"].append({
                    "round": repair_round,
                    "scene_number": sc_num,
                    "fault_stage": fault,
                    "reason": defect["reason"],
                })

            # Re-render ONLY repaired clip(s) and re-mux cleanly
            s6 = VideoAssembler.assemble_final_mp4(
                scene_plan=s4["scene_visuals"],
                timing_entries=timing_entries,
                output_dir=out_dir,
                width=inferred["width"],
                height=inferred["height"],
                fps=inferred["fps"],
                language_code=lang_code,
                channel_name=inputs.channel_name,
                logo_path=inputs.logo_path,
                burn_subtitles=inputs.burn_subtitles,
                topic=inputs.topic,
                dirty_scenes=sorted(repaired_scenes) if repaired_scenes else None,
            )
            changelog["repairs"][-1]["reused_clips"] = s6.get("reused_clips", [])
            changelog["repairs"][-1]["rendered_clips"] = s6.get("rendered_clips", [])
            qa_report = cls.run_stage7_qa_check(
                final_video_path=s6["final_video_path"],
                timing_map_path=s6["timing_map_path"],
                ass_path=s6["ass_path"],
                stage3=s3,
                stage4=s4,
                target_length_sec=inputs.target_length_min * 60.0,
                target_width=inferred["width"],
                target_height=inferred["height"],
                target_fps=inferred["fps"],
                raw_speech_video_path=s6.get("raw_concat_mp4"),
            )

        changelog["stages"]["stage_7_qa"] = {
            "passed": qa_report["passed"],
            "defects": qa_report["defects"],
            "repair_rounds": repair_round,
            "caption_coverage": qa_report["caption_coverage"],
        }

        changelog_json_path = os.path.join(out_dir, "changelog.json")
        changelog_md_path = os.path.join(out_dir, "changelog.md")
        with open(changelog_json_path, "w", encoding="utf-8") as f:
            json.dump(changelog, f, indent=2, ensure_ascii=False)

        md_lines = [
            f"# Pipeline Execution Changelog (`{job_id}`)",
            f"- **Topic:** {inputs.topic}",
            f"- **Output Video:** `{s6['final_video_path']}`",
            f"- **Format:** `{inferred['width']}x{inferred['height']}` @ `{inferred['fps']}fps` (`{inputs.aspect_ratio}`)",
            f"- **Stage 1 Angle:** {s1.creative_angle}",
            f"- **Stage 2 Script:** {len(s2.scenes)} scenes (Hook={s2.scenes[0].estimated_duration_sec}s)",
            f"- **Stage 3 Reorg:** {len(s3.revised_scenes)} scenes | Characters={len(s3.character_sheet)} | Entropy Ratio={s3.emotion_entropy_ratio} | QDT Hook Delta={s3.qdt_order_delta}",
            f"- **Stage 4 Assets:** {len(s4['scene_visuals'])} scene plates + {len(s4['character_sheets'])} locked character sheets",
            f"- **Stage 5 Audio:** {len(timing_entries)} normalized WAVs ({round(cursor_s5, 2)}s speech)",
            f"- **Stage 6 Assembly:** {s6['total_duration_sec']}s (`captions_{lang_code}.ass/.srt` + `audio_timing_map.json`)",
            f"- **Stage 7 QA:** `{'PASS' if qa_report['passed'] else 'FAIL'}` | Repairs: {len(changelog['repairs'])} | Caption Coverage: {qa_report['caption_coverage']}",
        ]
        with open(changelog_md_path, "w", encoding="utf-8") as f:
            f.write("\n".join(md_lines) + "\n")

        # Persist isolated pipeline telemetry to creator_pipeline_jobs (never epistemic claims)
        try:
            store = EventStore(db_path=inputs.db_path)
            store.save_creator_pipeline_job({
                "job_id": job_id,
                "topic": inputs.topic,
                "series_id": inputs.series_id,
                "aspect_ratio": inputs.aspect_ratio,
                "resolution": f"{inferred['width']}x{inferred['height']}",
                "fps": inferred["fps"],
                "status": "QA_PASSED" if qa_report["passed"] else "QA_FAILED",
                "stage_reached": 7,
                "final_video_path": s6["final_video_path"],
                "changelog": changelog,
            })
        except Exception:
            pass

        return {
            "status": "PIPELINE_COMPLETE" if qa_report["passed"] else "PIPELINE_QA_WARNING",
            "job_id": job_id,
            "final_video_path": s6["final_video_path"],
            "changelog_json_path": changelog_json_path,
            "changelog_md_path": changelog_md_path,
            "audio_timing_map_path": s6["timing_map_path"],
            "stage1": s1.model_dump(),
            "stage2": s2.model_dump(),
            "stage3": s3.model_dump(),
            "stage4": s4,
            "stage6": s6,
            "stage7_qa": qa_report,
            "changelog": changelog,
        }
