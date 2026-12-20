"""
Chanakya Nīti & Operational Optics Evaluator.

Separates tactical, human-vetting, secrecy, and timing statecraft (Cāṇakya Nīti:
Fourfold Upadhā-Parīkṣā, Mantra-Gupti, 7-Upāya Escalation Matrix, Āsana/Dhairya,
and Śatru-in-Mitra-Rūpa filtering) from macro Arthaśāstra statecraft (Kauṭilya
Maṇḍala & Saptāṅga). Enforces epistemic fail-closed gating so uncorroborated
synthetic lens defaults never manufacture false-positive espionage panics.
"""

from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Tuple


class ChanakyaOpticsEvaluator:
    """Deterministic Chanakya Nīti operational optics and betrayal/secrecy evaluator."""

    CULTURAL_FRAMEWORK_REGIMES: Tuple[str, ...] = (
        "CIVILIZATIONAL_DHARMIC",
        "CLERICAL_THEOCRATIC",
        "LENINIST_PARTY_STATE",
        "WESTPHALIAN_ELECTORAL",
    )

    @classmethod
    def infer_cultural_framework_regime(
        cls,
        narrative_text: str,
        explicit_regime: Optional[str] = None,
    ) -> Tuple[str, List[str]]:
        """Classifies institutional decision psychology regime and guards against Western model-fitting bias."""
        txt = (narrative_text or "").lower()
        warnings: List[str] = []
        if explicit_regime and str(explicit_regime).strip().upper() in cls.CULTURAL_FRAMEWORK_REGIMES:
            regime = str(explicit_regime).strip().upper()
        elif any(re.search(pat, txt) for pat in (r"\biran\b", r"\bayatollah\b", r"\bvilayat\b", r"\bkhamenei\b", r"\bpezeshkian\b", r"\btheocratic\b", r"\birgc\b", r"\bsharia\b")):
            regime = "CLERICAL_THEOCRATIC"
        elif any(re.search(pat, txt) for pat in (r"\bccp\b", r"\bpolitburo\b", r"\bxi jinping\b", r"\btianxia\b", r"\bbeijing\b", r"\bunited front\b", r"\bpla\b")):
            regime = "LENINIST_PARTY_STATE"
        elif any(re.search(pat, txt) for pat in (r"\bbharat\b", r"\bsanatan\b", r"\bdharma\b", r"\brishi\b", r"\bswayambhu\b", r"\btemple\b", r"\bchanakya\b", r"\bhindu\b")):
            regime = "CIVILIZATIONAL_DHARMIC"
        else:
            regime = "WESTPHALIAN_ELECTORAL"

        if regime == "CLERICAL_THEOCRATIC":
            warnings.append("[CULTURAL_REGIME_WARNING] Clerical-revolutionary hierarchy governs ultimate veto; pure secular-electoral assumptions suspended.")
        elif regime == "LENINIST_PARTY_STATE":
            warnings.append("[CULTURAL_REGIME_WARNING] Party-state apex discipline suppresses public voter-median bargaining.")
        elif regime == "CIVILIZATIONAL_DHARMIC":
            warnings.append("[CULTURAL_REGIME_AUDIT] Sacred-fractal & Jana-Pranali institutional dynamics prioritized over binary Western left/right axes.")
        return regime, warnings

    SEVEN_UPAYAS = (
        "SAMA",       # Measured conciliation from strength
        "DANA",       # Targeted inducement / economic leverage
        "BHEDA",      # Dividing adversary or compromised coalitions
        "DANDA",      # Decisive coercive punishment once peace/mask fails
        "UPEKSHA",    # Calculated non-engagement; letting adversary overextend
        "MAYA",       # Narrative / perception asymmetry
        "INDRAJALA",  # Strategic misdirection & decoy theater
    )

    _MAXIMS: Dict[str, str] = {
        "MANTRA_GUPTI": "Nīti-Sūtra (Mantra-Gupti): Conceal sovereign intent in silence until execution becomes irreversible.",
        "UPADHA_VETTING": "Nīti-Sūtra (Upadhā-Parīkṣā): Test allies and functionaries across Dharma, Artha, Kāma, and Bhaya before delegating trust.",
        "MITRA_AMITRA": "Nīti-Sūtra (Mitra-Amitra Viveka): Distinguish genuine Āptavarga partners from opportunistic flatterers hiding predatory leverage.",
        "UPEKSHA_OVERREACH": "Nīti-Sūtra (Upekṣā & Dhairya): Withhold premature reaction to theatrical provocations so adversary overreach exhausts itself.",
        "BHEDA_FRACTURE": "Nīti-Sūtra (Bheda): Exploit internal contradictions inside hostile syndicates before committing open kinetic capital.",
        "DANDA_DETERRENCE": "Nīti-Sūtra (Daṇḍa): When bad faith crosses coercion thresholds, delay is fatal; apply swift asymmetric deterrence.",
        "MAYA_PERCEPTION": "Nīti-Sūtra (Māyā & Indrajāla): Deny adversaries readable signals while projecting calibrated strategic ambiguity.",
        "FAIL_CLOSED_ASANA": "Nīti-Sūtra (Āsana & Pramāṇa): In the absence of verified evidence, hold sovereign patience (Āsana) and refuse uncorroborated suspicion.",
    }

    @staticmethod
    def _clamp01(value: Any, default: float = 0.0) -> float:
        try:
            v = float(value)
        except (TypeError, ValueError):
            return default
        return round(max(0.0, min(1.0, v)), 4)

    @staticmethod
    def _first_present(mapping: Dict[str, Any], *keys: str, default: Optional[float] = None) -> Optional[float]:
        for k in keys:
            if k in mapping and mapping[k] is not None:
                try:
                    return float(mapping[k])
                except (TypeError, ValueError):
                    continue
        return default

    @classmethod
    def evaluate(
        cls,
        *,
        narrative_context: str = "",
        strategic_resilience_matrix: Optional[Dict[str, Any]] = None,
        hard_metrics: Optional[Dict[str, Any]] = None,
        explicit_metadata: Optional[Dict[str, Any]] = None,
        claims_count: int = 0,
        is_fixture_mode: bool = False,
        negative_space_count: int = 0,
        dharmopadha_risk: Optional[float] = None,
        arthopadha_risk: Optional[float] = None,
        kamopadha_risk: Optional[float] = None,
        bhayopadha_risk: Optional[float] = None,
        mantra_gupti_index: Optional[float] = None,
        deception_asymmetry_risk: Optional[float] = None,
        revealed_preference_divergence: Optional[float] = None,
        overall_confidence: float = 0.75,
        cultural_framework_regime: Optional[str] = None,
        independent_telemetry_present: Optional[bool] = None,
        behavioral_timescale: str = "MEDIUM_COLLECTIVE",
        source_evidence_type: Optional[str] = None,
        event_date: Optional[str] = None,
        reference_date: Optional[str] = None,
    ) -> Dict[str, Any]:
        """Compute deterministic Chanakya Neeti operational optics with epistemic baseline, temporal clock decay, reflexivity, and cultural-regime gating."""
        srm = strategic_resilience_matrix or {}
        hm = hard_metrics or {}
        meta = explicit_metadata or {}
        merged: Dict[str, Any] = {**srm, **hm}
        txt = (narrative_context or "").lower()
        eff_regime, cultural_warnings = cls.infer_cultural_framework_regime(txt, cultural_framework_regime)
        source_tag = str(source_evidence_type or (
            "[HARD_PHYSICAL]" if independent_telemetry_present is True else "[INFERRED_BEHAVIORAL]"
        ))
        temporal_decay_weight = 1.0
        if event_date:
            from ..forecasting.calibration import calculate_temporal_decay
            temporal_decay_weight = calculate_temporal_decay(
                event_date=event_date,
                reference_date=reference_date,
                behavioral_timescale=behavioral_timescale,
            )

        # 1. Resolve explicit metadata overrides (deterministic caller inputs)
        meta_dharma = cls._first_present(meta, "dharmopadha_risk", "dharmopadha_vulnerability")
        meta_artha = cls._first_present(meta, "arthopadha_risk", "arthopadha_vulnerability")
        meta_kama = cls._first_present(meta, "kamopadha_risk", "kamopadha_vulnerability")
        meta_bhaya = cls._first_present(meta, "bhayopadha_risk", "bhayopadha_vulnerability")
        meta_gupti = cls._first_present(meta, "mantra_gupti_index", "mantra_gupti_secrecy_index")
        meta_decep = cls._first_present(meta, "deception_asymmetry_risk")
        meta_rev = cls._first_present(meta, "revealed_preference_divergence")

        eff_dharma_in = dharmopadha_risk if dharmopadha_risk is not None else meta_dharma
        eff_artha_in = arthopadha_risk if arthopadha_risk is not None else meta_artha
        eff_kama_in = kamopadha_risk if kamopadha_risk is not None else meta_kama
        eff_bhaya_in = bhayopadha_risk if bhayopadha_risk is not None else meta_bhaya
        eff_gupti_in = mantra_gupti_index if mantra_gupti_index is not None else meta_gupti
        eff_decep_in = deception_asymmetry_risk if deception_asymmetry_risk is not None else meta_decep
        eff_rev_in = revealed_preference_divergence if revealed_preference_divergence is not None else meta_rev

        has_explicit_inputs = any(
            x is not None
            for x in (eff_dharma_in, eff_artha_in, eff_kama_in, eff_bhaya_in, eff_gupti_in, eff_decep_in, eff_rev_in)
        )

        # 2. Textual Chanakya-Neeti behavioral risk cues (strictly bounded + reflexivity dampened when uncorroborated)
        raw_dharma_boost = 0.28 if any(w in txt for w in ["temple", "sacral", "sectarian", "moralizing", "hypocrisy", "caste"]) else 0.0
        raw_artha_boost = 0.28 if any(w in txt for w in ["bribe", "bribery", "hawala", "kickback", "offshore", "shell", "oligarch", "tariff"]) else 0.0
        raw_kama_boost = 0.28 if any(w in txt for w in ["honeytrap", "kompromat", "flatter", "vanity", "ego", "extravagant"]) else 0.0
        raw_bhaya_boost = 0.28 if any(w in txt for w in ["coercion", "sanctions", "blackmail", "extortion", "threat", "ultimatum", "intimidation"]) else 0.0
        raw_leak_penalty = 0.22 if any(w in txt for w in ["premature leak", "loose talk", "whistleblow", "broadcast intent", "public brag", "insider leak"]) else 0.0

        media_reflexivity_attenuated = bool(independent_telemetry_present is False and not has_explicit_inputs and not is_fixture_mode)
        reflexivity_mult = 0.50 if media_reflexivity_attenuated else 1.0
        eff_mult = reflexivity_mult * temporal_decay_weight
        txt_dharma_boost = round(raw_dharma_boost * eff_mult, 4)
        txt_artha_boost = round(raw_artha_boost * eff_mult, 4)
        txt_kama_boost = round(raw_kama_boost * eff_mult, 4)
        txt_bhaya_boost = round(raw_bhaya_boost * eff_mult, 4)
        txt_leak_penalty = round(raw_leak_penalty * eff_mult, 4)
        has_textual_trigger = (txt_dharma_boost + txt_artha_boost + txt_kama_boost + txt_bhaya_boost + txt_leak_penalty) > 0.0

        # 3. Determine Epistemic Grounding Tier & Attenuate Synthetic Defaults if Uncorroborated
        if has_explicit_inputs or claims_count > 0 or has_textual_trigger:
            telemetry_grounding = "EMPIRICAL_CORROBORATED"
            baseline_scale = 1.0
        elif is_fixture_mode:
            telemetry_grounding = "SCENARIO_FIXTURE_CALIBRATED"
            baseline_scale = 1.0
        else:
            # Zero claims, no explicit risk telemetry, not fixture mode -> attenuate static fallback baselines
            # so benign or unverified queries never manufacture false-positive espionage crises.
            telemetry_grounding = "UNCORROBORATED_BASELINE_LOW_SIGNAL"
            baseline_scale = 0.22

        # 4. Fourfold Upadha-Pariksha breakdown
        raw_dharma = max(
            cls._first_present(merged, "cultural_grayzone_vulnerability_index", "cultural_grayzone_hijack_probability", default=0.20) or 0.20,
            cls._first_present(merged, "cultural_heritage_and_sacrality_breach_score", default=0.18) or 0.18,
        )
        raw_artha = max(
            cls._first_present(merged, "trade_based_money_laundering_score", "bis_hidden_fx_swap_contagion_score", default=0.22) or 0.22,
            cls._first_present(merged, "oligarch_subordination_factor", "offshore_ubo_de_anonymizer_score", default=0.20) or 0.20,
        )
        raw_kama = max(
            cls._first_present(merged, "counter_intelligence_honeytrap_score", "sub_tactical_honeytrap_espionage_score", default=0.15) or 0.15,
            cls._first_present(merged, "transnational_semiconductor_kompromat_score", default=0.14) or 0.14,
        )
        raw_bhaya = max(
            cls._first_present(merged, "coercion_premium_score", "retaliation_threat_and_opsec_score", default=0.25) or 0.25,
            cls._first_present(merged, "institutional_lawfare_ofac_risk", "superpower_naval_coercion_brinkmanship_score", default=0.22) or 0.22,
        )

        # If calibrated only by text/explicit signal, ensure textual boost isn't overwhelmed or lost
        srm_weight = 1.0 if (is_fixture_mode or claims_count > 0 or has_explicit_inputs) else baseline_scale
        c_dharmopadha = cls._clamp01(eff_dharma_in if eff_dharma_in is not None else (raw_dharma * srm_weight + txt_dharma_boost))
        c_arthopadha = cls._clamp01(eff_artha_in if eff_artha_in is not None else (raw_artha * srm_weight + txt_artha_boost))
        c_kamopadha = cls._clamp01(eff_kama_in if eff_kama_in is not None else (raw_kama * srm_weight + txt_kama_boost))
        c_bhayopadha = cls._clamp01(eff_bhaya_in if eff_bhaya_in is not None else (raw_bhaya * srm_weight + txt_bhaya_boost))

        # 5. Mantra-Gupti & Deception Asymmetry
        raw_omission = cls._first_present(merged, "speech_omission_and_negative_space_score", "investigative_forensics_negative_space_score", default=0.35) or 0.35
        raw_leak = cls._first_present(merged, "media_intelligence_leak_timing_score", "adversary_timing_correlation_score", default=0.22) or 0.22
        raw_decep = max(
            cls._first_present(merged, "cognitive_deception_misdirection_score", "false_flag_narrative_deception_score", default=0.25) or 0.25,
            cls._first_present(merged, "speech_to_balance_sheet_divergence_score", "revealed_preference_divergence_score", default=0.24) or 0.24,
            (cls._first_present(merged, "predictive_semiotic_deconstruction_score", default=0.20) or 0.20) * 0.65,
        )
        raw_rev = max(
            cls._first_present(merged, "revealed_preference_divergence_score", "speech_to_balance_sheet_divergence_score", default=0.25) or 0.25,
            cls._first_present(merged, "speech_signal_divergence_score", default=0.22) or 0.22,
        )

        c_mantra_gupti = cls._clamp01(
            eff_gupti_in
            if eff_gupti_in is not None
            else (0.82 - (raw_leak * srm_weight * 0.35) - (raw_omission * srm_weight * 0.10) - txt_leak_penalty)
        )
        c_deception = cls._clamp01(
            eff_decep_in if eff_decep_in is not None else (raw_decep * srm_weight + min(0.35, negative_space_count * 0.08) + txt_leak_penalty)
        )
        c_rev_div = cls._clamp01(
            eff_rev_in if eff_rev_in is not None else (raw_rev * srm_weight + txt_artha_boost * 0.50)
        )

        # 6. Evaluate ChanakyaNeetiUpadhaIntegritySieve (returns compromise risk under `chanakya_upadha_integrity_score`)
        from ..lenses.civilizational import ChanakyaNeetiUpadhaIntegritySieve

        sieve_res = ChanakyaNeetiUpadhaIntegritySieve.evaluate(
            dharmopadha_vulnerability=c_dharmopadha,
            arthopadha_vulnerability=c_arthopadha,
            kamopadha_vulnerability=c_kamopadha,
            bhayopadha_vulnerability=c_bhayopadha,
            mantra_gupti_secrecy_index=c_mantra_gupti,
        )
        upadha_risk = cls._clamp01(sieve_res["chanakya_upadha_integrity_score"])
        upadha_integrity = round(max(0.0, min(1.0, 1.0 - upadha_risk)), 4)

        if telemetry_grounding == "UNCORROBORATED_BASELINE_LOW_SIGNAL":
            mantra_status = "UNVERIFIED_MANTRA_GUPTI" if c_mantra_gupti >= 0.65 else "GUARDED_COUNSEL"
        elif c_mantra_gupti >= 0.72:
            mantra_status = "AIRTIGHT_GUPTI"
        elif c_mantra_gupti >= 0.50:
            mantra_status = "GUARDED_COUNSEL"
        else:
            mantra_status = "LEAK_EXPOSED"

        upadha_breakdown = {
            "DHARMOPADHA": c_dharmopadha,
            "ARTHOPADHA": c_arthopadha,
            "KAMOPADHA": c_kamopadha,
            "BHAYOPADHA": c_bhayopadha,
        }
        dominant_upadha = max(upadha_breakdown, key=upadha_breakdown.get)

        # 7. Select Primary & Secondary Upaya from the 7-Upaya Matrix + Asana/Dhairya stance
        if telemetry_grounding == "UNCORROBORATED_BASELINE_LOW_SIGNAL":
            primary_upaya, secondary_upaya = "UPEKSHA", "SAMA"
            asana_stance = "SILENT_PREPARATION_ASANA"
        elif c_deception >= 0.55 and upadha_risk >= 0.65:
            primary_upaya, secondary_upaya = "BHEDA", "MAYA"
            asana_stance = "COVERT_FRACTURE_BHEDA"
        elif upadha_risk >= 0.75 and c_bhayopadha >= 0.55:
            primary_upaya, secondary_upaya = "DANDA", "INDRAJALA"
            asana_stance = "IRREVERSIBLE_STRIKE_DANDA"
        elif c_deception >= 0.50 and c_mantra_gupti >= 0.60:
            primary_upaya, secondary_upaya = "UPEKSHA", "MAYA"
            asana_stance = "ALLOW_OVERREACH_UPEKSHA"
        elif c_arthopadha >= 0.55:
            primary_upaya, secondary_upaya = "DANA", "BHEDA"
            asana_stance = "SILENT_PREPARATION_ASANA"
        elif c_dharmopadha >= 0.50:
            primary_upaya, secondary_upaya = "MAYA", "UPEKSHA"
            asana_stance = "ALLOW_OVERREACH_UPEKSHA"
        else:
            primary_upaya, secondary_upaya = "SAMA", "UPEKSHA"
            asana_stance = "SILENT_PREPARATION_ASANA"

        # 8. Mitra-vs-Amitra Insincerity & Ally Screening
        if telemetry_grounding == "UNCORROBORATED_BASELINE_LOW_SIGNAL":
            mitra_filter = "UNVERIFIED_REQUIRES_PRIMARY_EVIDENCE"
        elif (upadha_risk >= 0.65 and c_rev_div >= 0.40) or c_rev_div >= 0.62:
            mitra_filter = "HIDDEN_AMITRA_INSIDE_MITRA"
        elif upadha_risk >= 0.50 or c_rev_div >= 0.35 or c_arthopadha >= 0.45:
            mitra_filter = "TRANSACTIONAL_SATRAPA"
        else:
            mitra_filter = "APTAVARGA_VERIFIED_ALIGNMENT"

        # 9. Contextual Chanakya Neeti Sutras
        if telemetry_grounding == "UNCORROBORATED_BASELINE_LOW_SIGNAL":
            maxims = [cls._MAXIMS["FAIL_CLOSED_ASANA"], cls._MAXIMS["MANTRA_GUPTI"], cls._MAXIMS["UPADHA_VETTING"]]
        else:
            maxims = [cls._MAXIMS["MANTRA_GUPTI"], cls._MAXIMS["UPADHA_VETTING"]]
            if mitra_filter == "HIDDEN_AMITRA_INSIDE_MITRA":
                maxims.append(cls._MAXIMS["MITRA_AMITRA"])
            if primary_upaya == "BHEDA" or secondary_upaya == "BHEDA":
                maxims.append(cls._MAXIMS["BHEDA_FRACTURE"])
            elif primary_upaya == "DANDA":
                maxims.append(cls._MAXIMS["DANDA_DETERRENCE"])
            elif primary_upaya in ("MAYA", "INDRAJALA"):
                maxims.append(cls._MAXIMS["MAYA_PERCEPTION"])
            else:
                maxims.append(cls._MAXIMS["UPEKSHA_OVERREACH"])

        conf_pct = round(cls._clamp01(overall_confidence, 0.75) * 100.0, 1)
        if telemetry_grounding == "UNCORROBORATED_BASELINE_LOW_SIGNAL":
            optics_summary = (
                f"Chanakya Optics [{primary_upaya}/{secondary_upaya} | {asana_stance} | {telemetry_grounding}]: "
                f"No verified claims, metadata triggers, or hostile Upadhā evidence attested; suppressing synthetic lens defaults. "
                f"Baseline integrity {upadha_integrity:.2f} (risk {upadha_risk:.2f}), Mantra-Gupti {c_mantra_gupti:.2f} ({mantra_status}), "
                f"Filter: {mitra_filter} (confidence {conf_pct}%). Hold sovereign Āsana and gather primary corroboration before escalating."
            )
        else:
            optics_summary = (
                f"Chanakya Optics [{primary_upaya}/{secondary_upaya} | {asana_stance} | {telemetry_grounding}]: "
                f"Upadhā integrity {upadha_integrity:.2f} (compromise risk {upadha_risk:.2f}; dominant vector: {dominant_upadha}={upadha_breakdown[dominant_upadha]:.2f}), "
                f"Mantra-Gupti secrecy {c_mantra_gupti:.2f} ({mantra_status}), Coalition Filter: {mitra_filter} "
                f"(confidence {conf_pct}%). Look beneath polite surface theater for incentive capture, premature signal leakage, "
                f"and asymmetric leverage before committing sovereign action."
            )

        return {
            "telemetry_grounding": telemetry_grounding,
            "upadha_integrity_score": round(upadha_integrity, 4),
            "upadha_compromise_risk": round(upadha_risk, 4),
            "upadha_vulnerability_tier": (
                "UNVERIFIED_BASELINE_PENDING_EVIDENCE"
                if telemetry_grounding == "UNCORROBORATED_BASELINE_LOW_SIGNAL"
                else sieve_res["upadha_vulnerability_tier"]
            ),
            "dominant_upadha_vector": dominant_upadha,
            "upadha_breakdown": upadha_breakdown,
            "mantra_gupti_index": round(c_mantra_gupti, 4),
            "mantra_gupti_status": mantra_status,
            "deception_asymmetry_risk": round(c_deception, 4),
            "revealed_preference_divergence": round(c_rev_div, 4),
            "primary_upaya": primary_upaya,
            "secondary_upaya": secondary_upaya,
            "asana_dhairya_stance": asana_stance,
            "mitra_amitra_filter": mitra_filter,
            "is_upadha_compromise_detected": (
                False
                if telemetry_grounding == "UNCORROBORATED_BASELINE_LOW_SIGNAL"
                else bool(sieve_res["is_upadha_compromise_detected"])
            ),
            "chanakya_maxims_triggered": maxims,
            "optics_summary": optics_summary,
            "cultural_framework_regime": eff_regime,
            "cultural_regime_warnings": cultural_warnings,
            "behavioral_timescale": str(behavioral_timescale or "MEDIUM_COLLECTIVE").upper(),
            "temporal_decay_weight": temporal_decay_weight,
            "media_reflexivity_attenuated": media_reflexivity_attenuated,
            "reflexivity_multiplier": reflexivity_mult,
            "source_provenance_tag": source_tag,
            "canonical_owner": "ChanakyaOpticsEvaluator",
        }

    @classmethod
    def evaluate_from_report(cls, report: Any) -> Dict[str, Any]:
        """Extract canonical Chanakya Optics telemetry from a SummitAnalysisReport."""
        existing = getattr(report, "chanakya_optics", None)
        if isinstance(existing, dict) and existing.get("primary_upaya"):
            return existing

        event = getattr(report, "event", None)
        ev_title = getattr(event, "summit_name", getattr(event, "title", "")) or ""
        ev_desc = getattr(event, "communique_text", getattr(event, "description", "")) or ""
        ev_meta = getattr(event, "metadata", None) or {}
        srm = getattr(report, "strategic_resilience_matrix", None) or {}
        merged_hm: Dict[str, Any] = {}
        for le in getattr(report, "lens_evaluations", []) or []:
            hm = getattr(le, "hard_metrics", None)
            if isinstance(hm, dict):
                merged_hm.update(hm)

        is_fixture = bool(getattr(report, "country_ledgers", None) or getattr(report, "kinesic_forensics", None))
        neg_cnt = len(getattr(report, "negative_space_synopsis", []) or [])

        return cls.evaluate(
            narrative_context=f"{ev_title} {ev_desc}".strip(),
            strategic_resilience_matrix=srm,
            hard_metrics=merged_hm,
            explicit_metadata=ev_meta,
            is_fixture_mode=is_fixture,
            negative_space_count=neg_cnt,
            overall_confidence=float(getattr(report, "overall_confidence_score", 0.75) or 0.75),
        )


__all__ = ["ChanakyaOpticsEvaluator"]
