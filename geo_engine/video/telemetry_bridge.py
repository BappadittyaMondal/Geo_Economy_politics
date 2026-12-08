"""
Phase 148: Multimodal Micro-Signal Telemetry Bridge.
Integrates raw acoustic DSP waveforms (WAV/PCM/MP3), FACS Action Units, and sartorial semiotics
into verified KinesicObservation instances and executes KinesicsLens evaluations with empirical rigor.
"""

from typing import Any, Dict, List, Optional, Union
import logging
import math

logger = logging.getLogger(__name__)

from geo_engine.core.models import EpistemicTier, KinesicObservation, LensEvaluation, SummitEvent
from geo_engine.video.acoustic_dsp import AcousticDSPWorker
from geo_engine.lenses.kinesics import MicroSignalExtractor, KinesicsLens


class MultimodalMicroSignalBridge:
    """
    Automated bridge connecting physical acoustic DSP signals,
    facial action units, and sartorial parameters directly to the 20-Lens Matrix.
    """

    @classmethod
    def bridge_audio_and_vision_to_observation(
        cls,
        actor_primary: str,
        actor_secondary: str,
        audio_data_or_path: Optional[Union[bytes, str]] = None,
        facs_action_units: Optional[Dict[str, float]] = None,
        sartorial_hue: Optional[str] = None,
        sartorial_hue_degrees: Optional[float] = None,
        setting: str = "formal_photocall",
        protocol_mandated: bool = False,
        handshake_torque_vector: str = "neutral_vertical",
        torso_angle_degrees: float = 0.0,
        proxemic_distance_tier: str = "bilateral_parity",
        notes: str = ""
    ) -> KinesicObservation:
        """
        Synthesizes a KinesicObservation from raw multimodal physical telemetry.
        """
        acoustic_metrics: Dict[str, Any] = {}
        audio_failed = False
        audio_error_msg = ""
        if audio_data_or_path is not None:
            try:
                acoustic_metrics = AcousticDSPWorker.analyze_audio(audio_data_or_path)
            except Exception as exc:
                logger.warning("Audio DSP analysis failed in MultimodalMicroSignalBridge: %s", exc)
                acoustic_metrics = {}
                audio_failed = True
                audio_error_msg = str(exc)

        no_facs_present = not bool(facs_action_units)

        # Extract unified micro-signal features
        features = MicroSignalExtractor.derive_micro_signal_features(
            facs_action_units=facs_action_units,
            acoustic_prosody=acoustic_metrics,
            sartorial_hue_degrees=sartorial_hue_degrees,
            prosodic_pause_latency_s=acoustic_metrics.get("mean_pause_duration_seconds"),
            sartorial_hue=sartorial_hue
        )

        # Derive residual tension score
        # Combines masseter tension, pause latency, and pitch jitter
        au24 = (facs_action_units or {}).get("AU24", 0.0)
        au04 = (facs_action_units or {}).get("AU04", 0.0)
        pause_idx = features.get("prosodic_pause_index", 0.0)
        pitch_jitter = acoustic_metrics.get("pitch_jitter_local", 0.0)

        tension = min(1.0, round(
            (au24 * 0.4) + (au04 * 0.3) + (pause_idx * 0.2) + (min(1.0, pitch_jitter * 10.0) * 0.1),
            3
        ))

        sart_meaning = features.get("sartorial_semiotic_meaning", "standard_diplomatic_neutrality")
        leakage = features.get("micro_leakage_type", "baseline_neutral")

        guard_tags: List[str] = []
        if audio_failed:
            guard_tags.append(f"[AUDIO_TELEMETRY_FAILED: {audio_error_msg or 'decode_error'}]")
        if no_facs_present:
            guard_tags.append("[NO_FACS_GUARDRAIL: Visual Action Units absent; facial deception cannot be asserted]")
        no_physical_signals = (
            audio_data_or_path is None
            and not facs_action_units
            and sartorial_hue is None
            and sartorial_hue_degrees is None
            and float(torso_angle_degrees or 0.0) == 0.0
            and str(handshake_torque_vector or "neutral_vertical") == "neutral_vertical"
        )
        if no_physical_signals:
            guard_tags.append("[NO_PHYSICAL_TELEMETRY_UNVERIFIED]")

        base_note = notes or f"Multimodal telemetry: sartorial={sart_meaning}, leakage={leakage}"
        observation_notes = f"{base_note} {' '.join(guard_tags)}".strip() if guard_tags else base_note

        return KinesicObservation(
            actor_primary=actor_primary,
            actor_secondary=actor_secondary,
            setting=setting,
            protocol_mandated=protocol_mandated,
            handshake_torque_vector=handshake_torque_vector,
            torso_angle_degrees=torso_angle_degrees,
            residual_tension_score=tension,
            micro_expression_flag=features.get("micro_expression_flag", "neutral_resting"),
            sartorial_colour_code=features.get("sartorial_colour_code", "neutral_charcoal"),
            prosodic_pause_index=pause_idx,
            proxemic_distance_tier=proxemic_distance_tier,
            facs_action_units=facs_action_units or {},
            notes=observation_notes
        )

    @classmethod
    def evaluate_multimodal_summit(
        cls,
        summit_title: str,
        observations: List[KinesicObservation],
        location: str = "Bilateral Summit Venue",
        date: str = "2026-10-08",
        formal_communique_text: str = "Formal bilateral summit discussion with joint declaration."
    ) -> LensEvaluation:
        """
        Wraps observations in a SummitEvent and evaluates directly via KinesicsLens.
        Fails closed to TIER_0_INSUFFICIENT_EVIDENCE whenever zero physical telemetry exists.
        """
        actors = sorted({obs.actor_primary for obs in observations if obs.actor_primary} | {obs.actor_secondary for obs in observations if obs.actor_secondary})
        try:
            parsed_year = int(str(date).strip()[:4]) if date and len(str(date).strip()) >= 4 else 2026
        except Exception:
            parsed_year = 2026
        summit = SummitEvent(
            summit_name=summit_title,
            year=parsed_year,
            location=location,
            countries=actors,
            communique_text=formal_communique_text,
        )
        has_any_physical = bool(observations) and any(
            "[NO_PHYSICAL_TELEMETRY_UNVERIFIED]" not in (obs.notes or "")
            and (
                bool(obs.facs_action_units)
                or float(obs.residual_tension_score or 0.0) > 0.0
                or float(obs.prosodic_pause_index or 0.0) > 0.0
                or float(obs.torso_angle_degrees or 0.0) != 0.0
                or str(obs.handshake_torque_vector or "neutral_vertical") != "neutral_vertical"
            )
            for obs in observations
        )
        if not has_any_physical:
            return LensEvaluation(
                lens_name=KinesicsLens.LENS_NAME,
                alignment_score=0.0,
                confidence=0.10,
                primary_epistemic_tier=EpistemicTier.TIER_0_INSUFFICIENT_EVIDENCE,
                key_findings=[
                    "FAIL-CLOSED [TIER_0]: Zero physical audio DSP, FACS action units, or sartorial hue measurements supplied; behavioral/kinesic inference withheld."
                ],
                hard_metrics={
                    "telemetry_present": False,
                    "epistemic_tier": EpistemicTier.TIER_0_INSUFFICIENT_EVIDENCE.name,
                    "source_provenance_tag": "[UNVERIFIED_ABSENT_TELEMETRY]",
                    "micro_signal_channels_active": 0,
                },
            )
        return KinesicsLens.evaluate(summit=summit, observations=observations)

    @classmethod
    def audit_visual_provenance(
        cls,
        text: str = "",
        primary_photo_hash: Optional[str] = None,
        raw_reliability: float = 0.85,
    ) -> Dict[str, Any]:
        """
        Audits verbal or metadata disclosures of unverified/AI-generated visuals during contested disputes,
        tagging [SYNTHETIC_VISUAL_CONTAMINATION_DETECTED] and capping reliability unless verified hash exists.
        """
        from ..verification.sanitizer import EvidenceSanitizer
        res = EvidenceSanitizer.detect_synthetic_visual_disclosure(text, primary_photo_hash=primary_photo_hash)
        cap = float(res["reliability_cap"])
        eff_reliability = round(min(float(raw_reliability), cap), 4)
        res["effective_reliability"] = eff_reliability
        return res
