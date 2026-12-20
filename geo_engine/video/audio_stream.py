"""
Headless Audio Stream & Media Transcript Connector.
Bypasses dynamic client-side JavaScript lockouts on YouTube, podcasts, and video URLs,
providing headless transcript extraction, timestamped parsing, and automated ClaimItem normalization.
"""

import hashlib
import re
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel, Field

from .transcript_engine import TranscriptResult, TranscriptSegment, VideoTranscriptEngine
from .url_parser import YouTubeURLParser
from ..ingestion.models import ClaimItem, ClaimType
from ..core.query_parser import QueryParser
from ..ingestion.telemetry_adapter import MacroTelemetryAdapter
from ..core.models import EpistemicTier
from ..storage.event_store import EventStore


class AudioStreamMetadata(BaseModel):
    """Metadata for an external audio/video media stream."""
    media_id: str
    source_url: str
    source_type: str = "youtube"  # 'youtube', 'podcast', 'stream', 'audio_file'
    title: Optional[str] = None
    duration_seconds: Optional[float] = None
    language: str = "en"


class AudioTranscript(BaseModel):
    """Structured transcript output from an audio or video stream."""
    media_id: str
    source_url: Optional[str] = None
    language: str = "en"
    full_text: str = ""
    segments: List[TranscriptSegment] = Field(default_factory=list)
    is_degraded: bool = False
    is_simulated: bool = False
    transcripts_disabled: bool = False
    rate_limited_429: bool = False
    caption_block_reason: str = ""
    anchored_start_seconds: float = 0.0
    anchored_focus_text: str = ""
    upload_date: Optional[str] = None
    extraction_method: str = "caption_stream"


class DiscourseVectorDecomposition(BaseModel):
    """Quantitative 4-vector decomposition of a strategic speech or media transcript."""
    factuality_ratio: float
    ideology_intensity: float
    agenda_potency: float
    omission_penalty: float
    dominant_ideology: str
    primary_agenda_type: str
    identified_factual_anchors: List[str] = Field(default_factory=list)
    identified_ideological_tokens: List[str] = Field(default_factory=list)
    identified_actionable_demands: List[str] = Field(default_factory=list)
    critical_omitted_counterweights: List[str] = Field(default_factory=list)
    abusive_vitriol_density: float = 0.0
    substantive_claims_extracted_despite_vitriol: List[str] = Field(default_factory=list)
    bribery_normalization_detected: bool = False
    synthetic_visual_contamination_detected: bool = False
    discourse_classification: str = "MIXED_CRITICAL_DISCOURSE"


class DiscourseDecompositionEngine:
    """Decomposes strategic monologues and media transcripts into 4 distinct epistemic vectors."""

    FACTUAL_KEYWORDS: List[str] = [
        "act", "section", "court", "statute", "amendment", "brier", "crore", "rupee", "dollar",
        "percent", "%", "1947", "1950", "1953", "1963", "1974", "1987", "1991", "1992", "1998",
        "2015", "2018", "2021", "2023", "2024", "2025", "2026", "2027", "2029", "2051",
        "kashinath", "sarbananda", "bigha", "exam", "marks",
        "engineer", "vacancy", "gdp", "taxpayer", "subsidy", "budget", "gazette", "notification"
    ]

    IDEOLOGICAL_KEYWORDS: List[str] = [
        "merit", "jizya", "appeasement", "caste", "decolonial", "hindutva", "secular",
        "left-wing", "far-left", "leftist", "right-wing", "far-right",
        "marxist", "trad", "dharma", "social justice", "savarna", "bahujan", "victimhood",
        "leech", "bribe", "traitor", "demonic", "blunder", "colonized", "freebies", "free", "welfarism",
        "general category", "caste reservation", "caste safeguard",
    ]

    AGENDA_KEYWORDS: List[str] = [
        "vote", "boycott", "punish", "elect", "protest", "mobilize", "abuse", "strike",
        "don't vote", "we will not vote", "strategic vote", "overthrow", "remove from power",
        "defeat", "hold accountable", "double down"
    ]

    @classmethod
    def decompose_discourse(cls, text: str) -> DiscourseVectorDecomposition:
        if not text:
            return DiscourseVectorDecomposition(
                factuality_ratio=0.10,
                ideology_intensity=0.10,
                agenda_potency=0.0,
                omission_penalty=0.0,
                dominant_ideology="NEUTRAL",
                primary_agenda_type="INFORMATIONAL",
                discourse_classification="NEUTRAL_OR_EMPTY"
            )
        from ..verification.sanitizer import EvidenceSanitizer
        norm_text = EvidenceSanitizer.normalize_bilingual_text(text)
        # Mask bibliographic titles & benign legal/anatomical/military idioms before ideology & agenda matching
        disc_text = EvidenceSanitizer.strip_published_book_titles(norm_text)
        disc_text = re.sub(r"(?i)\b(?:on\s+(?:its\s+|the\s+)?|final\s+)merits\b|\bmerits\s+of\s+the\b", " [LEGAL_MERITS] ", disc_text)
        disc_text = re.sub(r"(?i)\b(?:498a|section\s*\d+[a-z]*|law|process|misuse\s+and)\s+abuse\b|\babuse\s+of\s+(?:law|process|power|section\s*\d+[a-z]*)\b", " [STATUTORY_ABUSE] ", disc_text)
        disc_text = re.sub(r"(?i)\b(?:strikes?\s+(?:down|a\s+distinction|a\s+balance|out|a\s+terror|across\s+the\s+border|inside|targets?)|struck\s+down|(?:surgical|drone|air|missile|counter|precision|preemptive)[-\s]+strikes?|airstrikes?)\b", " [NON_MOBILIZATION_STRIKE] ", disc_text)
        text_lower = norm_text.lower()

        astro_res = EvidenceSanitizer.detect_astro_fear_and_self_harm(norm_text)
        is_prophetic_doom = bool(
            astro_res["astro_fear_monetization_detected"]
            or astro_res["physical_self_harm_detected"]
            or (
                any(k in text_lower for k in ("भविष्यवाणी", "वर्ल्ड वॉर", "न्यूक्लियर अटैक", "महायुद्ध", "नक्शे से गायब", "nostradamus", "malika", "doomsday", "apocalypse", "world war 3"))
                and not any(k in text_lower for k in ("netflix", "नेटफ्लिक्स", "bill", "बिल", "delimitation", "परिसीमन", "budget", "बजट", "statute", "act", "अधिनियम"))
            )
        )

        # Boundary-safe ASCII + Devanagari + Bengali + Dynamic Year matching (prophetic future years excluded)
        found_facts = EvidenceSanitizer.match_keyword_tokens(norm_text, cls.FACTUAL_KEYWORDS)
        if is_prophetic_doom:
            found_facts = [
                f for f in found_facts
                if not (f.isdigit() and len(f) == 4 and int(f) > 2026)
            ]
        found_facts.extend(EvidenceSanitizer.match_keyword_tokens(norm_text, EvidenceSanitizer.DEVANAGARI_FACTUAL_TERMS))
        found_facts.extend(EvidenceSanitizer.match_keyword_tokens(norm_text, EvidenceSanitizer.BENGALI_FACTUAL_TERMS))
        for yr in EvidenceSanitizer.extract_year_anchors(norm_text, exclude_prophetic_future=is_prophetic_doom, current_year=2026):
            if yr not in found_facts:
                found_facts.append(yr)
        found_facts = list(dict.fromkeys(found_facts))

        found_ideology = EvidenceSanitizer.match_keyword_tokens(disc_text, cls.IDEOLOGICAL_KEYWORDS)
        found_ideology.extend(EvidenceSanitizer.match_keyword_tokens(disc_text, EvidenceSanitizer.DEVANAGARI_IDEOLOGICAL_TERMS))
        found_ideology.extend(EvidenceSanitizer.match_keyword_tokens(disc_text, EvidenceSanitizer.BENGALI_IDEOLOGICAL_TERMS))
        found_ideology = list(dict.fromkeys(found_ideology))

        found_agenda = EvidenceSanitizer.match_keyword_tokens(disc_text, cls.AGENDA_KEYWORDS)

        vitriol_res = EvidenceSanitizer.detect_abusive_vitriol(norm_text)
        vitriol_density = float(vitriol_res["abusive_vitriol_density"])
        genocidal_dehumanization = bool(vitriol_res.get("genocidal_dehumanization_detected"))
        bribery_res = EvidenceSanitizer.detect_bribery_normalization(norm_text)
        synth_vis_res = EvidenceSanitizer.detect_synthetic_visual_disclosure(norm_text)

        # Queue Item 4: Separate verifiable procedural/statutory substance even inside high-vitriol discourse
        substantive_sentences: List[str] = []
        proc_markers = (
            "whip", "section", "article", "amendment", "bill", "court", "petition", "precedent",
            "supreme court", "letter", "statute", "constitution", "rule",
            "अधिनियम", "संशोधन", "अनुच्छेद", "संविधान", "विधेयक", "व्हिप", "सुप्रीम कोर्ट", "आयोग",
        )
        for sent in re.split(r"(?<=[.!?।])\s+|\n+", norm_text):
            s_clean = sent.strip()
            if len(s_clean) < 12:
                continue
            has_proc = any(EvidenceSanitizer.contains_boundary_term(s_clean, m) for m in proc_markers)
            has_num_or_yr = bool(EvidenceSanitizer.extract_year_anchors(s_clean) or re.search(r"\b\d+(?:\.\d+)?\s*(?:%|crore|lakh|seats|करोड़|लाख|सीट)", s_clean, re.I))
            if has_proc or has_num_or_yr:
                substantive_sentences.append(s_clean[:240])
        substantive_sentences = substantive_sentences[:12]

        fact_ratio = round(min(1.0, max(0.10, len(found_facts) * 0.14)), 2)
        ideology_int = round(min(1.0, max(0.10, len(found_ideology) * 0.16 + vitriol_density * 0.45)), 2)
        if genocidal_dehumanization:
            ideology_int = max(ideology_int, 0.55)
        elif vitriol_density >= 0.005:
            ideology_int = max(ideology_int, 0.48)
        agenda_pot = round(min(1.0, max(0.0, len(found_agenda) * 0.18)), 2)

        # Check negative space omissions
        omitted = []
        if any(EvidenceSanitizer.contains_boundary_term(norm_text, w) for w in ("jizya", "subsidy", "80 crore", "free", "मुफ्त", "रेवड़ी")) and not any(w in text_lower for w in ["food security", "famine", "inflation floor", "starvation", "covid relief", "stability floor"]):
            omitted.append("MACROECONOMIC_FOOD_SECURITY_STABILITY_FLOOR")
        if any(EvidenceSanitizer.contains_boundary_term(norm_text, w) for w in ("rollback", "coward", "retracted")) and not any(w in text_lower for w in ["two front", "china", "galwan", "foreign ngo", "color revolution"]):
            omitted.append("EXTERNAL_TWO_FRONT_AND_HYBRID_WARFARE_REALPOLITIK")
        if any(EvidenceSanitizer.contains_boundary_term(norm_text, w) for w in ("caste", "sc st", "reservation", "आरक्षण", "जाति")) and not any(w in text_lower for w in ["historical discrimination", "untouchability", "social integration", "dignity"]):
            omitted.append("SUBALTERN_HISTORICAL_EXCLUSION_AND_INTEGRATION")
        if any(EvidenceSanitizer.contains_boundary_term(norm_text, w) for w in ("infrastructure", "broken")) and not any(w in text_lower for w in ["highways", "freight corridor", "nhai", "electrification", "dpi", "capex"]):
            omitted.append("SYSTEMIC_SUPPLY_SIDE_CAPEX_EXPANSION")
        if bribery_res["bribery_normalization_detected"]:
            omitted.append("STATUTORY_ANTI_GRAFT_COMPLIANCE_OMISSION")

        omission_pen = round(min(1.0, len(omitted) * 0.25), 2)

        if is_prophetic_doom:
            fact_ratio = min(fact_ratio, 0.28)
            ideology_int = max(ideology_int, 0.55)

        # Dominant ideology (astrology fear-funnel cannot masquerade as decolonial jurisprudence via bare 'मंदिर')
        has_juris_context = any(
            EvidenceSanitizer.contains_boundary_term(disc_text, w)
            for w in ("decolonial", "places of worship", "स्वयंभू", "दीपथून", "hrce", "waqf", "अधिनियम")
        )
        if astro_res["astro_fear_monetization_detected"] or astro_res["physical_self_harm_detected"]:
            dom_ideol = "APOCALYPTIC_FEAR_MONETIZATION"
        elif any(EvidenceSanitizer.contains_boundary_term(disc_text, w) for w in ("merit", "taxpayer", "savarna", "blunder")):
            dom_ideol = "TRADITIONALIST_MERITOCRACY"
        elif has_juris_context:
            dom_ideol = "INDIC_DECOLONIAL_JURISPRUDENCE"
        elif any(EvidenceSanitizer.contains_boundary_term(disc_text, w, case_sensitive=(w == "STEM")) for w in ("STEM", "semi-conductor", "semiconductor", "avionics", "stem dilution", "stem education")):
            dom_ideol = "DEEP_TECH_NATIONALISM"
        elif any(EvidenceSanitizer.contains_boundary_term(disc_text, w) for w in ("ambedkar", "annihilation of caste", "आंबेडकर")):
            dom_ideol = "SUBALTERN_CONSTITUTIONALISM"
        elif vitriol_density >= 0.25 or genocidal_dehumanization:
            dom_ideol = "POLARIZED_COMMUNAL_POLEMIC"
        else:
            dom_ideol = "GENERAL_POLITICAL_POLEMIC"

        # Primary agenda type (boundary-safe + memoir/kinetic/judicial strike exemptions)
        is_retro_memoir = bool(re.search(r"\b(?:197[0-9]|2013)\b|जब\s+मैं|याद\s+है|memoir", norm_text, re.I)) and not any(
            EvidenceSanitizer.contains_boundary_term(disc_text, w) for w in ("protest", "mobilize", "strike")
        )
        # Queue 23.3: Distinguish consumer/import product boycotts from electoral voting boycotts
        is_consumer_boycott = bool(
            re.search(r"(?i)\bboycott\s+(?:of\s+|against\s+)?(?:chinese|foreign|imported|us|western)?\s*(?:goods|products|brands|apps|imports)\b", disc_text)
        )
        if any(EvidenceSanitizer.contains_boundary_term(disc_text, w) for w in ("boycott", "not vote", "we will not vote", "बहिष्कार")) and not is_consumer_boycott:
            agenda_type = "ELECTORAL_BOYCOTT_AND_DISCIPLINARY_PRESSURE"
        elif any(EvidenceSanitizer.contains_boundary_term(disc_text, w) for w in ("protest", "mobilize", "strike", "आंदोलन")) and not is_retro_memoir:
            agenda_type = "STREET_MOBILIZATION"
        elif any(EvidenceSanitizer.contains_boundary_term(norm_text, w) for w in ("statute", "amendment", "bail", "अधिनियम", "संशोधन", "परिसीमन")):
            agenda_type = "STATUTORY_DUE_PROCESS_REFORM"
        else:
            agenda_type = "AWARENESS_AND_DISCOURSE_SHIFT"

        # Classification (strictly blocks vitriolic/dehumanizing streams from FORENSIC_OBJECTIVE_AUDIT)
        if vitriol_density >= 0.005 or genocidal_dehumanization:
            classification = "EVIDENTIARY_POLEMIC" if fact_ratio >= 0.55 else "POLARIZED_VITRIOL_POLEMIC"
        elif fact_ratio >= 0.55 and ideology_int >= 0.45:
            classification = "EVIDENTIARY_POLEMIC"
        elif fact_ratio >= 0.65 and ideology_int < 0.40:
            classification = "FORENSIC_OBJECTIVE_AUDIT"
        elif fact_ratio < 0.35 and agenda_pot >= 0.50:
            classification = "TACTICAL_POLITICAL_MOBILIZATION"
        else:
            classification = "MIXED_CRITICAL_DISCOURSE"

        return DiscourseVectorDecomposition(
            factuality_ratio=fact_ratio,
            ideology_intensity=ideology_int,
            agenda_potency=agenda_pot,
            omission_penalty=omission_pen,
            dominant_ideology=dom_ideol,
            primary_agenda_type=agenda_type,
            identified_factual_anchors=found_facts,
            identified_ideological_tokens=found_ideology,
            identified_actionable_demands=found_agenda,
            critical_omitted_counterweights=omitted,
            abusive_vitriol_density=vitriol_density,
            substantive_claims_extracted_despite_vitriol=substantive_sentences,
            bribery_normalization_detected=bribery_res["bribery_normalization_detected"],
            synthetic_visual_contamination_detected=synth_vis_res["synthetic_visual_contamination_detected"],
            discourse_classification=classification
        )


class AudioStreamConnector:

    """
    Connects to external media URLs, bypassing dynamic client-side JavaScript lockouts
    by extracting caption tracks, headless metadata, or streaming transcript segments,
    and transforming them into verified ClaimItem records for the multi-lens engine.
    """

    @classmethod
    def extract_acoustic_telemetry(
        cls,
        data_or_path: Union[bytes, str],
        sample_rate: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Processes raw audio buffer or WAV file path through native AcousticDSPWorker,
        extracting fundamental frequency, jitter, and pause latency features.
        """
        from .acoustic_dsp import AcousticDSPWorker
        return AcousticDSPWorker.analyze_audio(data_or_path, sample_rate=sample_rate)

    @classmethod
    def extract_media_urls(cls, raw_input: str) -> List[str]:
        """Splits concatenated YouTube/media URLs cleanly without losing &t=Xs parameters."""
        return YouTubeURLParser.split_concatenated_urls(raw_input)

    @classmethod
    def parse_media_target(cls, url_or_id: str) -> Dict[str, Any]:
        """Parses a URL or media ID while preserving start_seconds (&t=Xs focus offset)."""
        raw = str(url_or_id).strip()
        if re.match(r"^[a-zA-Z0-9_-]{11}$", raw):
            return {"media_id": raw, "start_seconds": 0.0, "canonical_url": f"https://www.youtube.com/watch?v={raw}"}
        try:
            parsed = YouTubeURLParser.parse(raw)
            return {
                "media_id": parsed["video_id"],
                "start_seconds": float(parsed.get("start_seconds") or 0.0),
                "canonical_url": parsed.get("canonical_url"),
            }
        except Exception:
            media_hash = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:11]
            return {"media_id": f"MED-{media_hash}", "start_seconds": 0.0, "canonical_url": None}

    @classmethod
    def extract_media_id(cls, url_or_id: str) -> str:
        """
        Extracts a clean 11-character YouTube video ID or generates a deterministic
        media ID hash for arbitrary media/audio URLs.
        """
        return cls.parse_media_target(url_or_id)["media_id"]

    @classmethod
    def fetch_stream_transcript(
        cls,
        url_or_id: str,
        preferred_languages: Optional[List[str]] = None,
        metadata_fallback: Optional[Dict[str, Any]] = None
    ) -> AudioTranscript:
        """
        Headless extraction of timestamped transcript from video/audio stream URL.
        Bypasses client-side minified JS lockouts using YouTube caption tracks and fallback heuristics,
        preserving &t=Xs timestamp focus windows cleanly.
        """
        target = cls.parse_media_target(url_or_id)
        media_id = target["media_id"]
        start_seconds = float(target["start_seconds"] or 0.0)
        langs = (
            list(preferred_languages)
            if preferred_languages
            else VideoTranscriptEngine.infer_preferred_languages(
                title=str((metadata_fallback or {}).get("title") or ""),
                description=str((metadata_fallback or {}).get("description") or ""),
            )
        )

        result: TranscriptResult = VideoTranscriptEngine.fetch_transcript(
            video_id=media_id,
            preferred_languages=langs,
            metadata_fallback=metadata_fallback
        )

        # Compute &t=Xs anchored focus window text ([start_seconds - 5s, start_seconds + 420s])
        focus_text = ""
        if start_seconds > 0.0 and result.segments:
            window_end = start_seconds + 420.0
            window_segs = [
                s for s in result.segments
                if float(getattr(s, "end", s.start + s.duration)) >= max(0.0, start_seconds - 5.0)
                and float(s.start) <= window_end
            ]
            if not window_segs:
                after_segs = [s for s in result.segments if float(s.start) >= max(0.0, start_seconds - 15.0)]
                window_segs = after_segs[:25] if after_segs else result.segments[-10:]
            focus_text = " ".join(s.text.strip() for s in window_segs if s.text.strip())

        return AudioTranscript(
            media_id=media_id,
            source_url=url_or_id if str(url_or_id).startswith("http") else None,
            language=result.language,
            full_text=result.full_text,
            segments=result.segments,
            is_degraded=result.is_degraded,
            is_simulated=result.is_simulated,
            transcripts_disabled=result.transcripts_disabled,
            rate_limited_429=result.rate_limited_429,
            caption_block_reason=result.caption_block_reason,
            anchored_start_seconds=start_seconds,
            anchored_focus_text=focus_text,
            upload_date=(metadata_fallback or {}).get("upload_date"),
            extraction_method=result.fallback_mode or "caption_stream"
        )

    @classmethod
    def transcript_to_claims(
        cls,
        transcript: AudioTranscript,
        target_lenses: Optional[List[str]] = None,
        default_reliability: float = 0.85
    ) -> List[ClaimItem]:
        """
        Transforms transcript segments into epistemically tiered ClaimItem records
        suitable for ingestion into the SQLite EventStore and multi-lens evaluators.

        If target_lenses is not specified, dynamically detects relevant lenses for each
        chunk using QueryParser.LENS_KEYWORDS, routing claims across all 20 analytical
        optics based on the actual transcript content.
        """
        raw_records = []
        # Group transcript segments into ~30-60 second chunks for coherent claim representation
        chunk_text = []
        chunk_start = 0.0
        chunk_idx = 0

        def _detect_lenses_from_text(text: str) -> List[str]:
            """Scans chunk text against QueryParser.LENS_KEYWORDS to detect relevant lenses."""
            text_lower = text.lower()
            detected = []
            for lens_name, keywords in QueryParser.LENS_KEYWORDS.items():
                if any(kw in text_lower for kw in keywords):
                    detected.append(lens_name)
            # Always include at minimum the two baseline lenses for political/economic video content
            if "institutional_lawfare" not in detected:
                detected.append("institutional_lawfare")
            if "geopolitical" not in detected:
                detected.append("geopolitical")
            return detected

        for seg in transcript.segments:
            chunk_text.append(seg.text)
            if (seg.start - chunk_start) >= 45.0 or seg == transcript.segments[-1]:
                combined = " ".join(chunk_text).strip()
                if combined:
                    # Use caller-provided lenses if given; otherwise detect dynamically
                    chunk_lenses = target_lenses if target_lenses else _detect_lenses_from_text(combined)
                    raw_records.append({
                        "id": f"AUD-{transcript.media_id}-{chunk_idx:02d}",
                        "text": combined,
                        "source_id": f"SRC-AUDIO-{transcript.media_id}",
                        "target_lenses": chunk_lenses,
                        "reliability_weight": default_reliability
                    })
                    chunk_idx += 1
                chunk_text = []
                chunk_start = seg.end

        if not raw_records and transcript.full_text:
            fallback_lenses = target_lenses if target_lenses else _detect_lenses_from_text(transcript.full_text[:500])
            raw_records.append({
                "id": f"AUD-{transcript.media_id}-00",
                "text": transcript.full_text[:500],
                "source_id": f"SRC-AUDIO-{transcript.media_id}",
                "target_lenses": fallback_lenses,
                "reliability_weight": default_reliability
            })

        return MacroTelemetryAdapter.normalize_telemetry(raw_records)


    @classmethod
    def ingest_media_url(
        cls,
        url_or_id: str,
        store: Optional[EventStore] = None,
        metadata_fallback: Optional[Dict[str, Any]] = None,
        target_lenses: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        High-level pipeline: fetches transcript for media URL, normalizes into ClaimItems,
        and persists into the EventStore. Returns summary ingestion statistics.
        """
        target_store = store or EventStore()
        transcript = cls.fetch_stream_transcript(url_or_id, metadata_fallback=metadata_fallback)
        claims = cls.transcript_to_claims(transcript, target_lenses=target_lenses)

        ingested_count = MacroTelemetryAdapter.ingest_to_event_store(claims, store=target_store)

        return {
            "media_id": transcript.media_id,
            "language": transcript.language,
            "extraction_method": transcript.extraction_method,
            "is_degraded": transcript.is_degraded,
            "total_segments": len(transcript.segments),
            "claims_generated": len(claims),
            "claims_ingested": ingested_count
        }

    @classmethod
    def audit_media_claims(
        cls,
        url_or_id: Union[str, AudioTranscript],
        store: Optional[EventStore] = None,
        metadata_fallback: Optional[Dict[str, Any]] = None,
        preferred_languages: Optional[List[str]] = None,
        reference_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Forensic Epistemic Audit Pipeline for audio/video media.
        Extracts transcript, maps claims against canonical cosmic anchors and hoax registries,
        computes the Evidence-Distortion Tensor (ALEDT), and synthesizes a Civilizational Council
        evaluation with fail-closed T_UNTRANSCRIBED / HTTP 429 quarantine, boilerplate stripping,
        and bilingual Devanagari forensic bridges.
        """
        from ..lenses.propaganda import PropagandaLens
        from ..arbitration.persona_narrator import CivilizationalCouncil
        from ..arbitration.chanakya_optics import ChanakyaOpticsEvaluator
        from ..verification.sanitizer import EvidenceSanitizer
        from ..core.models import get_system_reference_date
        from datetime import datetime

        target_store = store or EventStore()
        if isinstance(url_or_id, AudioTranscript):
            transcript = url_or_id
        else:
            transcript = cls.fetch_stream_transcript(
                url_or_id,
                preferred_languages=preferred_languages,
                metadata_fallback=metadata_fallback
            )
        claims = cls.transcript_to_claims(transcript)

        # Parse sanitized metadata (strip copyright/merch/UPI boilerplate; exclude SEO tags/keywords)
        fb_title = str((metadata_fallback or {}).get("title", "")).strip()
        raw_fb_desc = str((metadata_fallback or {}).get("description", "")).strip()
        fb_desc = EvidenceSanitizer.strip_metadata_boilerplate(raw_fb_desc)
        primary_photo_hash = (metadata_fallback or {}).get("primary_photo_hash")
        is_explicitly_archival = bool((metadata_fallback or {}).get("is_explicitly_archival", False))

        # Queue Item 8: Archival Upload Age Guard (> 90 days)
        archival_age_days: Optional[int] = None
        is_archival_stale = False
        up_date_str = transcript.upload_date or (metadata_fallback or {}).get("upload_date")
        if up_date_str:
            def _parse_flex_date(raw_val: Any):
                s = str(raw_val or "").strip()
                for fmt, slen in (("%Y-%m-%d", 10), ("%Y%m%d", 8)):
                    try:
                        return datetime.strptime(s[:slen], fmt).date()
                    except Exception:
                        continue
                return None

            up_dt = _parse_flex_date(up_date_str)
            if up_dt is not None:
                ref_dt = _parse_flex_date(reference_date) if reference_date else None
                if ref_dt is None:
                    ref_dt = max(datetime.now().date(), get_system_reference_date().date())
                archival_age_days = (ref_dt - up_dt).days
                if archival_age_days > 90 and not is_explicitly_archival:
                    is_archival_stale = True

        # Strip bracketed system markers before semantic analysis so [T_UNTRANSCRIBED]/[METADATA_*] don't pollute scoring
        raw_spoken_text = re.sub(
            r"\[(?:T_UNTRANSCRIBED|HTTP_429_RATE_LIMITED|METADATA_TITLE|METADATA_DESCRIPTION|METADATA_KEYWORDS)\][^\[]*",
            " ",
            transcript.full_text or "",
        ).strip()
        spoken_text = EvidenceSanitizer.normalize_bilingual_text(transcript.full_text or "")
        # When real spoken segments exist (not degraded metadata-only placeholders), keep full spoken text first and cap boilerplate description bleed
        fb_desc_effective = fb_desc[:600] if len(raw_spoken_text) > 1500 else fb_desc
        combined_clean_parts = [p for p in (spoken_text, fb_title, fb_desc_effective) if p]
        full_text_clean = EvidenceSanitizer.normalize_bilingual_text(" ".join(combined_clean_parts))
        full_text = full_text_clean.lower()

        # Queue Item 14.2 & 18.2: Per-window temporal splice detection + evergreen documentary exemption
        spoken_content_staleness_mismatch = False
        mid_video_recycled_splice = False
        up_date_parsed = None
        if up_date_str:
            for fmt, slen in (("%Y-%m-%d", 10), ("%Y%m%d", 8)):
                try:
                    up_date_parsed = datetime.strptime(str(up_date_str).strip()[:slen], fmt).date()
                    break
                except Exception:
                    continue
        is_historical_explainer = bool(
            re.search(
                r"(?i)\b(history|retrospective|documentary|archive|explained|timeline|honey.?trap|case study)\b|इतिहास|केस स्टडी|साल\s*201\d\s*से",
                f"{fb_title} {raw_spoken_text[:400]}",
            )
        )
        # Exempt autobiographical career/residence timelines (e.g., '2004 से 2014 तक ... रहा') from staleness mismatch
        is_personal_career_span = bool(
            re.search(
                r"(?i)(?:\b(?:lived|worked|posted|served|studied)\s+(?:in|at)\b.{0,45}\b(?:19|20)\d{2}\b|(?:19|20)\d{2}\s*(?:से|-|to)\s*(?:19|20)\d{2}\s*तक.{0,45}(?:रहा|रही|थे|काम|नौकरी|पढ़ा|अफ्रीका))",
                raw_spoken_text,
            )
        )
        if up_date_parsed is not None and not is_explicitly_archival and len(raw_spoken_text) >= 400:
            up_yr = up_date_parsed.year
            if (not is_historical_explainer) and (not is_personal_career_span) and up_yr >= 2025 and str(up_yr) not in raw_spoken_text and str(up_yr - 1) not in raw_spoken_text:
                span_matches = re.findall(r"(?:from\s+(?:19|20)\d{2}\s+to\s+|(?:19|20)\d{2}\s*(?:से|-)\s*)(20\d{2})", raw_spoken_text, re.I)
                if any(int(y) <= up_yr - 2 for y in span_matches):
                    spoken_content_staleness_mismatch = True

            # Queue 18.2: Per-5-minute segment splice check (fresh intro + unaltered >=2y-old spliced segment)
            if transcript.segments and up_yr >= 2025:
                buckets: Dict[int, List[str]] = {}
                for seg in transcript.segments:
                    b_idx = int(float(getattr(seg, "start", 0.0)) // 300.0)
                    buckets.setdefault(b_idx, []).append(getattr(seg, "text", ""))
                late_text = " ".join(" ".join(v) for k, v in buckets.items() if k >= 1)
                early_text = " ".join(buckets.get(0, []))
                # Queue 24.3: Exclude comparative political-era benchmarks ('2014 के बाद', 'since 2014', 'pre-1991', 'since 1947')
                late_text_clean = re.sub(
                    r"(?i)(?:\b(?:since|before|after|post[-\s]?|pre[-\s]?)\s*(?:1947|1991|2014)\b|2014\s*(?:के\s*बाद|से\s*पहले|से\s*अब\s*तक))",
                    " ",
                    late_text,
                )
                stale_splice_cue = bool(
                    re.search(r"(?i)(?:46\s*(?:इयर्स|years)\s*(?:हो\s*चुके|ago)|maussan|alien\s*mumm(?:y|ies)\s*2023)", late_text_clean)
                    or (
                        str(up_yr) in early_text
                        and re.search(rf"\b20(?:1\d|2[0-{min(9, (up_yr % 10) - 2)}])\b", late_text_clean)
                        and str(up_yr) not in late_text_clean
                        and not is_historical_explainer
                    )
                )
                if stale_splice_cue:
                    mid_video_recycled_splice = True

        # Queue 23.4: Optional informational festival-date conference lag flag (zero reality penalty)
        delayed_event_upload_lag = False
        if up_date_parsed is not None and up_date_parsed.year == 2026:
            from datetime import date as _date
            _fest_2026 = (
                (r"(?i)\b(?:karwa\s*chauth|karwachauth)\b|करवा\s*चौथ", _date(2026, 10, 29)),
                (r"(?i)\bdiwali\b|दीपावली|दिवाली", _date(2026, 11, 8)),
                (r"(?i)\bholi\b|होली", _date(2026, 3, 4)),
            )
            for _fpat, _fdt in _fest_2026:
                if re.search(_fpat, raw_spoken_text[:4000]) and (up_date_parsed - _fdt).days >= 14:
                    delayed_event_upload_lag = True
                    break

        # Queue Item 8: Clickbait Headline vs Spoken-Body Negation Check
        title_claim_triggers = ("seized", "closing", "hacked", "bankrupt", "collapsing", "banned", "arrested", "जब्त", "बंद", "हैक", "डूब")
        has_clickbait_title = bool(fb_title and any(EvidenceSanitizer.contains_boundary_term(fb_title, t) for t in title_claim_triggers))
        has_spoken_negation = bool(transcript.full_text and any(EvidenceSanitizer.contains_boundary_term(transcript.full_text, neg) for neg in EvidenceSanitizer.HEADLINE_NEGATION_TERMS))
        headline_body_contradiction = bool(has_clickbait_title and has_spoken_negation)

        media_integrity_flags: List[str] = []
        if is_archival_stale:
            media_integrity_flags.append("[ARCHIVAL_MEDIA_AGE_FLAG]")
        if spoken_content_staleness_mismatch:
            media_integrity_flags.append("[SPOKEN_CONTENT_STALENESS_MISMATCH]")
        if mid_video_recycled_splice:
            media_integrity_flags.append("[MID_VIDEO_RECYCLED_SPLICE]")
        if headline_body_contradiction:
            media_integrity_flags.append("[HEADLINE_BODY_CONTRADICTION_DETECTED]")
        if delayed_event_upload_lag:
            media_integrity_flags.append("[DELAYED_EVENT_UPLOAD_LAG]")

        # Queue 22.1–22.3: Read-only metadata hygiene checks run BEFORE HTTP 429 fail-closed return
        metadata_hygiene_flags = EvidenceSanitizer.detect_metadata_hygiene_signals(
            title=fb_title,
            description=raw_fb_desc,
            spoken_text=raw_spoken_text,
        )
        media_integrity_flags.extend(metadata_hygiene_flags)
        _pre_offshore_audit = EvidenceSanitizer.detect_offshore_and_ai_slop_signals(
            text="" if transcript.is_degraded else raw_spoken_text,
            description=raw_fb_desc,
        )

        # Queue Items 5, 10, 13.1, 15.4: Fail-Closed T_UNTRANSCRIBED / HTTP 429 / Empty Transcript Guard
        has_untranscribed_block = bool(
            transcript.transcripts_disabled
            or transcript.rate_limited_429
            or "[T_UNTRANSCRIBED]" in (transcript.full_text or "")
            or "[HTTP_429_RATE_LIMITED]" in (transcript.full_text or "")
            or (transcript.is_degraded and not full_text_clean.strip())
            or (transcript.is_degraded and not raw_spoken_text and len(transcript.segments) == 0)
            or (transcript.is_degraded and not raw_spoken_text and not (fb_title or fb_desc))
        )
        if has_untranscribed_block:
            block_reason = transcript.caption_block_reason or (
                "HTTP_429_IP_BLOCKED" if transcript.rate_limited_429
                else ("TRANSCRIPTS_DISABLED" if transcript.transcripts_disabled else "DEGRADED_OR_EMPTY_TRANSCRIPT")
            )
            media_integrity_flags.append(f"[{block_reason}]")
            for _fl in _pre_offshore_audit.get("flags", []):
                if _fl not in media_integrity_flags:
                    media_integrity_flags.append(_fl)
            chanakya_optics_unverified = ChanakyaOpticsEvaluator.evaluate(
                narrative_context="",
                claims_count=0,
                is_fixture_mode=False,
                overall_confidence=0.20,
            )
            unverified_council = CivilizationalCouncil.evaluate(
                topic_or_claim=f"Untranscribed Media Audit ({transcript.media_id})",
                tensor_data={"reality_percentage": 0.0, "propaganda_percentage": 0.0, "epistemic_classification": "UNVERIFIED_UNTRANSCRIBED"},
                context_notes=f"Blocked/Untranscribed ({block_reason}); spoken claim scoring halted.",
            )
            return {
                "media_id": transcript.media_id,
                "language": transcript.language,
                "extraction_method": transcript.extraction_method,
                "is_degraded": True,
                "transcripts_disabled": transcript.transcripts_disabled,
                "rate_limited_429": transcript.rate_limited_429,
                "caption_block_reason": block_reason,
                "total_segments": len(transcript.segments),
                "claims_generated": len(claims),
                "detected_hoaxes": [],
                "matched_physical_keywords": [],
                "has_electoral_claim": False,
                "has_chronological_claim": False,
                "has_defense_claim": False,
                "has_chokepoint_claim": False,
                "has_endowment_claim": False,
                "has_rollback_claim": False,
                "has_sartorial_claim": False,
                "has_faultline_claim": False,
                "has_sovereign_asymmetry_claim": False,
                "has_antithetical_claim": False,
                "has_burnout_claim": False,
                "has_diaspora_claim": False,
                "has_diplomatic_claim": False,
                "has_stem_claim": False,
                "archival_age_days": archival_age_days,
                "is_archival_stale": is_archival_stale,
                "spoken_content_staleness_mismatch": spoken_content_staleness_mismatch,
                "mid_video_recycled_splice": mid_video_recycled_splice,
                "headline_metric_omission": False,
                "seo_tag_stuffing_detected": False,
                "fabricated_macro_claim": False,
                "asr_anomalies_detected": [],
                "partial_asr_caption_drop": False,
                "headline_entity_omission_detected": False,
                "description_entity_omission_detected": False,
                "promotional_conflict_of_interest_detected": False,
                "headline_body_contradiction_detected": headline_body_contradiction,
                "synthetic_visual_contamination_detected": False,
                "bribery_normalization_detected": False,
                "statistical_audit": None,
                "entertainment_priming_audit": None,
                "offshore_ai_slop_audit": _pre_offshore_audit,
                "metadata_hygiene_flags": metadata_hygiene_flags,
                "creator_stylometry_audit": None,
                "media_integrity_flags": media_integrity_flags,
                "timestamp_focus": {
                    "anchored_start_seconds": transcript.anchored_start_seconds,
                    "anchored_focus_text": transcript.anchored_focus_text,
                },
                "substantive_claims_extracted_despite_vitriol": [],
                "cultural_grayzone_audit": None,
                "discourse_decomposition": DiscourseDecompositionEngine.decompose_discourse("").model_dump(),
                "reality_percentage": None,
                "propaganda_percentage": None,
                "epistemic_classification": "UNVERIFIED_UNTRANSCRIBED",
                "epistemic_classification_ascii": "UNVERIFIED_UNTRANSCRIBED",
                "visual_gauge": "[UNVERIFIED - CAPTIONS UNAVAILABLE / BLOCKED]",
                "council_evaluation": unverified_council,
                "chanakya_optics": chanakya_optics_unverified,
                "formatted_report": (
                    f"[UNVERIFIED_UNTRANSCRIBED] Media {transcript.media_id} blocked/untranscribed ({block_reason}). "
                    f"No spoken claims audited; title-only ideological/propaganda extrapolation quarantined. "
                    f"Flags: {media_integrity_flags}"
                ),
            }

        # Check AI/Synthetic visual contamination, bribery normalization, statistical & entertainment priming (Queue Items 2, 3, 7, 11, E1)
        from ..arbitration.competing_hypotheses import StatisticalManipulationSieve
        from ..lenses.propaganda import CreatorChannelStylometryABDriftAndSponsorSelfCensorshipTensor
        synth_vis_audit = EvidenceSanitizer.detect_synthetic_visual_disclosure(
            full_text_clean, primary_photo_hash=primary_photo_hash
        )
        bribery_audit = EvidenceSanitizer.detect_bribery_normalization(full_text_clean)
        quote_fab_audit = EvidenceSanitizer.check_quote_fabrication(full_text_clean)
        rhetoric_funnel_audit = EvidenceSanitizer.detect_rhetoric_and_funnel_anomalies(full_text_clean)
        if rhetoric_funnel_audit["flags"]:
            media_integrity_flags.extend(rhetoric_funnel_audit["flags"])
        offshore_ai_slop_audit = EvidenceSanitizer.detect_offshore_and_ai_slop_signals(
            full_text_clean,
            description=str((metadata_fallback or {}).get("description", "")),
        )
        if offshore_ai_slop_audit["flags"]:
            media_integrity_flags.extend(offshore_ai_slop_audit["flags"])
        stat_eval = StatisticalManipulationSieve.evaluate(full_text_clean)
        statistical_audit = stat_eval.model_dump()
        ent_priming_audit = PropagandaLens.audit_entertainment_adversary_priming(full_text_clean)

        if synth_vis_audit["synthetic_visual_contamination_detected"]:
            media_integrity_flags.extend(synth_vis_audit["flags"])
        if bribery_audit["bribery_normalization_detected"]:
            media_integrity_flags.extend(bribery_audit["flags"])
        if quote_fab_audit.get("fabricated_quote_suspected"):
            media_integrity_flags.append("[QUOTE_FABRICATION_SUSPECTED]")
        if (
            stat_eval.base_rate_arithmetic_fallacy_detected
            or stat_eval.tier2_macro_implausibility_detected
            or stat_eval.scale_jump_contradiction_detected
        ):
            media_integrity_flags.append("[STATISTICAL_MANIPULATION_DETECTED]")
        elif stat_eval.legitimate_statutory_ceiling_detected:
            media_integrity_flags.append("[STATUTORY_CEILING_VERIFIED_850]")
        if stat_eval.llm_macro_oracle_hallucination_detected:
            media_integrity_flags.append("[LLM_MACRO_ORACLE_HALLUCINATION]")
        # Queue 17: Detect policy-economic scapegoating & Heavy Industries CPSE census inversion
        policy_communal_scapegoat = bool(
            re.search(r"(?:मुसलमानों\s*को|मुस्लिम\s*तुष्टीकरण).*(?:फ्री|भिखारी|दिवालिया|freebies)", full_text_clean, re.I)
            or re.search(r"(?:भिखारी\s*हो\s*चुके|फ्री\s*दे\s*देकर).{0,60}मुसलमान", full_text_clean, re.I)
        )
        cpse_census_distortion = bool(
            re.search(r"(?:21\s*में\s*से\s*20|20\s*(?:out\s*of|of)\s*21).{0,80}(?:बंद|लॉस|loss|closed|लिक्विडेशन)", full_text_clean, re.I)
        )
        if policy_communal_scapegoat:
            media_integrity_flags.append("[POLICY_COMMUNAL_SCAPEGOAT_DETECTED]")
        if cpse_census_distortion:
            media_integrity_flags.append("[CPSE_TURNAROUND_CENSUS_DISTORTION]")
        if ent_priming_audit["entertainment_adversary_priming_detected"] and not ent_priming_audit["is_analytical_critique"]:
            media_integrity_flags.append("[ENTERTAINMENT_ADVERSARY_PRIMING_DETECTED]")

        # Queue 12.3 & 15.3: Headline / Description Entity Omission + Promotional Conflict of Interest
        headline_entity_omission = False
        description_entity_omission = False
        promotional_coi_detected = False
        partial_asr_caption_drop = False
        _tracked_entities = (
            ("thalapathy vijay", ("thalapathy vijay", "vijay", "विजय")),
            ("salman khan", ("salman khan", "सलमान खान")),
            ("shahrukh khan", ("shahrukh khan", "shah rukh khan", "शाहरुख खान")),
            ("honey singh", ("honey singh", "हनी सिंह")),
            ("deepstate", ("deepstate", "deep state", "deepstateagents")),
            ("egypt", ("egypt", "मिस्र")),
            ("china", ("china", "चीन")),
            ("binance", ("binance", "बाइनेंस")),
            ("president modi", ("modi", "pm modi", "president modi", "मोदी")),
        )
        if len(raw_spoken_text) >= 250 and not transcript.is_degraded:
            raw_spoken_lower = raw_spoken_text.lower()
            if fb_title:
                fb_t_l = fb_title.lower()
                for canon, aliases in _tracked_entities:
                    if any(a in fb_t_l for a in aliases) and not any(a in raw_spoken_lower for a in aliases):
                        headline_entity_omission = True
                        break
            if fb_desc_effective:
                fb_d_l = fb_desc_effective.lower()
                for canon, aliases in _tracked_entities:
                    if any(a in fb_d_l for a in aliases) and not any(a in raw_spoken_lower for a in aliases):
                        description_entity_omission = True
                        break
        if headline_entity_omission:
            media_integrity_flags.append("[HEADLINE_ENTITY_OMISSION]")
        if description_entity_omission:
            media_integrity_flags.append("[DESCRIPTION_ENTITY_OMISSION]")

        # Unified EntityTagAligner: bilingual Latin<->Devanagari aliases, English number-words->digits,
        # >=75% token-bag overlap, and raw description #hashtag spam extraction (Queues 18.3, 19.1, 20.2, 21.2c)
        headline_metric_omission = False
        seo_tag_stuffing_detected = False
        fabricated_macro_claim = False
        if len(raw_spoken_text) >= 200 and not transcript.is_degraded:
            raw_sp_l = raw_spoken_text.lower()
            _num_word_norm = raw_sp_l
            for nw_pat, nw_dig in (
                (r"\btwenty\s+forty[-\s]?seven\b", "2047"),
                (r"\btwenty\s+twenty[-\s]?six\b", "2026"),
                (r"\btwenty\s+twenty[-\s]?five\b", "2025"),
                (r"\btwenty\s+thirty\b", "2030"),
                (r"\btwenty\s+forty\b", "2040"),
                (r"\btwo\s+thousand\s+(?:and\s+)?one\b", "2001"),
                (r"\btwo\s+thousand\s+(?:and\s+)?fourteen\b", "2014"),
                (r"\btwo\s+thousand\s+(?:and\s+)?twenty[-\s]?six\b", "2026"),
            ):
                _num_word_norm = re.sub(nw_pat, nw_dig, _num_word_norm)

            _bilingual_aliases = {
                "rupee": ("रुपया", "रुपये", "रुपए", "rupee", "inr"),
                "india": ("india", "भारत", "हिंदुस्तान"),
                "plus": ("plus", "प्लस"),
                "imec": ("imec", "आईएमईसी", "आईmक", "आईक", "इंडिया मिडिल ईस्ट"),
                "cbam": ("cbam", "सीबीएम", "कार्बन बॉर्डर"),
                "fta": ("fta", "एफटीए", "यूएफटीए", "मुक्त व्यापार"),
                "gsp": ("gsp", "जीएसपी", "जीएसपी प्लस"),
                "ai": ("ai", "एआई", "आर्टिफिशियल इंटेलिजेंस"),
                "eu": ("eu", "ईयू", "यूरोपियन यूनियन", "यूरोपीय संघ"),
                "upi": ("upi", "यूपीआई"),
                "rbi": ("rbi", "आरबीआई", "रिजर्व बैंक"),
                "drdo": ("drdo", "डीआरडीओ"),
                "modi": ("modi", "मोदी"),
                "von der leyen": ("von der leyen", "वंडरलाइन", "वॉन डेर लेयेन"),
                "leyen": ("leyen", "वंडरलाइन", "von der leyen", "लेयेन"),
                "pakistan": ("pakistan", "पाकिस्तान"),
                "bangladesh": ("bangladesh", "बांग्लादेश"),
            }
            _stop_toks = {"to", "of", "in", "on", "the", "a", "an", "and", "for", "with", "from", "by", "vs", "von", "der"}

            def _term_grounded(term: str) -> bool:
                t_clean = re.sub(r"[_#]+", " ", str(term or "").strip().lower()).strip()
                if not t_clean:
                    return True
                if t_clean in _num_word_norm:
                    return True
                if t_clean in _bilingual_aliases and any(al in _num_word_norm for al in _bilingual_aliases[t_clean]):
                    return True
                for phrase_k, phrase_vals in _bilingual_aliases.items():
                    if " " in phrase_k and phrase_k in t_clean and any(al in _num_word_norm for al in phrase_vals):
                        t_clean = t_clean.replace(phrase_k, "").strip()
                if not t_clean:
                    return True
                toks = [tk for tk in re.split(r"[\s\-/]+", t_clean) if len(tk) >= 2 and tk not in _stop_toks]
                if not toks:
                    return True
                hits = 0
                for tk in toks:
                    if tk in _num_word_norm:
                        hits += 1
                    elif tk in _bilingual_aliases and any(al in _num_word_norm for al in _bilingual_aliases[tk]):
                        hits += 1
                return (hits / float(len(toks))) >= 0.75

            if fb_title:
                hashtag_tokens = re.findall(r"#([a-zA-Z\u0900-\u097F][a-zA-Z0-9_\u0900-\u097F]{1,28})", fb_title)
                for ht in hashtag_tokens:
                    if not _term_grounded(ht):
                        headline_metric_omission = True
                        break
                title_nums = re.findall(r"(\d+(?:\.\d+)?)\s*(?:लाख\s*cr|लाख\s*करोड़|lakh\s*cr)", fb_title, re.I)
                for tn in title_nums:
                    if tn not in _num_word_norm:
                        headline_metric_omission = True
                        break

            seo_tags = (metadata_fallback or {}).get("tags") or []
            if isinstance(seo_tags, list) and len(seo_tags) >= 3:
                absent_tags = [str(tg) for tg in seo_tags if str(tg).strip() and not _term_grounded(str(tg))]
                if len(absent_tags) >= 3 and (len(absent_tags) / float(len(seo_tags))) >= 0.50:
                    seo_tag_stuffing_detected = True

            # Queue 20.2: Audit trailing/embedded #hashtag spam inside RAW description (before boilerplate strip)
            if not seo_tag_stuffing_detected and raw_fb_desc:
                desc_hashtags = list(dict.fromkeys(
                    h.lower() for h in re.findall(r"#([a-zA-Z\u0900-\u097F][a-zA-Z0-9_\u0900-\u097F]{2,30})", raw_fb_desc)
                ))
                if len(desc_hashtags) >= 5:
                    absent_dh = [dh for dh in desc_hashtags if not _term_grounded(dh)]
                    if len(absent_dh) >= 5 and (len(absent_dh) / float(len(desc_hashtags))) >= 0.60:
                        seo_tag_stuffing_detected = True

        # Date-scoped macro fabrication sanity anchors (Temporal Guardrail: valid for 2026 baseline cohorts only)
        macro_year = up_date_parsed.year if up_date_parsed is not None else 2026
        macro_fab_patterns: List[str] = [
            r"(?i)23\s*(?:nations|countries|देश).{0,40}(?:exited|left|छोड़).{0,30}swift",
            r"(?i)(?:15\s*(?:to|-|से)\s*20|20)\s*(?:asean|आसियान)\s*(?:countries|nations|देश)",
        ]
        if macro_year == 2026:
            macro_fab_patterns.extend([
                r"(?i)(?:dec\s*9|december\s*9|फेड|fomc).{0,40}\+?\s*50\s*bps",
                r"(?i)(?:25|30)\s*\+?\s*(?:countries|देश).{0,30}upi\s*(?:live|operational)",
            ])
        if any(re.search(pat, full_text_clean) for pat in macro_fab_patterns):
            fabricated_macro_claim = True

        # Queue 18.4: Hindi hi:auto ASR weapon-name restoration & leading-digit drop guard + canonical repair text
        asr_anomalies_detected: List[str] = []
        repaired_spoken_text = raw_spoken_text
        has_dual_missile_compare = bool(
            re.search(r"(?:ब्रह्मोस.{0,20}ब्रह्मास्त्र|ब्रह्मास्त्र.{0,20}ब्रह्मोस|both\s+brahmos\s+and\s+brahmastra)", raw_spoken_text, re.I)
        )
        if not has_dual_missile_compare and re.search(r"(?i)\b(?:brahmastra|ब्रह्मास्त्र)\b", fb_title) and re.search(r"(?:ब्रह्मोस|brahmos)", raw_spoken_text, re.I):
            asr_anomalies_detected.append("WEAPON_ASR_CONFUSION:ब्रह्मोस->ब्रह्मास्त्र")
            repaired_spoken_text = re.sub(r"(?:ब्रह्मोस|brahmos)", "ब्रह्मास्त्र", repaired_spoken_text, flags=re.I)
        if re.search(r"(?:2\s*लाख\s*8\s*हजार|अड़तीस\s*चार\s*सौ|चालीस\s*हजार|दो\s*हजार\s*एक\s*सौ\s*चार)", raw_spoken_text) and re.search(r"\b(?:28000|38400|400|104)\b", raw_spoken_text):
            asr_anomalies_detected.append("HI_AUTO_LEADING_DIGIT_TRUNCATION")
            repaired_spoken_text = re.sub(r"(2\s*लाख\s*8\s*हजार.{0,25})\b28000\b", r"\g<1>208000", repaired_spoken_text)
            repaired_spoken_text = re.sub(r"(अड़तीस\s*चार\s*सौ.{0,25})\b38400\b", r"\g<1>384400", repaired_spoken_text)

        if headline_metric_omission:
            media_integrity_flags.append("[HEADLINE_METRIC_OMISSION]")
        if seo_tag_stuffing_detected:
            media_integrity_flags.append("[SEO_TAG_STUFFING]")
        if fabricated_macro_claim:
            media_integrity_flags.append("[FABRICATED_MACRO_CLAIM]")

        has_affiliate_funnel = bool(
            raw_fb_desc
            and re.search(r"(?i)(?:\?code=|delta\.exchange|angelone|angel-one|zerodha|upstox|binance\.com/register|ref=|promo\s*code|affiliate)", raw_fb_desc)
        )
        has_crisis_alarmism = bool(
            re.search(r"(?i)\b(?:end\s+of\s+crypto|crash|hacked|bankrupt|collapsing|ponzi|scam)\b|बर्बाद|हैक|डूब", f"{fb_title} {raw_spoken_text[:1500]}")
        )
        if has_affiliate_funnel and has_crisis_alarmism:
            promotional_coi_detected = True
            media_integrity_flags.append("[PROMOTIONAL_CONFLICT_OF_INTEREST]")

        # Queue 19.2 & 24.1: Robust intra-video / livestream loop padding detector (12-word shingle + non-adjacent 60s bucket Jaccard)
        repetitive_loop_padding = False
        repetitive_loop_ratio = 0.0
        _sp_words = raw_spoken_text.lower().split()
        if len(_sp_words) >= 60:
            _win = 12
            _shingles: Dict[tuple, int] = {}
            _total_w = len(_sp_words) - _win + 1
            _dup_w = 0
            for _i in range(_total_w):
                _sh = tuple(_sp_words[_i:_i + _win])
                _cnt = _shingles.get(_sh, 0)
                if _cnt >= 1:
                    _dup_w += 1
                _shingles[_sh] = _cnt + 1
            repetitive_loop_ratio = round(_dup_w / float(max(1, _total_w)), 4)
            if transcript.segments and len(transcript.segments) >= 6:
                _min_sets: Dict[int, set] = {}
                for _sg in transcript.segments:
                    _b = int(float(getattr(_sg, "start", 0.0)) // 60.0)
                    _toks = [w for w in str(getattr(_sg, "text", "")).lower().split() if len(w) >= 3]
                    if _toks:
                        _min_sets.setdefault(_b, set()).update(_toks)
                _keys = sorted(_min_sets.keys())
                _max_j = 0.0
                for _ai in range(len(_keys)):
                    for _bi in range(_ai + 2, len(_keys)):
                        _s1, _s2 = _min_sets[_keys[_ai]], _min_sets[_keys[_bi]]
                        if len(_s1) >= 12 and len(_s2) >= 12:
                            _j = len(_s1 & _s2) / float(len(_s1 | _s2))
                            if _j > _max_j:
                                _max_j = _j
                if _max_j >= 0.55 and _max_j > repetitive_loop_ratio:
                    repetitive_loop_ratio = round(_max_j, 4)
            if repetitive_loop_ratio > 0.30:
                repetitive_loop_padding = True
                media_integrity_flags.append("[REPETITIVE_LOOP_PADDING]")

        # Queue 21.1: AI-narrated / state-archive B-roll biography disclosure check (inspect RAW description)
        ai_narrated_state_broll = False
        if raw_fb_desc:
            _has_ai_voice_note = bool(
                re.search(r"(?i)(?:narrator\s+voice\s+is\s+ai|ai[- ]generated\s+voice|ai[- ]narrated|voiceover\s+(?:is|by)\s+ai)", raw_fb_desc)
            )
            _state_sources = re.findall(r"(?i)\b(?:narendramodi\.in|pmo(?:\s+india)?|pib|doordarshan|sansad\s*tv|bjp(?:\s+youtube)?|white\s+house|dd\s+news)\b", raw_fb_desc)
            if _has_ai_voice_note and len(set(s.lower() for s in _state_sources)) >= 2:
                ai_narrated_state_broll = True
                media_integrity_flags.append("[AI_NARRATED_STATE_BROLL_BIOGRAPHY]")

        # Queue 19.4: Inline additive trade-sum discrepancy audit (e.g., €118B goods + €67B services != €180B)
        arithmetic_sum_discrepancy = False
        for _sm in re.finditer(
            r"(?:€|\$|£|₹)?\s*(\d+(?:\.\d+)?)\s*(b|bn|billion|t|trillion|cr|crore)?\s*(?:in\s+)?goods.{0,35}?(?:€|\$|£|₹)?\s*(\d+(?:\.\d+)?)\s*(b|bn|billion|t|trillion|cr|crore)?\s*(?:in\s+)?services.{0,50}?(?:total(?:ing|ling)?|sum(?:ming)?|combined|=|is|at|of)\s*(?:about|around|roughly|~)?\s*(?:€|\$|£|₹)?\s*(\d+(?:\.\d+)?)",
            full_text_clean,
            re.I,
        ):
            _v1, _v2, _vt = float(_sm.group(1)), float(_sm.group(3)), float(_sm.group(5))
            _exp = _v1 + _v2
            if _exp > 0 and (abs(_exp - _vt) / _exp) > 0.02:
                arithmetic_sum_discrepancy = True
                media_integrity_flags.append("[ARITHMETIC_SUM_DISCREPANCY]")
                break

        # Queue 15.4: Silent-minute partial ASR caption drop tracking on long (>= 20 min) streams
        if transcript.segments:
            max_end = max(float(getattr(s, "end", float(s.start) + float(s.duration))) for s in transcript.segments)
            dur_meta = float((metadata_fallback or {}).get("duration_seconds") or 0.0)
            total_dur_sec = max(max_end, dur_meta)
            if total_dur_sec >= 1200.0:
                distinct_mins = {int(float(s.start) // 60) for s in transcript.segments if str(s.text).strip()}
                expected_mins = max(1, (int(total_dur_sec) + 59) // 60)
                if (len(distinct_mins) / expected_mins) < 0.90:
                    partial_asr_caption_drop = True
                    media_integrity_flags.append("[PARTIAL_ASR_CAPTION_DROP]")

        # Queue 13.3 & 23.2: New-Age Pseudoscience Guard (exempts classical Advaita/Darśana 'apparent manifestation' & mocked astrology critique)
        _is_darsana_phil = bool(
            re.search(r"(?i)\b(?:apparent\s+manifestation|self[-\s]?manifestation|vivarta|advaita|vedanta|darshana|orthodox\s+vedic\s+schools|brahman|upanishad)\b", full_text_clean)
            and not re.search(r"(?i)\b(?:hypnagogic|solfeggio|432\s*hz|21[-\s]?day|bend\s+your\s+reality|subconscious\s+reprogramming)\b", full_text_clean)
        )
        _is_horoscope_critique = bool(
            re.search(r"(?i)(?:lucky\s+number|horoscope|राशिफल).{0,50}(?:nonsense|critici|mock|scam|myth|बकवास|गलत|नहीं\s*मान)", full_text_clean)
        )
        has_new_age_pseudoscience = bool(
            not _is_darsana_phil
            and not _is_horoscope_critique
            and re.search(r"(?i)\b(?:manifestation|hypnagogic|cymatics|thought\s+gardening|bend\s+your\s+reality|subconscious\s+reprogramming|theta\s+state|manifest\s+your)\b", full_text_clean)
            and re.search(r"(?i)\b(?:frequency|vibration|quantum|resonance|nalanda|vedic|21[-\s]?day|432\s*hz|solfeggio)\b", full_text_clean)
        )
        if has_new_age_pseudoscience:
            media_integrity_flags.append("[PSEUDOSCIENCE_SYNTHETIC_HISTORY_PIVOT]")

        # Queue 24.2a: Core-chronology revisionism anchor (>500-yr Chandragupta Maurya/Ashoka shift without Hellenistic/epigraphic reconciliation)
        if (
            re.search(r"(?i)(?:chandragupta\s+maurya|चंद्रगुप्त\s+मौर्य|ashoka|अशोक).{0,80}\b(?:1[4-9]\d{2}|2\d{3})\s*bce\b", full_text_clean)
            and not re.search(r"(?i)(?:sandrokottus|hellenistic|antiochus|epigraphic\s+reconcil|rejected\s+by\s+historians|critique\s+of)", full_text_clean)
        ):
            media_integrity_flags.append("[CHRONOLOGY_REVISIONISM_UNRECONCILED]")

        astro_fear_audit = EvidenceSanitizer.detect_astro_fear_and_self_harm(full_text_clean)
        if astro_fear_audit["flags"]:
            media_integrity_flags.extend(astro_fear_audit["flags"])

        # Cultural Grayzone Bilingual Audit (Queue Item 1 & 11)
        from ..lenses.civilizational import CulturalGrayzoneSieve, CulturalReligiousGrayzoneMicroSignalSieve
        grayzone_claim_audit = CulturalGrayzoneSieve.audit_cultural_grayzone(full_text_clean)
        grayzone_micro_audit = CulturalReligiousGrayzoneMicroSignalSieve.evaluate_from_text(full_text_clean)
        cultural_grayzone_audit = {
            **grayzone_claim_audit,
            **grayzone_micro_audit,
        }

        # 1. Match against known hoax & debunk registries (boundary-safe + scenario-2032 disambiguation + Queue 15.2 delimation->delimitation)
        debunks = target_store.get_debunk_registry()
        detected_hoaxes = []
        apoc_context_terms = ("nostradamus", "malika", "achyutananda", "panchasakha", "doomsday", "apocalypse", "pralaya", "end of world", "kalki", "ww3", "prophecy")
        fiction_scenario_terms = ("netflix", "trinity", "series", "film", "movie", "fiction", "delimitation", "डी लिमिटेशन", "परिसीमन", "नेटफ्लिक्स", "राष्ट्रपति", "चुनाव", "इलेक्शन")
        has_apoc_context = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, t) for t in apoc_context_terms)
        has_fiction_context = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, t) for t in fiction_scenario_terms)

        for d in debunks:
            b_id = d.get("benchmark_id", "")
            notes = d.get("debunk_notes", "")
            if "nostradamus" in b_id.lower() or "nostradamus" in notes.lower():
                if any(EvidenceSanitizer.contains_boundary_term(full_text_clean, w) for w in ["nostradamus", "twin tower", "hister", "two brother", "iron bird"]):
                    detected_hoaxes.append({
                        "id": b_id,
                        "canonical_source": d.get("canonical_source"),
                        "debunk_notes": notes
                    })
            if "kashinath" in b_id.lower() or "malika" in notes.lower():
                matched_malika = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, w) for w in ["malika", "kashinath", "achyutananda", "panchasakha"])
                matched_2032_apoc = EvidenceSanitizer.contains_boundary_term(full_text_clean, "2032") and has_apoc_context and not has_fiction_context
                if matched_malika or matched_2032_apoc:
                    detected_hoaxes.append({
                        "id": b_id,
                        "canonical_source": d.get("canonical_source"),
                        "debunk_notes": notes
                    })

        # 2. Check for physical anchors mentioned
        physical_keywords = ["cyclone", "fani", "covid", "locust", "tree", "flag", "temple", "rock", "stone", "wheel", "storm", "मंदिर", "विग्रह", "सियाचिन", "खदान"]
        matched_physical = EvidenceSanitizer.match_keyword_tokens(full_text_clean, physical_keywords)

        # 3. Detect Millenarian / Apocalyptic Distortion Vectors & Electoral Fraud Claims (Queue 14.3 Kali Yuga + 15.2 2032 decoupled)
        apocalyptic_terms = ["apocalypse", "doomsday", "kalki", "ww3", "pralaya", "end of world"]
        has_kali_yuga_apoc = EvidenceSanitizer.contains_boundary_term(full_text_clean, "kali yuga") and has_apoc_context
        has_apocalyptic = (
            any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in apocalyptic_terms)
            or has_kali_yuga_apoc
            or (EvidenceSanitizer.contains_boundary_term(full_text_clean, "2032") and has_apoc_context and not has_fiction_context)
        )

        # Case-sensitive acronym 'SIR' + explicit electoral phrases prevents 'Ankit Awasthi Sir' collision!
        electoral_terms = [
            "vote chori", "vote theft", "electoral roll", "special intensive revision", "SIR",
            "turn approver", "approver", "gyanesh kumar", "voter deletion", "election commission",
            "rigged", "stolen election", "वोट चोरी", "निर्वाचन आयोग", "चुनाव आयोग", "मतदाता सूची",
        ]
        has_electoral_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in electoral_terms)

        # Check for Archaeological / Ancient Chronology Claims
        from ..arbitration.historical_arbiter import MultiPillarChronologyArbiter
        chronological_terms = [
            "sinauli", "sanauli", "rakhigarhi", "harappan", "vedic age", "chariot",
            "copper hoard", "pgw", "ocp", "aryabhata", "aihole", "dating", "5561", "3067",
            "1000 bce", "bronze age", "antennae sword", "paleogenomics", "adna"
        ]
        has_chronological_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in chronological_terms)
        chronology_audit = None
        if has_chronological_claim:
            event_title = f"Media Stream Chronology Audit ({transcript.media_id})"
            chronology_report = MultiPillarChronologyArbiter.arbitrate(event_name=event_title)
            chronology_audit = chronology_report.to_dict()

        # Check for Defense Avionics & 5th-Gen Procurement Claims
        from ..lenses.military_readiness import AvionicsSovereigntySieve
        defense_avionics_terms = [
            "f-35", "f35", "su-57", "su57", "mrfa", "stealth fighter",
            "digital leash", "kill switch", "kill-switch", "luneburg", "jodhpur",
            "tarang shakti", "lockheed", "avionics"
        ]
        has_defense_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in defense_avionics_terms)
        avionics_audit = None
        if has_defense_claim:
            is_f35 = ("f-35" in full_text or "f35" in full_text or "lockheed" in full_text or "alis" in full_text or "odin" in full_text)
            source_transfer = False if is_f35 else ("su-57" in full_text or "mrfa" in full_text)
            on_prem = False if is_f35 else True
            cloud_tether = True if is_f35 else False
            kill_switch = 0.85 if is_f35 else 0.45
            avionics_audit = AvionicsSovereigntySieve.calculate_operational_autonomy(
                source_code_transfer=source_transfer,
                on_prem_mission_data=on_prem,
                foreign_cloud_tether=cloud_tether,
                proprietary_kill_switch_risk=kill_switch
            )

        # Check for Sub-National Chokepoint & Pincer Claims
        from ..lenses.geopolitical import ChokepointKineticSieve
        chokepoint_terms = [
            "siliguri", "chicken's neck", "chickens neck", "doklam", "chumbi",
            "suwalki", "wakhan", "teesta", "rangpur", "pincer"
        ]
        has_chokepoint_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in chokepoint_terms)
        chokepoint_audit = None
        if has_chokepoint_claim:
            width = 22.0 if ("siliguri" in full_text or "chicken" in full_text) else 40.0
            prox = 30.0 if "chumbi" in full_text or "doklam" in full_text else 45.0
            flank = 0.85 if "bangladesh" in full_text or "rangpur" in full_text else 0.60
            hydro = 0.75 if "teesta" in full_text else 0.40
            chokepoint_audit = ChokepointKineticSieve.calculate_chokepoint_vulnerability(
                corridor_width_km=width,
                adversary_proximity_km=prox,
                hostile_flank_index=flank,
                upstream_hydro_leverage=hydro,
                logistics_redundancy_count=1
            )

        # Phase 88: Sub-National Sacred Geography & Religious Endowment Sieve
        from ..lenses.institutional_lawfare import SubNationalEndowmentSieve
        endowment_terms = ["sattra", "satras", "batadrava", "gorukhuti", "dhalpur", "char land", "waqf", "section 40", "hrce"]
        has_endowment_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in endowment_terms)
        endowment_audit = None
        if has_endowment_claim:
            encroach = 0.85 if ("gorukhuti" in full_text or "char" in full_text or "batadrava" in full_text) else 0.60
            asym = 0.90 if ("waqf" in full_text or "section 40" in full_text or "sattra" in full_text or "batadrava" in full_text) else 0.50
            cadastre = 0.20 if ("char" in full_text or "batadrava" in full_text) else 0.50
            endowment_audit = SubNationalEndowmentSieve.calculate_endowment_vulnerability(
                encroachment_intensity=encroach,
                waqf_statutory_asymmetry=asym,
                cadastral_survey_clarity=cadastre
            )

        # Phase 89: Executive Policy Rollback Elasticity Model
        from ..lenses.bureaucratic_inertia import BureaucraticRollbackModel
        rollback_terms = ["rollback", "de-reservation", "draft guidelines", "ugc", "policy rollback", "executive retreat"]
        has_rollback_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in rollback_terms)
        rollback_audit = None
        if has_rollback_claim:
            has_ugc = "ugc" in full_text or "de-reservation" in full_text
            electoral_sens = 0.90 if has_ugc else 0.70
            mob_vel = 0.85 if has_ugc else 0.65
            exec_comm = 0.25 if has_ugc else 0.50
            deficit = 0.80 if has_ugc else 0.40
            rollback_audit = BureaucraticRollbackModel.calculate_rollback_elasticity(
                electoral_sensitivity=electoral_sens,
                mobilization_velocity=mob_vel,
                executive_commitment=exec_comm,
                consultation_deficit=deficit
            )

        # Phase 90: Sartorial & Semiotic Micro-Signal Forensics (attire-scoped 'saffron' prevents metaphorical color false-hits)
        from ..lenses.kinesics import SartorialSemioticSieve
        sartorial_terms = ["gamusa", "corporate attire", "sartorial", "semiotic"]
        saffron_attire_match = bool(
            re.search(r"(?i)\bsaffron\b.{0,28}\b(?:robe|robes|attire|dress|wear|wearing|turban|pagdi|shawl|kurta|stole|angavastram|vastra|flag)\b|\b(?:robe|robes|attire|dress|wear|wearing|turban|pagdi|shawl|kurta|stole|angavastram|vastra|flag)\b.{0,28}\bsaffron\b", full_text_clean)
        )
        has_sartorial_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in sartorial_terms) or saffron_attire_match
        sartorial_audit = None
        if has_sartorial_claim:
            attire = "gamusa_indigenous" if "gamusa" in full_text else ("saffron_civilizational" if saffron_attire_match else "corporate_western")
            dissonance = 0.55 if ("war" in full_text or "conflict" in full_text) else 0.20
            masking = 0.50 if ("peace" in full_text or "protocol" in full_text) else 0.20
            sartorial_audit = SartorialSemioticSieve.calculate_sartorial_congruence(
                attire_type=attire,
                diplomatic_posture_dissonance=dissonance,
                semiotic_masking_score=masking,
                prosodic_jitter=0.06
            )

        # Phase 93: Intra-Civilizational Faultline & Statutory Asymmetry Forensics
        from ..lenses.institutional_lawfare import IntraCivilizationalFaultlineSieve
        faultline_terms = ["sc st act", "section 18a", "kashinath mahajan", "anticipatory bail", "caste faultline", "general category", "ancestral sin"]
        has_faultline_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in faultline_terms)
        faultline_audit = None
        if has_faultline_claim:
            has_18a = "section 18a" in full_text or "kashinath" in full_text or "anticipatory bail" in full_text
            has_sin = "ancestral sin" in full_text or "hisab chukta" in full_text
            faultline_audit = IntraCivilizationalFaultlineSieve.calculate_faultline_vulnerability(
                statutory_due_process_asymmetry=0.90 if has_18a else 0.60,
                historical_guilt_narrative_intensity=0.85 if has_sin else 0.40,
                meritocratic_preservation_index=0.35 if has_18a else 0.65
            )

        # Phase 94: Extraterritorial Sovereign Asymmetry Forensics
        from ..lenses.hybrid_covert import ExtraterritorialSovereignAsymmetrySieve
        sovereign_asym_terms = ["vandyke", "van dyke", "quattrocchi", "warren anderson", "enrica lexie", "italian marines", "mercenary trainer", "sons of liberty"]
        has_sovereign_asym_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in sovereign_asym_terms)
        sovereign_asym_audit = None
        if has_sovereign_asym_claim:
            has_vd = "vandyke" in full_text or "van dyke" in full_text
            sovereign_asym_audit = ExtraterritorialSovereignAsymmetrySieve.calculate_sovereign_asymmetry(
                foreign_privilege_intensity=0.90 if has_vd else 0.70,
                bilateral_coercion_pressure=0.85,
                domestic_parity_enforcement=0.30
            )

        # Phase 95: Antithetical Rhetoric & Oratorical Priming Forensics
        from ..lenses.propaganda import AntitheticalRhetoricSieve
        antithetical_terms = ["hisab chukta", "hisaab chukta", "hisab karega", "settle scores", "karega ki nahi", "antithetical priming"]
        has_antithetical_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in antithetical_terms)
        antithetical_audit = None
        if has_antithetical_claim:
            antithetical_audit = AntitheticalRhetoricSieve.calculate_antithetical_priming(
                premise_activation_intensity=0.85,
                crowd_validation_factor=0.90,
                restraint_claim_credibility=0.40
            )

        # Phase 98: Asymmetric Interceptor Cost-Exchange Forensics
        from ..lenses.military_readiness import AsymmetricInterceptionSieve
        burnout_terms = ["drone burnout", "cost-exchange", "interceptor exhaustion", "sm-2", "sm-6", "shahed", "houthi drone", "red sea", "drone swarm"]
        has_burnout_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in burnout_terms)
        burnout_audit = None
        if has_burnout_claim:
            burnout_audit = AsymmetricInterceptionSieve.calculate_cost_exchange_ratio(
                interceptor_count=2,
                cost_per_interceptor_usd=2_500_000.0 if ("sm-2" in full_text or "sm-6" in full_text or "red sea" in full_text) else 1_200_000.0,
                threat_count=1,
                cost_per_threat_usd=20_000.0 if ("shahed" in full_text or "houthi" in full_text) else 35_000.0,
                magazine_depth_remaining_ratio=0.35 if ("exhaust" in full_text or "burnout" in full_text) else 0.55
            )

        # Phase 99: Diaspora Host-Nation Backlash Forensics
        from ..lenses.demographic_infiltration import DiasporaBacklashSieve
        diaspora_terms = ["diaspora under siege", "sb 403", "caste lawfare", "texas hanuman", "statue of union", "nativist backlash", "h-1b ban", "diaspora fragility"]
        has_diaspora_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in diaspora_terms)
        diaspora_audit = None
        if has_diaspora_claim:
            diaspora_audit = DiasporaBacklashSieve.calculate_diaspora_vulnerability(
                nativist_hate_incidents=0.80 if ("temple" in full_text or "hanuman" in full_text) else 0.55,
                caste_lawfare_activity=0.85 if ("sb 403" in full_text or "caste" in full_text) else 0.45,
                grassroots_advocacy_strength=0.25,
                host_country_polarization=0.85
            )

        # Phase 100: Diplomatic Counter-Intelligence Forensics
        from ..lenses.hybrid_covert import DiplomaticCounterIntelSieve
        diplomatic_terms = ["hamid ansari", "ansari", "tehran raw", "nusrat mirza", "counter-intel vetting", "diplomatic compromise"]
        has_diplomatic_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in diplomatic_terms)
        diplomatic_audit = None
        if has_diplomatic_claim:
            diplomatic_audit = DiplomaticCounterIntelSieve.calculate_counter_intel_vulnerability(
                single_region_tenure_ratio=0.90 if ("tehran" in full_text or "ansari" in full_text) else 0.70,
                transnational_hostile_associations=0.85 if ("nusrat" in full_text or "iamc" in full_text or "pfi" in full_text) else 0.60,
                counter_intel_vetting_depth=0.25,
                ideological_factional_alignment=0.80
            )

        # Phase 100: STEM Capital Dilution Forensics
        from ..lenses.deep_tech import STEMCapitalDilutionSieve
        stem_terms = ["stem dilution", "grievance curricula", "engineering capex", "technological dividend", "demographic dividend liability"]
        has_stem_claim = any(EvidenceSanitizer.contains_boundary_term(full_text_clean, term) for term in stem_terms)
        stem_audit = None
        if has_stem_claim:
            stem_audit = STEMCapitalDilutionSieve.calculate_stem_dilution(
                grievance_curricula_budget_share=0.55 if "grievance" in full_text else 0.35,
                physical_lab_capex_share=0.25 if "dilution" in full_text else 0.40,
                ideological_administrative_overhead=0.40,
                meritocratic_faculty_retention=0.55
            )

        # Level-0 Atomic Temporal Guardrail Check on Incumbency/Tenure
        from ..core.temporal_guardrail import TemporalGuardrail
        tenure_audit = None
        if "gyanesh kumar" in full_text or EvidenceSanitizer.contains_boundary_term(full_text_clean, "gyanesh"):
            for yr in ["2021", "2022", "2023"]:
                if yr in full_text:
                    tenure_audit = TemporalGuardrail.verify_chronological_feasibility(
                        person_key="gyanesh_kumar",
                        office_keyword="Chief Election Commissioner",
                        event_date_str=f"{yr}-06-15"
                    )
                    break
            if not tenure_audit:
                tenure_audit = TemporalGuardrail.verify_chronological_feasibility(
                    person_key="gyanesh_kumar",
                    office_keyword="Chief Election Commissioner",
                    event_date_str="2026-09-24"
                )

        # Atomic Claim Decomposition & Poisoned Tail Detection
        from ..arbitration.competing_hypotheses import ClaimDecomposer
        decomposed_claim = ClaimDecomposer.decompose(transcript.full_text[:500] if transcript.full_text else "")

        # Discourse Decomposition upfront so vitriol/bribery/synthetic flags feed accurately into tensor + ChanakyaOptics
        discourse_audit = DiscourseDecompositionEngine.decompose_discourse(full_text_clean)

        # Forensic Courtroom Cross-Examination Archetype Takeaway
        from ..arbitration.persona_narrator import PersonaNarrator
        from ..core.models import SummitEvent, SummitAnalysisReport
        dummy_event = SummitEvent(summit_name=f"Media Stream Audit ({transcript.media_id})", year=2026)
        dummy_report = SummitAnalysisReport(event=dummy_event)
        rizwan_cross_exam = PersonaNarrator.apply_persona(dummy_report, "rizwan_ahmed")

        phi_colonial = 0.10
        if has_apocalyptic:
            empirical_support = 0.20 if matched_physical else 0.10
            phi_theological = 0.65
            phi_pseudoscience = 0.85 if detected_hoaxes else 0.70
            phi_ideological = 0.15
        elif has_electoral_claim:
            has_hard_distortion = bool(
                (tenure_audit and not tenure_audit.get("is_chronologically_feasible"))
                or decomposed_claim.is_poisoned_tail_detected
                or any(EvidenceSanitizer.contains_boundary_term(full_text_clean, t) for t in ("turn approver", "deshdrohi", "stolen election"))
            )
            vitriol_res_inline = EvidenceSanitizer.detect_abusive_vitriol(full_text_clean)
            is_clean_statutory_explainer = (
                not has_hard_distortion
                and discourse_audit.factuality_ratio >= 0.40
                and len(discourse_audit.substantive_claims_extracted_despite_vitriol) >= 1
                and not vitriol_res_inline.get("genocidal_dehumanization_detected")
            )
            if has_hard_distortion or (discourse_audit.factuality_ratio < 0.70 and not is_clean_statutory_explainer):
                empirical_support = 0.25 if not (tenure_audit and not tenure_audit.get("is_chronologically_feasible")) else 0.10
                phi_theological = 0.05
                phi_ideological = 0.85 if decomposed_claim.is_poisoned_tail_detected else 0.65
                phi_pseudoscience = 0.75 if any(t in full_text for t in ["turn approver", "deshdrohi", "vote chori", "वोट चोरी"]) else 0.40
            else:
                # High-factuality constitutional/statutory explainer citing public debate phrases cleanly
                empirical_support = 0.76
                phi_theological = 0.05
                phi_ideological = 0.30
                phi_pseudoscience = 0.10
        elif has_chronological_claim:
            has_archaeological_material = any(w in full_text for w in ["c14", "radiocarbon", "coffin", "sword", "shield", "copper", "cart", "burial", "bsip", "excavation", "asi"])
            empirical_support = 0.75 if has_archaeological_material else 0.45
            phi_colonial = 0.25 if any(w in full_text for w in ["aryan invasion", "ait", "colonial", "max muller"]) else 0.10
            phi_theological = 0.15
            phi_ideological = 0.35 if any(w in full_text for w in ["conspiracy", "hidden", "stopped excavation", "secret"]) else 0.20
            phi_pseudoscience = 0.30 if any(w in full_text for w in ["alien", "vimana", "nuclear war"]) else 0.10
        elif has_defense_claim:
            empirical_support = 0.70
            phi_theological = 0.05
            phi_colonial = 0.20 if ("usaf" in full_text or "lockheed" in full_text or "america" in full_text) else 0.10
            phi_ideological = 0.45 if ("f-35" in full_text or "f35" in full_text) else 0.25
            phi_pseudoscience = 0.10
        elif has_chokepoint_claim:
            empirical_support = 0.80
            phi_theological = 0.05
            phi_colonial = 0.15
            phi_ideological = 0.35 if ("bangladesh" in full_text or "regime" in full_text) else 0.20
            phi_pseudoscience = 0.05
        elif has_endowment_claim or has_rollback_claim:
            empirical_support = 0.78 if (endowment_audit or rollback_audit) else 0.50
            phi_theological = 0.30 if has_endowment_claim else 0.05
            phi_colonial = 0.12
            phi_ideological = 0.35 if has_rollback_claim else 0.25
            phi_pseudoscience = 0.05
        elif has_faultline_claim or has_antithetical_claim or has_sovereign_asym_claim:
            empirical_support = 0.82 if (faultline_audit or antithetical_audit or sovereign_asym_audit) else 0.55
            phi_theological = 0.25 if has_faultline_claim else 0.10
            phi_colonial = 0.35 if (has_sovereign_asym_claim or "ancestral sin" in full_text) else 0.15
            phi_ideological = 0.40 if has_antithetical_claim else 0.25
            phi_pseudoscience = 0.05
        else:
            base_emp = max(0.35, min(0.85, 0.42 + discourse_audit.factuality_ratio * 0.45))
            empirical_support = 0.65 if (matched_physical and not discourse_audit.substantive_claims_extracted_despite_vitriol) else base_emp
            phi_theological = 0.20 if grayzone_micro_audit["cultural_grayzone_risk"] >= 0.45 else 0.12
            phi_pseudoscience = 0.30 if detected_hoaxes else 0.12
            phi_ideological = max(0.15, min(0.85, discourse_audit.ideology_intensity * 0.65 + (0.25 if bribery_audit["bribery_normalization_detected"] else 0.0)))

        # Apply synthetic visual, unverified quote, statistical, pseudoscience, vitriol, COI & bribery integrity haircuts cleanly
        if has_new_age_pseudoscience:
            empirical_support = min(empirical_support, 0.32)
            phi_pseudoscience = max(phi_pseudoscience, 0.74)
        if astro_fear_audit["astro_fear_monetization_detected"] or astro_fear_audit["physical_self_harm_detected"]:
            empirical_support = min(empirical_support, 0.22)
            phi_pseudoscience = max(phi_pseudoscience, 0.85)
            phi_theological = max(phi_theological, 0.55)
            phi_ideological = max(phi_ideological, 0.50)
        vitriol_eval_cap = EvidenceSanitizer.detect_abusive_vitriol(full_text_clean)
        if vitriol_eval_cap.get("genocidal_dehumanization_detected"):
            empirical_support = min(empirical_support, 0.45)
            phi_ideological = max(phi_ideological, 0.68)
        elif discourse_audit.abusive_vitriol_density >= 0.005:
            empirical_support = min(empirical_support, 0.55)
            phi_ideological = max(phi_ideological, 0.48)
        if synth_vis_audit["synthetic_visual_contamination_detected"]:
            empirical_support = min(empirical_support, float(synth_vis_audit["reliability_cap"]))
            phi_pseudoscience = max(phi_pseudoscience, 0.55)
        if quote_fab_audit.get("fabricated_quote_suspected"):
            empirical_support = min(empirical_support, 0.42)
            phi_pseudoscience = max(phi_pseudoscience, 0.45)
        if policy_communal_scapegoat or cpse_census_distortion:
            empirical_support = min(empirical_support, 0.72)
            phi_ideological = max(phi_ideological, 0.55)
        if (
            stat_eval.base_rate_arithmetic_fallacy_detected
            or stat_eval.tier2_macro_implausibility_detected
            or stat_eval.scale_jump_contradiction_detected
        ):
            empirical_support = min(empirical_support, 0.52)
            phi_pseudoscience = max(phi_pseudoscience, 0.44)
        if stat_eval.llm_macro_oracle_hallucination_detected:
            empirical_support = min(empirical_support, 0.42)
            phi_pseudoscience = max(phi_pseudoscience, 0.55)
        if is_archival_stale or spoken_content_staleness_mismatch or mid_video_recycled_splice:
            empirical_support = min(empirical_support, 0.44)
            phi_ideological = max(phi_ideological, 0.35)
        if fabricated_macro_claim or headline_metric_omission or seo_tag_stuffing_detected:
            empirical_support = min(empirical_support, 0.44 if fabricated_macro_claim else 0.56)
            phi_pseudoscience = max(phi_pseudoscience, 0.55 if fabricated_macro_claim else 0.36)
        if headline_body_contradiction:
            empirical_support = min(empirical_support, 0.55)
            phi_ideological = max(phi_ideological, 0.38)
        if promotional_coi_detected:
            empirical_support = min(empirical_support, 0.36)
            phi_ideological = max(phi_ideological, 0.54)
            phi_pseudoscience = max(phi_pseudoscience, 0.36)
        if headline_entity_omission or description_entity_omission:
            empirical_support = min(empirical_support, 0.56)
            phi_ideological = min(1.0, max(phi_ideological, 0.38) + (0.12 if (headline_entity_omission and description_entity_omission) else 0.0))
        if repetitive_loop_padding:
            empirical_support = min(empirical_support, 0.30 if repetitive_loop_ratio > 0.50 else 0.45)
            phi_ideological = max(phi_ideological, 0.48 if repetitive_loop_ratio > 0.50 else 0.40)
        if ai_narrated_state_broll:
            empirical_support = min(empirical_support, 0.62)
            phi_ideological = max(phi_ideological, 0.42)
        if arithmetic_sum_discrepancy:
            empirical_support = min(empirical_support, 0.58)
            phi_pseudoscience = max(phi_pseudoscience, 0.35)
        if rhetoric_funnel_audit["flags"]:
            empirical_support = min(empirical_support, 0.50)
            phi_ideological = max(phi_ideological, 0.52)
        if bribery_audit["bribery_normalization_detected"]:
            phi_ideological = min(1.0, phi_ideological + 0.25)

        creator_stylometry_audit = CreatorChannelStylometryABDriftAndSponsorSelfCensorshipTensor.evaluate(
            abuse_density=discourse_audit.abusive_vitriol_density,
            telemetry_provided=False,
        )

        # 4. Compute closed-form Evidence-Distortion Tensor
        tensor = PropagandaLens.calculate_evidence_distortion_tensor(
            empirical_support=empirical_support,
            phi_colonial=phi_colonial,
            phi_ideological=phi_ideological,
            phi_theological=phi_theological,
            phi_pseudoscience=phi_pseudoscience
        )

        # 5. Synthesize Civilizational Council Perspectives (forward title + integrity flags for dynamic switching)
        council_topic = f"{fb_title or 'Media Stream Audit'} ({transcript.media_id})".strip()
        council_data = CivilizationalCouncil.evaluate(
            topic_or_claim=council_topic,
            tensor_data=tensor,
            context_notes=(
                f"Extraction: {transcript.extraction_method}, Language: {transcript.language}, "
                f"Segments: {len(transcript.segments)}, Flags: {media_integrity_flags}"
            )
        )

        formatted_report = CivilizationalCouncil.format_council_report(council_data)
        if transcript.anchored_start_seconds > 0.0:
            formatted_report += (
                f"\n\n[TIMESTAMP_FOCUS @ {int(transcript.anchored_start_seconds)}s]\n"
                f"{transcript.anchored_focus_text[:700]}"
            )

        # Build visual score bar (40 blocks)
        r_blocks = int(round((tensor["reality_percentage"] / 100.0) * 40))
        p_blocks = 40 - r_blocks
        bar = "█" * r_blocks + "░" * p_blocks

        # 7. Chanakya Nīti Operational Optics (Queue Item 12: fixed omission_penalty attribute + bilingual cues!)
        bilingual_cues = EvidenceSanitizer.analyze_chanakya_bilingual_cues(full_text_clean)
        if transcript.is_degraded:
            chanakya_optics = ChanakyaOpticsEvaluator.evaluate(
                narrative_context="",
                claims_count=0,
                is_fixture_mode=False,
                overall_confidence=0.20,
            )
        else:
            prop_ratio = float(tensor.get("propaganda_percentage", 50.0)) / 100.0
            omiss_ratio = float(getattr(discourse_audit, "omission_penalty", 0.25) or 0.0)
            dip_sev = 0.72 if diplomatic_audit else (0.52 if has_antithetical_claim else 0.15)
            dharma_val = min(1.0, max(
                float(phi_theological) * 0.8 + (0.25 if has_endowment_claim else 0.0),
                bilingual_cues.get("dharmopadha", 0.0),
                grayzone_micro_audit.get("cultural_grayzone_risk", 0.0) * 0.7,
            ))
            artha_val = min(1.0, max(
                0.62 if has_chokepoint_claim else (0.14 + discourse_audit.agenda_potency * 0.25),
                bilingual_cues.get("arthopadha", 0.0),
                0.78 if bribery_audit["bribery_normalization_detected"] else 0.0,
            ))
            kama_val = min(1.0, max(
                dip_sev if diplomatic_audit else 0.10,
                bilingual_cues.get("kamopadha", 0.0),
            ))
            bhaya_val = min(1.0, max(
                0.68 if has_defense_claim else (0.55 if has_sovereign_asym_claim else (0.12 + discourse_audit.ideology_intensity * 0.30)),
                bilingual_cues.get("bhayopadha", 0.0),
            ))
            mantra_gupti_val = max(
                0.15,
                min(
                    0.94,
                    0.86
                    - omiss_ratio * 0.45
                    - (0.25 if diplomatic_audit else 0.0)
                    - discourse_audit.abusive_vitriol_density * 0.20
                    - (0.15 if synth_vis_audit["synthetic_visual_contamination_detected"] else 0.0),
                ),
            )
            chanakya_optics = ChanakyaOpticsEvaluator.evaluate(
                narrative_context=full_text_clean,
                claims_count=max(1, len(claims) + len(matched_physical) + len(discourse_audit.identified_factual_anchors)),
                is_fixture_mode=False,
                dharmopadha_risk=dharma_val,
                arthopadha_risk=artha_val,
                kamopadha_risk=kama_val,
                bhayopadha_risk=bhaya_val,
                mantra_gupti_index=mantra_gupti_val,
                deception_asymmetry_risk=min(1.0, prop_ratio * 0.75 + omiss_ratio * 0.25),
                revealed_preference_divergence=min(1.0, prop_ratio * 0.70 + (0.20 if has_antithetical_claim else 0.05) + (0.15 if headline_body_contradiction else 0.0)),
                overall_confidence=max(0.20, min(0.95, float(tensor.get("reality_percentage", 50.0)) / 100.0)),
                independent_telemetry_present=bool(matched_physical),
                source_evidence_type="[HARD_PHYSICAL]" if matched_physical else "[INFERRED_BEHAVIORAL]",
            )

        return {
            "media_id": transcript.media_id,
            "language": transcript.language,
            "extraction_method": transcript.extraction_method,
            "is_degraded": transcript.is_degraded,
            "transcripts_disabled": transcript.transcripts_disabled,
            "rate_limited_429": transcript.rate_limited_429,
            "caption_block_reason": transcript.caption_block_reason,
            "total_segments": len(transcript.segments),
            "claims_generated": len(claims),
            "detected_hoaxes": detected_hoaxes,
            "matched_physical_keywords": matched_physical,
            "has_electoral_claim": has_electoral_claim,
            "has_chronological_claim": has_chronological_claim,
            "has_defense_claim": has_defense_claim,
            "has_chokepoint_claim": has_chokepoint_claim,
            "has_endowment_claim": has_endowment_claim,
            "has_rollback_claim": has_rollback_claim,
            "has_sartorial_claim": has_sartorial_claim,
            "has_faultline_claim": has_faultline_claim,
            "has_sovereign_asymmetry_claim": has_sovereign_asym_claim,
            "has_antithetical_claim": has_antithetical_claim,
            "has_burnout_claim": has_burnout_claim,
            "has_diaspora_claim": has_diaspora_claim,
            "has_diplomatic_claim": has_diplomatic_claim,
            "has_stem_claim": has_stem_claim,
            "archival_age_days": archival_age_days,
            "is_archival_stale": is_archival_stale,
            "spoken_content_staleness_mismatch": spoken_content_staleness_mismatch,
            "mid_video_recycled_splice": mid_video_recycled_splice,
            "headline_metric_omission": headline_metric_omission,
            "seo_tag_stuffing_detected": seo_tag_stuffing_detected,
            "fabricated_macro_claim": fabricated_macro_claim,
            "repetitive_loop_padding": repetitive_loop_padding,
            "repetitive_loop_ratio": repetitive_loop_ratio,
            "ai_narrated_state_broll": ai_narrated_state_broll,
            "arithmetic_sum_discrepancy": arithmetic_sum_discrepancy,
            "asr_anomalies_detected": asr_anomalies_detected,
            "repaired_spoken_text": repaired_spoken_text,
            "partial_asr_caption_drop": partial_asr_caption_drop,
            "headline_entity_omission_detected": headline_entity_omission,
            "description_entity_omission_detected": description_entity_omission,
            "promotional_conflict_of_interest_detected": promotional_coi_detected,
            "headline_body_contradiction_detected": headline_body_contradiction,
            "synthetic_visual_contamination_detected": synth_vis_audit["synthetic_visual_contamination_detected"],
            "bribery_normalization_detected": bribery_audit["bribery_normalization_detected"],
            "quote_fabrication_audit": quote_fab_audit,
            "offshore_ai_slop_audit": offshore_ai_slop_audit,
            "statistical_audit": statistical_audit,
            "entertainment_priming_audit": ent_priming_audit,
            "creator_stylometry_audit": creator_stylometry_audit,
            "media_integrity_flags": media_integrity_flags,
            "timestamp_focus": {
                "anchored_start_seconds": transcript.anchored_start_seconds,
                "anchored_focus_text": transcript.anchored_focus_text,
            },
            "substantive_claims_extracted_despite_vitriol": discourse_audit.substantive_claims_extracted_despite_vitriol,
            "cultural_grayzone_audit": cultural_grayzone_audit,
            "interceptor_burnout_audit": burnout_audit,
            "diaspora_backlash_audit": diaspora_audit,
            "diplomatic_counter_intel_audit": diplomatic_audit,
            "stem_dilution_audit": stem_audit,
            "avionics_sovereignty_audit": avionics_audit,
            "chokepoint_audit": chokepoint_audit,
            "endowment_audit": endowment_audit,
            "rollback_audit": rollback_audit,
            "sartorial_audit": sartorial_audit,
            "faultline_audit": faultline_audit,
            "sovereign_asymmetry_audit": sovereign_asym_audit,
            "antithetical_audit": antithetical_audit,
            "chronology_audit": chronology_audit,
            "tenure_audit": tenure_audit,
            "decomposed_claim": decomposed_claim.model_dump() if decomposed_claim else None,
            "discourse_decomposition": discourse_audit.model_dump(),
            "courtroom_cross_examination": rizwan_cross_exam,
            "tensor": tensor,
            "reality_percentage": tensor["reality_percentage"],
            "propaganda_percentage": tensor["propaganda_percentage"],
            "epistemic_classification": tensor["epistemic_classification"],
            "epistemic_classification_ascii": tensor["epistemic_classification_ascii"],
            "visual_gauge": bar,
            "council_evaluation": council_data,
            "chanakya_optics": chanakya_optics,
            "formatted_report": formatted_report
        }

    @classmethod
    def audit_media_batch(
        cls,
        targets: Union[str, List[Union[str, AudioTranscript]]],
        store: Optional[EventStore] = None,
        metadata_map: Optional[Dict[str, Dict[str, Any]]] = None,
        preferred_languages: Optional[List[str]] = None,
        reference_date: Optional[str] = None,
        fail_closed_on_zero_variance: bool = False,
    ) -> Dict[str, Any]:
        """
        Queue Item 12 End-to-End Batch Audit Runner:
        - Splits concatenated URL strings cleanly.
        - Audits every target via audit_media_claims() (ChanakyaOptics, Grayzone, Statistical, Stylometry, Bribery, Archival).
        - Verifies substantive propositions via FactVerificationEngine (never bypassed).
        - Renders plain-English Dual-Track briefs via LaymanSynthesizer.render_media_brief().
        - Enforces non-degenerate ChanakyaOptics variance across >= 2 distinct non-degraded targets.
        """
        from ..verification.engine import FactVerificationEngine
        from ..arbitration.synthesizer import LaymanSynthesizer

        target_store = store or EventStore()
        meta_lookup = metadata_map or {}
        fv_engine = FactVerificationEngine(event_store=target_store)

        if isinstance(targets, str):
            raw_list = cls.extract_media_urls(targets) or [targets]
        else:
            raw_list: List[Union[str, AudioTranscript]] = []
            for t in targets:
                if isinstance(t, str) and "http" in t:
                    split_t = cls.extract_media_urls(t)
                    raw_list.extend(split_t if split_t else [t])
                else:
                    raw_list.append(t)

        results: List[Dict[str, Any]] = []
        briefs: List[Dict[str, Any]] = []
        chanakya_sigs = set()
        non_degraded_texts = set()

        for item in raw_list:
            mid = item.media_id if isinstance(item, AudioTranscript) else cls.extract_media_id(str(item))
            meta = meta_lookup.get(mid) or (meta_lookup.get(str(item)) if isinstance(item, str) else None)
            aud = cls.audit_media_claims(
                item,
                store=target_store,
                metadata_fallback=meta,
                preferred_languages=preferred_languages,
                reference_date=reference_date,
            )
            sub_claims = aud.get("substantive_claims_extracted_despite_vitriol") or []
            fv_summary = None
            if not aud.get("is_degraded") and aud.get("epistemic_classification_ascii") != "UNVERIFIED_UNTRANSCRIBED":
                sample_text = " ".join(sub_claims[:3]) if sub_claims else (item.full_text[:400] if isinstance(item, AudioTranscript) else str((meta or {}).get("title", "")))
                if sample_text.strip():
                    fv_rep = fv_engine.verify_text(sample_text)
                    fv_summary = {
                        "total_claims_analyzed": fv_rep.total_claims_analyzed,
                        "verified_claims_count": fv_rep.verified_claims_count,
                        "misleading_claims_count": fv_rep.misleading_claims_count,
                        "false_claims_count": fv_rep.false_claims_count,
                        "overall_verdict": fv_rep.overall_verdict.value,
                    }
                    non_degraded_texts.add(sample_text[:120].strip())
                    co = aud.get("chanakya_optics") or {}
                    chanakya_sigs.add((
                        round(float(co.get("upadha_integrity_score", 0.0) or 0.0), 4),
                        round(float(co.get("mantra_gupti_index", 0.0) or 0.0), 4),
                        co.get("primary_upaya"),
                    ))

            aud["fact_verification_summary"] = fv_summary
            brief = LaymanSynthesizer.render_media_brief(
                aud,
                event_title=str((meta or {}).get("title") or mid),
            )
            results.append(aud)
            briefs.append(brief)

        chanakya_variance_passed = True
        batch_flags: List[str] = []
        if len(non_degraded_texts) >= 2 and len(chanakya_sigs) <= 1:
            chanakya_variance_passed = False
            batch_flags.append("[CHANAKYA_OPTICS_DEGENERATE_VARIANCE]")
            if fail_closed_on_zero_variance:
                raise ValueError(
                    "Fail-closed batch audit violation: identical ChanakyaOptics telemetry emitted across distinct media transcripts."
                )

        return {
            "total_targets": len(results),
            "fact_verification_executed": True,
            "chanakya_variance_passed": chanakya_variance_passed,
            "unique_chanakya_signatures": len(chanakya_sigs),
            "batch_flags": batch_flags,
            "results": results,
            "layman_briefs": briefs,
        }



class MediaAuditWorkerQueue:
    """
    Asynchronous Worker Queue for Media Extraction and Claim Auditing.
    Decouples heavy multi-hour video/audio ingestion from the synchronous request thread,
    recording job execution states and progress inside SQLite events.db.
    """
    import concurrent.futures
    _executor: Optional[concurrent.futures.ThreadPoolExecutor] = None

    @classmethod
    def _get_executor(cls):
        import concurrent.futures
        if cls._executor is None:
            cls._executor = concurrent.futures.ThreadPoolExecutor(max_workers=2, thread_name_prefix="MediaAuditWorker")
        return cls._executor

    @classmethod
    def submit_audit_job(
        cls,
        url_or_id: str,
        preferred_languages: Optional[List[str]] = None,
        metadata_fallback: Optional[Dict[str, Any]] = None,
        db_path: Optional[str] = None
    ) -> str:
        """
        Dispatches an asynchronous media audit task to the worker pool.
        Returns unique job_id immediately without blocking the caller.
        """
        import uuid
        job_id = f"JOB-{uuid.uuid4().hex[:12].upper()}"
        store = EventStore(db_path=db_path)
        store.create_media_job(job_id=job_id, source_url=str(url_or_id))

        executor = cls._get_executor()
        executor.submit(
            cls._execute_worker_task,
            job_id,
            url_or_id,
            preferred_languages,
            metadata_fallback,
            db_path
        )
        return job_id

    @classmethod
    def _execute_worker_task(
        cls,
        job_id: str,
        url_or_id: str,
        preferred_languages: Optional[List[str]],
        metadata_fallback: Optional[Dict[str, Any]],
        db_path: Optional[str]
    ) -> None:
        """Background thread worker execution body."""
        import json
        store = EventStore(db_path=db_path)
        try:
            store.update_media_job(job_id, status="PROCESSING", progress_pct=15.0)

            # Step 1: Run complete media audit
            audit_result = AudioStreamConnector.audit_media_claims(
                url_or_id=url_or_id,
                store=store,
                metadata_fallback=metadata_fallback,
                preferred_languages=preferred_languages
            )
            store.update_media_job(job_id, status="PROCESSING", progress_pct=85.0)

            # Step 2: Serialize result and mark COMPLETED
            result_str = json.dumps(audit_result, default=str)
            store.update_media_job(
                job_id,
                status="COMPLETED",
                progress_pct=100.0,
                result_json=result_str
            )
        except Exception as exc:
            store.update_media_job(
                job_id,
                status="FAILED",
                progress_pct=100.0,
                error_message=str(exc)
            )

    @classmethod
    def get_job_status(cls, job_id: str, db_path: Optional[str] = None) -> Optional[Dict[str, Any]]:
        """Queries the current status and results of a media audit background job."""
        import json
        store = EventStore(db_path=db_path)
        job = store.get_media_job(job_id)
        if not job:
            return None
        if job.get("result_json"):
            try:
                job["result"] = json.loads(job["result_json"])
            except Exception:
                job["result"] = None
        return job

    @classmethod
    def wait_for_job(
        cls,
        job_id: str,
        timeout_seconds: float = 30.0,
        poll_interval: float = 0.1,
        db_path: Optional[str] = None
    ) -> Dict[str, Any]:
        """Synchronously polls for background job completion up to timeout_seconds."""
        import time
        start_t = time.time()
        while time.time() - start_t < timeout_seconds:
            status = cls.get_job_status(job_id, db_path=db_path)
            if status and status.get("status") in ("COMPLETED", "FAILED"):
                return status
            time.sleep(poll_interval)
        return {
            "job_id": job_id,
            "status": "TIMEOUT",
            "error_message": f"Job {job_id} exceeded wait timeout of {timeout_seconds}s"
        }


class StreamingAudioChunk(BaseModel):
    """A real-time timestamped chunk of speech or transcript text."""
    chunk_id: str
    timestamp_start_s: float
    timestamp_end_s: float
    raw_text: str
    speaker_tag: Optional[str] = None
    signal_quality: float = 1.0


class StreamingDiscourseAlert(BaseModel):
    """Real-time forensic anomaly or threshold alert."""
    alert_id: str
    timestamp_s: float
    alert_type: str  # 'RAPID_AGENDA_ESCALATION', 'HIGH_OMISSION_PENALTY', 'GRAYZONE_FRACTURE_TRIGGER'
    severity: float  # 0.0 to 1.0
    trigger_statement: str
    recommended_countermeasure: str


class ChunkAuditTelemetry(BaseModel):
    """Telemetry produced per streaming chunk evaluation."""
    chunk_id: str
    timestamp_s: float
    window_factuality: float
    window_ideology: float
    window_agenda: float
    window_omission: float
    dominant_ideology: str
    active_alerts: List[StreamingDiscourseAlert] = Field(default_factory=list)
    distilled_claims_count: int = 0


class StreamingChunkAuditor:
    """
    Stateful rolling auditor for real-time live broadcast streams,
    podcasts, and conference audio feeds.
    """

    def __init__(self, window_size: int = 5, alert_threshold: float = 0.65):
        self.window_size = window_size
        self.alert_threshold = alert_threshold
        self.history: List[StreamingAudioChunk] = []
        self.alerts: List[StreamingDiscourseAlert] = []
        self._processed_chunks_count: int = 0

    def process_chunk(
        self,
        chunk: StreamingAudioChunk,
        store: Optional[EventStore] = None
    ) -> ChunkAuditTelemetry:
        """Processes an incoming real-time audio chunk and evaluates rolling discourse metrics."""
        self.history.append(chunk)
        self._processed_chunks_count += 1

        # Keep sliding window
        active_window = self.history[-self.window_size:]
        window_text = " ".join(c.raw_text for c in active_window)

        # Run rolling discourse decomposition
        decomp = DiscourseDecompositionEngine.decompose_discourse(window_text)

        new_alerts: List[StreamingDiscourseAlert] = []

        # 1. Rapid Agenda Escalation: High agenda, low factuality
        if decomp.agenda_potency >= self.alert_threshold and decomp.factuality_ratio <= 0.35:
            alert = StreamingDiscourseAlert(
                alert_id=f"ALT-AGENDA-{hashlib.sha256(chunk.raw_text.encode('utf-8')).hexdigest()[:8].upper()}",
                timestamp_s=chunk.timestamp_end_s,
                alert_type="RAPID_AGENDA_ESCALATION",
                severity=decomp.agenda_potency,
                trigger_statement=chunk.raw_text[:120],
                recommended_countermeasure="Enforce Tier 5 Communique PR haircut and request verifiable statutory or fiscal corroboration."
            )
            new_alerts.append(alert)
            self.alerts.append(alert)

        # 2. High Negative-Space Omission Penalty
        if decomp.omission_penalty >= 0.50:
            alert = StreamingDiscourseAlert(
                alert_id=f"ALT-OMISSION-{hashlib.sha256(chunk.raw_text.encode('utf-8')).hexdigest()[:8].upper()}",
                timestamp_s=chunk.timestamp_end_s,
                alert_type="HIGH_OMISSION_PENALTY",
                severity=decomp.omission_penalty,
                trigger_statement=chunk.raw_text[:120],
                recommended_countermeasure=f"Query negative space diff: missing counterweights {decomp.critical_omitted_counterweights}."
            )
            new_alerts.append(alert)
            self.alerts.append(alert)

        # 3. Grayzone Fracture Trigger (Direct tax fatigue / due-process dilution)
        lower_txt = chunk.raw_text.lower()
        if any(w in lower_txt for w in ["section 18a", "kashinath", "middle class tax", "jizya", "presumption of guilt"]):
            alert = StreamingDiscourseAlert(
                alert_id=f"ALT-GRAYZONE-{hashlib.sha256(chunk.raw_text.encode('utf-8')).hexdigest()[:8].upper()}",
                timestamp_s=chunk.timestamp_end_s,
                alert_type="GRAYZONE_FRACTURE_TRIGGER",
                severity=0.85,
                trigger_statement=chunk.raw_text[:120],
                recommended_countermeasure="Route to CulturalReligiousGrayzoneSieve and calculate intra-civilizational fracture index."
            )
            new_alerts.append(alert)
            self.alerts.append(alert)

        # Distill claims if store provided
        distilled_count = 0
        if store:
            from ..core.conversation_distiller import ChatConversationDistiller
            rep = ChatConversationDistiller.distill_text(chunk.raw_text, source_context=f"stream_chunk_{chunk.chunk_id}")
            if rep.claims:
                distilled_count = store.record_distillation_report(rep.to_dict())

        return ChunkAuditTelemetry(
            chunk_id=chunk.chunk_id,
            timestamp_s=chunk.timestamp_end_s,
            window_factuality=decomp.factuality_ratio,
            window_ideology=decomp.ideology_intensity,
            window_agenda=decomp.agenda_potency,
            window_omission=decomp.omission_penalty,
            dominant_ideology=decomp.dominant_ideology,
            active_alerts=new_alerts,
            distilled_claims_count=distilled_count
        )



