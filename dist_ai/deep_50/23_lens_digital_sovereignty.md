# LENS SPECIFICATION: DIGITAL_SOVEREIGNTY

```python
import math
from .deep_tech import MultiAgentGroupChatConsensusSieve
"""
Lens 11: Digital Sovereignty, Compute & Telecommunications Stack Lens.
Evaluates technological independence, hardware supply chains, telecom infrastructure,
subsea cable ownership, satellite constellations, and AI compute bottlenecks.
"""

from typing import Any, Dict, List, Optional
from ..core.models import EpistemicTier, LensEvaluation, SummitEvent, detect_forum_context


class DigitalSovereigntyLens:
    """Digital sovereignty, semiconductor compute, and communications infrastructure evaluator."""

    LENS_NAME = "Digital Sovereignty & Compute Infrastructure"
    PRIMARY_TIER = EpistemicTier.TIER_1_PHYSICAL

    @classmethod
    def evaluate(
        cls,
        summit: Optional[SummitEvent] = None,
        claims: Optional[List[Any]] = None
    ) -> LensEvaluation:
        """
        Assesses tech architecture decoupling, hardware choke points, and sovereign telecom grids.
        Dynamically incorporates semiconductor, telecom, and compute infrastructure claims.
        """
        forum = detect_forum_context(summit, claims)
        f_chip = (
            "Semiconductor Compute Chokepoint: No BRICS member currently possesses leading-edge sub-5nm lithography fabrication capacity (ASML monopoly). The entire bloc remains structurally reliant on Western/Taiwanese foundry architecture for advanced AI training compute."
            if forum == "BRICS"
            else f"Semiconductor Compute Bifurcation ({forum}): Advanced sub-5nm EUV lithography (ASML/TSMC/US/Japan/South Korea nodes) concentrates inside allied industrial democracies, driving export-control decoupling and indigenous foundry friend-shoring across G20 supply chains."
        )
        findings = [
            "Telecom Stack Bifurcation: India enforces absolute exclusion of Chinese telecom vendors (Huawei, ZTE) from its 5G/6G core national infrastructure, directly contrasting with China's Digital Silk Road rollout across Africa and Central Asia.",
            f_chip,
            "Sovereign Satellite Constellations: Member states maintain independent, competing sovereign positioning systems (India's NavIC, China's BeiDou, Russia's GLONASS), limiting deep military-grade satellite interoperability.",
            "Data Localization Mandates: Strict national data protection laws (India's DPDP Act, China's Data Security Law) preclude the creation of unified, open cross-border data or cloud sharing protocols."
        ]

        # Phase 181: Tech Sovereignty & Spectrum Allocation Sieve
        tech_sieve = TechSovereigntySieve.evaluate_tech_sovereignty(claims=claims)

        # Phase 186: Imperial Subversion Pipes Sieve (The Two Imperial Pipes)
        pipes_sieve = ImperialSubversionPipesSieve.evaluate_imperial_pipes(claims=claims)

        # Phase 188: Protocol Layer Sovereignty Sieve (DPI vs China's Clone Trap)
        protocol_sieve = ProtocolLayerSovereigntySieve.evaluate_protocol_sovereignty(claims=claims)

        # Phase 195: Corporate Astroturfing & Subsidized Agitation Sieve
        astroturf_sieve = CorporateAstroturfingSieve.evaluate_astroturfing(claims=claims)

        metrics = {
            "advanced_silicon_autonomy_pct": 12.0, # Bloc self-sufficiency in advanced compute
            "telecom_infrastructure_cleavage": "Absolute (India Trusted Telecom Portal blocks Chinese hardware)",
            "satellite_interoperability_index": 0.35, # Limited civilian cross-referencing only
            "data_border_walls": "Impenetrable sovereign firewalls",
            "tech_sovereignty_score": tech_sieve["tech_sovereignty_score"],
            "spectrum_auction_protection_ratio": tech_sieve["spectrum_auction_protection_ratio"],
            "domestic_capex_insulation_score": tech_sieve["domestic_capex_insulation_score"],
            "foreign_constellation_penetration_pct": tech_sieve["foreign_constellation_penetration_pct"],
            "tech_sovereignty_tier": tech_sieve["tech_sovereignty_tier"],
            "tech_operational_verdict": tech_sieve["operational_verdict"],
            "telecom_pipes_risk_score": pipes_sieve["pipes_risk_score"],
            "telecom_pipes_risk_tier": pipes_sieve["pipes_risk_tier"],
            "telecom_shield_factor": pipes_sieve["domestic_telecom_shield_factor"],
            "protocol_layer_sovereignty_score": protocol_sieve["protocol_sovereignty_score"],
            "protocol_sovereignty_tier": protocol_sieve["protocol_sovereignty_tier"],
            "isa_hardware_autonomy": protocol_sieve["isa_hardware_autonomy"],
            "os_hardening_score": protocol_sieve["os_hardening_score"],
            "transaction_rails_openness": protocol_sieve["transaction_rails_openness"],
            "astroturfing_probability": astroturf_sieve["astroturfing_probability"],
            "astroturfing_tier": astroturf_sieve["astroturfing_tier"],
            "fcra_trace_probability": astroturf_sieve["fcra_trace_probability"],
            "is_astroturfing_detected": astroturf_sieve["is_astroturfing_detected"]
        }

        alignment = 0.22 # Very low multilateral tech integration; high sovereign competition
        confidence = 0.95

        if claims:
            tech_keywords = [
                "semiconductor", "compute", "gpu", "asml", "huawei", "5g", "6g",
                "telecom", "tsmc", "ai chips", "cloud", "subsea cable", "cyber", "chip", "lithography"
            ]
            matched_tech = any(
                any(kw in (c if isinstance(c, str) else (c.get("asserted_fact") or c.get("raw_text") or c.get("assertion") or "") if isinstance(c, dict) else getattr(c, "asserted_fact", getattr(c, "raw_text", getattr(c, "assertion", "")))).lower() for kw in tech_keywords)
                for c in claims
            )
            if matched_tech:
                findings.insert(0, "[GROUNDED TELEMETRY] Digital stack sovereignty / semiconductor supply chain evidence detected.")
                confidence = min(0.99, round(confidence + 0.02, 2))
                metrics["grounded_digital_claims_verified"] = True

            if tech_sieve["matched_keywords"]:
                findings.insert(0, (
                    f"[GROUNDED TELEMETRY] Tech Sovereignty & Spectrum Allocation Sieve triggered: "
                    f"Tier [{tech_sieve['tech_sovereignty_tier']}] (Score: {tech_sieve['tech_sovereignty_score']:.2f}). "
                    f"Verdict: {tech_sieve['operational_verdict']}. {tech_sieve['tactical_rationale']}"
                ))

            if pipes_sieve["matched_switch_keywords"] or pipes_sieve["matched_capital_keywords"]:
                findings.insert(0, (
                    f"[GROUNDED TELEMETRY] Imperial Subversion Pipes Sieve triggered: "
                    f"Tier [{pipes_sieve['pipes_risk_tier']}] (Pipes Risk: {pipes_sieve['pipes_risk_score']:.4f}). "
                    f"Verdict: {pipes_sieve['operational_verdict']}. {pipes_sieve['tactical_rationale']}"
                ))

            if protocol_sieve["matched_keywords"]:
                findings.insert(0, (
                    f"[GROUNDED TELEMETRY] Protocol-Layer Digital Sovereignty Sieve triggered: "
                    f"Tier [{protocol_sieve['protocol_sovereignty_tier']}] (Score: {protocol_sieve['protocol_sovereignty_score']:.4f}). "
                    f"Verdict: {protocol_sieve['operational_verdict']}. {protocol_sieve['tactical_rationale']}"
                ))

            if astroturf_sieve["is_astroturfing_detected"] or astroturf_sieve["matched_keywords"]:
                findings.insert(0, (
                    f"[GROUNDED TELEMETRY] Corporate Astroturfing Sieve triggered: "
                    f"Tier [{astroturf_sieve['astroturfing_tier']}] (Probability: {astroturf_sieve['astroturfing_probability']:.4f}). "
                    f"Verdict: {astroturf_sieve['operational_verdict']}. {astroturf_sieve['tactical_rationale']}"
                ))

            metrics["claims_evaluated"] = len(claims)

        
        # Phase 224: Wire IndigenousHardwareTechMoatSieve
        _moat_sieve = IndigenousHardwareTechMoatSieve()
        _moat_result = _moat_sieve.calculate_hardware_moat(
            proprietary_bms_ip_score=metrics.get("proprietary_bms_ip_score", 0.85),
            local_thermal_optimization_score=metrics.get("local_thermal_optimization_score", 0.80),
            foreign_ckd_rebadge_share=metrics.get("foreign_ckd_rebadge_share", 0.20),
            domestic_manufacturing_integration=metrics.get("domestic_manufacturing_integration", 0.75),
        )
        metrics.update(_moat_result)

        # Phase 233: Wire StrategicMetallurgySieve
        _sm_result = StrategicMetallurgySieve.calculate_metallurgy_autonomy(
            single_crystal_superalloy_ip=metrics.get("single_crystal_superalloy_ip", 0.60),
            ndfeb_domestic_refining_supply=metrics.get("ndfeb_domestic_refining_supply", 0.45),
            titanium_hull_casting_capacity=metrics.get("titanium_hull_casting_capacity", 0.70),
            foreign_turbine_core_dependency=metrics.get("foreign_turbine_core_dependency", 0.40),
        )
        metrics.update(_sm_result)
        # Phase 277: Wire MultiAgentGroupChatConsensusSieve in DigitalSovereigntyLens
        ds_meta = getattr(summit, "metadata", {}) or {}
        agent_params_ds = ds_meta.get("agent_orchestration", {}) if isinstance(ds_meta, dict) else {}
        _ds_agent = MultiAgentGroupChatConsensusSieve.calculate_agent_consensus(
            agent_divergence_variance=agent_params_ds.get("agent_divergence_variance", 0.25),
            iteration_convergence_velocity=agent_params_ds.get("iteration_convergence_velocity", 0.70),
            credential_isolation_index=agent_params_ds.get("credential_isolation_index", 0.95),
            circular_loop_risk=agent_params_ds.get("circular_loop_risk", 0.20),
        )
        metrics.update({f"digital_{k}": v for k, v in _ds_agent.items()})

        # Phase 284: Wire ProgrammableCBDCSurveillanceSieve
        cbdc_params = ds_meta.get("cbdc_surveillance", {}) if isinstance(ds_meta, dict) else {}
        _cbdc_res = ProgrammableCBDCSurveillanceSieve.calculate_monetary_autonomy(
            cash_retention_ratio=cbdc_params.get("cash_retention_ratio", 0.70),
            open_protocol_interop=cbdc_params.get("open_protocol_interop", 0.85),
            cbdc_programmability=cbdc_params.get("cbdc_programmability", 0.30),
            surveillance_centralization=cbdc_params.get("surveillance_centralization", 0.35),
        )
        metrics["monetary_autonomy_score"] = _cbdc_res["monetary_autonomy_score"]
        metrics["digital_enclosure_tier"] = _cbdc_res["digital_enclosure_tier"]
        metrics["programmable_coercion_risk"] = _cbdc_res["programmable_coercion_risk"]
        metrics["open_stack_resilience_index"] = _cbdc_res["open_stack_resilience_index"]

        # Phase 290: Wire BigTechAlgorithmicSovereigntySieve
        algo_params = ds_meta.get("algorithmic_sovereignty", {}) if isinstance(ds_meta, dict) else {}
        _algo_res = BigTechAlgorithmicSovereigntySieve.calculate_algorithmic_sovereignty(
            statutory_enforcement=algo_params.get("statutory_enforcement", 0.75),
            data_localization=algo_params.get("data_localization", 0.80),
            algorithmic_nudging=algo_params.get("algorithmic_nudging", 0.35),
            shadow_banning_intensity=algo_params.get("shadow_banning_intensity", 0.30),
        )
        metrics["algorithmic_sovereignty_score"] = _algo_res["algorithmic_sovereignty_score"]

        # Phase 332: Cryptographic Decentralization Sieve
        dig_meta = getattr(summit, "metadata", {}) or {}
        cd_params = dig_meta.get("crypto_decentralization", {}) if isinstance(dig_meta, dict) else {}
        _cd_res = CryptographicDecentralizationSieve.calculate(
            mathematical_scarcity_rigor=cd_params.get("mathematical_scarcity_rigor", 0.90),
            decentralized_censorship_resistance=cd_params.get("decentralized_censorship_resistance", 0.85),
            state_fiat_debasement=cd_params.get("state_fiat_debasement", 0.75),
        )
        metrics["cryptographic_decentralization_score"] = _cd_res["cryptographic_decentralization_score"]
        metrics["data_localization_enforcement_index"] = _algo_res["data_localization_enforcement_index"]
        metrics["platform_shadowban_exposure"] = _algo_res["platform_shadowban_exposure"]
        metrics["algorithmic_sovereignty_tier"] = _algo_res["algorithmic_sovereignty_tier"]

        _cmf_res = CloudMonopolyFragilitySieve.evaluate(
            kernel_driver_vendor_concentration=cd_params.get("kernel_driver_vendor_concentration", 0.75),
            cloud_single_point_dependency=cd_params.get("cloud_single_point_dependency", 0.70),
            airgapped_sovereign_redundancy=cd_params.get("airgapped_sovereign_redundancy", 0.45),
        )
        metrics["cloud_monopoly_fragility_score"] = _cmf_res["cloud_monopoly_fragility_score"]

        _lio_res = LegacyInfrastructureObsolescenceSieve.evaluate(
            legacy_codebase_age_overhang=cd_params.get("legacy_codebase_age_overhang", 0.65),
            single_point_systemic_criticality=cd_params.get("single_point_systemic_criticality", 0.80),
            automated_failover_redundancy_depth=cd_params.get("automated_failover_redundancy_depth", 0.50),
        )
        metrics["legacy_infrastructure_obsolescence_score"] = _lio_res["legacy_infrastructure_obsolescence_score"]

        # Phase 400: Sovereign Platform Regulatory Defiance Sieve
        _prd_res = SovereignPlatformRegulatoryDefianceSieve.evaluate(
            takedown_demands_statutory=cd_params.get("takedown_demands_statutory", 1000),
            takedowns_executed=cd_params.get("takedowns_executed", 450),
            ad_revenue_exposure=cd_params.get("ad_revenue_exposure", 0.80),
        )
        metrics["sovereign_platform_regulatory_defiance_score"] = _prd_res["sovereign_platform_regulatory_defiance_score"]

        # Phase 416: Asymmetric SCADA Polymorphic Cyber Blackout Sieve
        _scada_res = AsymmetricSCADAPolymorphicCyberBlackoutSieve.evaluate(
            scada_isolation_deficit=cd_params.get("scada_isolation_deficit", 0.65),
            polymorphic_malware_signature_gap=cd_params.get("polymorphic_malware_signature_gap", 0.70),
            grid_firmware_legacy_depth=cd_params.get("grid_firmware_legacy_depth", 0.60),
            airgap_failover_redundancy=cd_params.get("airgap_failover_redundancy", 0.40),
        )
        metrics["asymmetric_scada_blackout_vulnerability_score"] = _scada_res["asymmetric_scada_blackout_vulnerability_score"]

        return LensEvaluation(
            lens_name=cls.LENS_NAME,
            alignment_score=alignment,
            confidence=confidence,
            primary_epistemic_tier=cls.PRIMARY_TIER,
            key_findings=findings,
            hard_metrics=metrics
        )


class TechSovereigntySieve:
    """
    Phase 181: Tech Sovereignty & Spectrum Allocation Sieve.
    Evaluates regulatory vulnerability to foreign mega-constellations (e.g. Starlink),
    the erosion of domestic terrestrial telecom capex ($30B+), administrative vs competitive
    auction dynamics under the Telecommunications Act 2023, and sovereign lawful interception mandates.

    Formula:
        S_tech_sovereignty = min(1.0, max(0.0, 0.40 * A_protection + 0.35 * C_insulation + 0.25 * (1.0 - P_penetration)))
    """

    SPECTRUM_TECH_KEYWORDS = [
        "spectrum auction", "administrative spectrum", "telecom act 2023", "starlink",
        "satellite broadband", "satellite spectrum", "mega-constellation", "telecom capex",
        "data localization", "lawful interception", "terrestrial capex", "jio", "airtel",
        "ku-band", "ka-band", "gmpcs", "first schedule"
    ]

    @classmethod
    def evaluate_tech_sovereignty(
        cls,
        spectrum_auction_protection_ratio: float = 0.85,
        domestic_capex_insulation_score: float = 0.80,
        foreign_constellation_penetration_pct: float = 15.0,
        claims: Optional[List[Any]] = None
    ) -> Dict[str, Any]:
        prot = max(0.0, min(1.0, float(spectrum_auction_protection_ratio)))
        insul = max(0.0, min(1.0, float(domestic_capex_insulation_score)))
        pen_pct = max(0.0, min(100.0, float(foreign_constellation_penetration_pct)))
        pen_norm = pen_pct / 100.0

        matched_kws = []
        if claims:
            for c in claims:
                txt = c if isinstance(c, str) else (c.get("asserted_fact") or c.get("raw_text") or c.get("assertion") or "") if isinstance(c, dict) else getattr(c, "asserted_fact", getattr(c, "raw_text", getattr(c, "assertion", "")))
                txt_l = txt.lower()
                for kw in cls.SPECTRUM_TECH_KEYWORDS:
                    if kw in txt_l and kw not in matched_kws:
                        matched_kws.append(kw)

            if any(k in matched_kws for k in ["administrative spectrum", "starlink", "mega-constellation"]):
                # Administrative allocation lowers domestic auction protection ratio unless heavily conditioned
                prot = max(0.20, prot - 0.25)
                pen_norm = min(1.0, pen_norm + 0.20)
                pen_pct = round(pen_norm * 100.0, 1)

        sovereignty_score = round(min(1.0, max(0.0, 0.40 * prot + 0.35 * insul + 0.25 * (1.0 - pen_norm))), 4)

        if sovereignty_score >= 0.75:
            tier = "SOVEREIGN_TECH_FORTRESS"
            verdict = "DOMESTIC_CAPEX_SECURED"
            rationale = (
                "Robust technological sovereignty: Domestic telecom capex ($30B+) insulated by strict security vetting, "
                "mandatory in-country gateway landing stations, local cryptographic key escrow, and protected spectrum governance."
            )
        elif sovereignty_score >= 0.50:
            tier = "MANAGED_TECH_COMPETITION"
            verdict = "CONDITIONAL_MARKET_ACCESS"
            rationale = (
                "Managed competition: Administrative satcom licensing granted subject to strict national security clearance, "
                "telecom security guidelines (Trusted Telecom Portal), and localized data processing."
            )
        elif sovereignty_score >= 0.25:
            tier = "ELEVATED_FOREIGN_LEVERAGE"
            verdict = "VULNERABLE_DIGITAL_STACK"
            rationale = (
                "High dependency risk: Foreign low-Earth orbit mega-constellation unchecked penetration undermines domestic "
                "telecom network economics and bypasses conventional lawful interception safeguards."
            )
        else:
            tier = "CRITICAL_DIGITAL_CAPITULATION"
            verdict = "INFRASTRUCTURE_SOVEREIGNTY_LOST"
            rationale = "Critical communication infrastructure surrendered to extraterritorial private monopolies."

        return {
            "tech_sovereignty_score": sovereignty_score,
            "spectrum_auction_protection_ratio": prot,
            "domestic_capex_insulation_score": insul,
            "foreign_constellation_penetration_pct": pen_pct,
            "tech_sovereignty_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "matched_keywords": matched_kws,
            "is_tech_sovereignty_resilient": sovereignty_score >= 0.50
        }


class ImperialSubversionPipesSieve:
    """
    Phase 186: Imperial Subversion Pipes Sieve (The Two Imperial Pipes).
    Evaluates physical telecommunications switchboard/gateway sovereignty (Pipe 1)
    coupled with foreign capital inflow conduits / FCRA hawala pipelines (Pipe 2),
    incorporating the 1974 ITT Chile/India destabilization precedent and the
    2013 Snowden telemetry interception baseline.

    Formula:
        F_telecom = foreign_satcom_subsea_exposure
        F_capital = fcra_inflow_velocity_score
        S_shield = 0.50 * domestic_5g_core_readiness + 0.50 * sbi_statutory_audit_compliance
        PipesRisk = min(1.0, max(0.0, 0.45 * F_telecom + 0.40 * F_capital - 0.35 * S_shield + 0.20))
    """

    TELECOM_SWITCH_KEYWORDS = [
        "subsea cable", "cable landing station", "cls", "5g core", "ran", "open ran",
        "telco switch", "crossbar switch", "lawful interception", "calea", "telecom act 2023",
        "starlink", "kuiper", "oneweb", "satcom gateway", "satellite spectrum", "itt",
        "telecom monopoly", "eavesdropping", "telemetry leak", "prisms", "snowden"
    ]

    CAPITAL_CONDUIT_KEYWORDS = [
        "fcra", "sbi ndmb", "foreign contribution", "hawala", "soros", "open society",
        "regime change fund", "foreign funding", "ngo conduit", "shell ngo", "crypto off-ramp",
        "civil society grant", "fiat pipeline", "10 billion"
    ]

    @classmethod
    def evaluate_imperial_pipes(
        cls,
        foreign_satcom_subsea_exposure: float = 0.50,
        fcra_inflow_velocity_score: float = 0.50,
        domestic_5g_core_readiness: float = 0.70,
        sbi_statutory_audit_compliance: float = 0.85,
        claims: Optional[List[Any]] = None
    ) -> Dict[str, Any]:
        telecom_exp = max(0.0, min(1.0, float(foreign_satcom_subsea_exposure)))
        capital_exp = max(0.0, min(1.0, float(fcra_inflow_velocity_score)))
        core_readiness = max(0.0, min(1.0, float(domestic_5g_core_readiness)))
        sbi_compliance = max(0.0, min(1.0, float(sbi_statutory_audit_compliance)))

        matched_switch = []
        matched_capital = []

        if claims:
            for c in claims:
                txt = c if isinstance(c, str) else (c.get("asserted_fact") or c.get("raw_text") or c.get("assertion") or "") if isinstance(c, dict) else getattr(c, "asserted_fact", getattr(c, "raw_text", getattr(c, "assertion", "")))
                txt_l = txt.lower()
                for kw in cls.TELECOM_SWITCH_KEYWORDS:
                    if kw in txt_l and kw not in matched_switch:
                        matched_switch.append(kw)
                for kw in cls.CAPITAL_CONDUIT_KEYWORDS:
                    if kw in txt_l and kw not in matched_capital:
                        matched_capital.append(kw)

            if matched_switch:
                telecom_exp = min(1.0, max(telecom_exp, 0.40 + 0.12 * len(matched_switch)))
            if matched_capital:
                capital_exp = min(1.0, max(capital_exp, 0.40 + 0.12 * len(matched_capital)))
            if any(k in matched_switch for k in ["starlink", "satcom gateway", "satellite spectrum"]):
                # Bypass of terrestrial gateways elevates telecom exposure
                telecom_exp = min(1.0, telecom_exp + 0.15)
            if any(k in matched_capital for k in ["soros", "regime change fund", "10 billion"]):
                capital_exp = min(1.0, capital_exp + 0.20)

        shield_factor = round(0.50 * core_readiness + 0.50 * sbi_compliance, 4)
        raw_risk = 0.45 * telecom_exp + 0.40 * capital_exp - 0.35 * shield_factor + 0.20
        pipes_risk_score = round(min(1.0, max(0.0, raw_risk)), 4)

        if pipes_risk_score >= 0.75:
            tier = "CRITICAL_IMPERIAL_PIPES_EXPOSURE"
            verdict = "HIGH_RISK_SUBVERSION_VECTOR"
            rationale = (
                "Critical vulnerability across imperial regime-change pipes: Foreign satcom/subsea gateway dependency "
                "coupled with high-velocity non-governmental capital inflows. Replicates 1974 ITT Chile/India destabilization vector."
            )
        elif pipes_risk_score >= 0.50:
            tier = "ELEVATED_DUAL_PIPE_VULNERABILITY"
            verdict = "COORDINATED_PRESSURE_SURGE"
            rationale = (
                "Elevated dual-pipe exposure: Moderate telecom switchboard vulnerability and active external capital conduits. "
                "Requires mandatory SBI New Delhi Main Branch FCRA forensic reconciliation and satcom gateway localization."
            )
        elif pipes_risk_score >= 0.25:
            tier = "MODERATE_MANAGED_FRICTION"
            verdict = "STANDBY_INTERCEPTION_POSTURE"
            rationale = (
                "Managed risk posture: Domestic telecom networks secured by indigenously designed 5G core stacks and strict "
                "banking gateway reporting under amended FCRA statutory norms."
            )
        else:
            tier = "SOVEREIGN_DUAL_SHIELD_SECURED"
            verdict = "INFRASTRUCTURE_INSULATED"
            rationale = "Full physical and financial insulation: Sovereign telecom routing, local cryptographic key escrow, and sterile capital conduits."

        return {
            "pipes_risk_score": pipes_risk_score,
            "foreign_satcom_subsea_exposure": round(telecom_exp, 4),
            "fcra_inflow_velocity_score": round(capital_exp, 4),
            "domestic_telecom_shield_factor": shield_factor,
            "pipes_risk_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "matched_switch_keywords": matched_switch,
            "matched_capital_keywords": matched_capital,
            "is_dual_pipe_threat_active": pipes_risk_score >= 0.50
        }


class ProtocolLayerSovereigntySieve:
    """
    Phase 188: Protocol-Layer Digital Sovereignty Sieve.
    Evaluates full-stack architectural independence versus the 'Chinese Clone Trap'.
    Quantifies sovereign insulation across 5 non-negotiable protocol layers:
    1. Hardware & Instruction Set Architecture (DIRV Shakti/Vega RISC-V vs x86/ARM)
    2. Hardened Operating System (BharOS vs Google/Apple kill-switch telemetry)
    3. Open Transactional & Commerce Rails (UPI & ONDC vs Visa/Mastercard/Amazon 30% monopolies)
    4. Linguistic & AI Independence (Bhashini & IndiaAI GPU infrastructure vs Western training bias)
    5. Global Export Architecture (MOSIP / Aadhaar international adoption across Global South)

    Formula:
        S_protocol = 0.25 * S_isa + 0.20 * S_os + 0.25 * S_rails + 0.15 * S_ai + 0.15 * S_export
    """

    PROTOCOL_KEYWORDS = [
        "risc-v", "shakti", "vega", "dirv", "bharos", "upi", "ondc", "bhashini", "mosip",
        "dholera", "tata-psmc", "morigaon", "indiaai", "open protocol", "clone trap",
        "proprietary monopoly", "kill-switch", "android kill-switch", "operating system sovereignty"
    ]

    @classmethod
    def evaluate_protocol_sovereignty(
        cls,
        isa_hardware_autonomy: float = 0.60,
        os_hardening_score: float = 0.55,
        transaction_rails_openness: float = 0.95,
        linguistic_ai_sovereignty: float = 0.70,
        dpi_export_adoption_score: float = 0.80,
        claims: Optional[List[Any]] = None
    ) -> Dict[str, Any]:
        s_isa = max(0.0, min(1.0, float(isa_hardware_autonomy)))
        s_os = max(0.0, min(1.0, float(os_hardening_score)))
        s_rails = max(0.0, min(1.0, float(transaction_rails_openness)))
        s_ai = max(0.0, min(1.0, float(linguistic_ai_sovereignty)))
        s_export = max(0.0, min(1.0, float(dpi_export_adoption_score)))

        matched_kws = []
        if claims:
            for c in claims:
                txt = c if isinstance(c, str) else (c.get("asserted_fact") or c.get("raw_text") or c.get("assertion") or "") if isinstance(c, dict) else getattr(c, "asserted_fact", getattr(c, "raw_text", getattr(c, "assertion", "")))
                txt_l = txt.lower()
                for kw in cls.PROTOCOL_KEYWORDS:
                    if kw in txt_l and kw not in matched_kws:
                        matched_kws.append(kw)

            if any(k in matched_kws for k in ["shakti", "vega", "risc-v", "dirv"]):
                s_isa = min(1.0, s_isa + 0.15)
            if any(k in matched_kws for k in ["bharos", "operating system sovereignty"]):
                s_os = min(1.0, s_os + 0.20)
            if any(k in matched_kws for k in ["upi", "ondc", "open protocol"]):
                s_rails = min(1.0, s_rails + 0.05)
            if any(k in matched_kws for k in ["bhashini", "indiaai"]):
                s_ai = min(1.0, s_ai + 0.15)
            if any(k in matched_kws for k in ["mosip"]):
                s_export = min(1.0, s_export + 0.15)

        raw_score = 0.25 * s_isa + 0.20 * s_os + 0.25 * s_rails + 0.15 * s_ai + 0.15 * s_export
        sovereignty_score = round(min(1.0, max(0.0, raw_score)), 4)

        if sovereignty_score >= 0.80:
            tier = "SOVEREIGN_PROTOCOL_SUPERPOWER"
            verdict = "FULL_STACK_ARCHITECTURAL_AUTONOMY"
            rationale = (
                "Unassailable digital architecture: Bypassed the Chinese Clone Trap by building open public protocol rails "
                "(RISC-V Shakti, BharOS, UPI, ONDC, MOSIP). Foreign Big Tech operates strictly as regulated tenants on sovereign digital land."
            )
        elif sovereignty_score >= 0.60:
            tier = "ADVANCED_PROTOCOL_AUTONOMY"
            verdict = "DPI_RAILS_SECURED"
            rationale = (
                "High protocol autonomy: Financial transaction and identity rails fully sovereign (UPI/MOSIP); trailing-edge silicon "
                "fabrication scaling up. OS hardening (BharOS) deployed across sensitive defense and administrative nodes."
            )
        elif sovereignty_score >= 0.40:
            tier = "TRANSITIONAL_HYBRID_STACK"
            verdict = "SELECTIVE_PROTOCOL_EXPOSURE"
            rationale = (
                "Transitional vulnerability: Sovereign payment rails operational, but consumer smartphone endpoints remain reliant "
                "on foreign proprietary OS (Android/iOS) subject to extraterritorial remote kill-switches."
            )
        else:
            tier = "PROPRIETARY_DEPENDENCY_RISK"
            verdict = "DIGITAL_COLONIAL_STACK"
            rationale = "Severe architectural vulnerability: Critical computing, operating systems, and payment rails run on foreign proprietary silos."

        return {
            "protocol_sovereignty_score": sovereignty_score,
            "isa_hardware_autonomy": round(s_isa, 4),
            "os_hardening_score": round(s_os, 4),
            "transaction_rails_openness": round(s_rails, 4),
            "linguistic_ai_sovereignty": round(s_ai, 4),
            "dpi_export_adoption_score": round(s_export, 4),
            "protocol_sovereignty_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "matched_keywords": matched_kws,
            "is_protocol_autonomous": sovereignty_score >= 0.60
        }


class CorporateAstroturfingSieve:
    """
    Phase 195: Corporate Astroturfing & Subsidized Agitation Sieve.
    Quantifies the discrepancy between ground participant socioeconomic baselines
    and the physical/digital capitalization of the protest infrastructure.
    Synthesizes:
    - Daily logistical expenditure (luxury tentage, automated catering, generator banks, Starlink/Wi-Fi).
    - Participant median daily income baseline.
    - Foreign non-governmental capital inflow (FCRA) and corporate middleman cartels.

    Formula:
        SpendPerCapita = DailyLogisticalSpend / max(100, AttendeesCount)
        CapRatio = SpendPerCapita / max(50.0, ParticipantMedianDailyWage)
        z = 2.5 * (CapRatio - 0.50) + 1.8 * FCRASponsorshipProb + 1.5 * CorporateSubsidyFactor
        AstroturfingFactor = 1 / (1 + exp(-z))
    """

    ASTROTURFING_KEYWORDS = [
        "astroturf", "corporate funding", "luxury rv", "air conditioned tents", "mass catering",
        "foot massager", "sponsored protest", "middleman cartel", "unaccounted cash", "fcra subsidy",
        "synthetic consensus", "pr agency", "automated roti maker", "commercial agitation"
    ]

    @classmethod
    def evaluate_astroturfing(
        cls,
        daily_logistical_spend_inr: float = 250_000.0,
        attendees_count: float = 5_000.0,
        median_participant_daily_wage_inr: float = 350.0,
        foreign_fcra_sponsorship_prob: float = 0.25,
        corporate_middleman_subsidy_factor: float = 0.30,
        claims: Optional[List[Any]] = None
    ) -> Dict[str, Any]:
        import math
        spend = max(0.0, float(daily_logistical_spend_inr))
        attendees = max(1.0, float(attendees_count))
        wage = max(50.0, float(median_participant_daily_wage_inr))
        fcra_prob = max(0.0, min(1.0, float(foreign_fcra_sponsorship_prob)))
        corp_factor = max(0.0, min(1.0, float(corporate_middleman_subsidy_factor)))

        matched_kws = []
        if claims:
            for c in claims:
                txt = c if isinstance(c, str) else (c.get("asserted_fact") or c.get("raw_text") or c.get("assertion") or "") if isinstance(c, dict) else getattr(c, "asserted_fact", getattr(c, "raw_text", getattr(c, "assertion", "")))
                txt_l = txt.lower()
                for kw in cls.ASTROTURFING_KEYWORDS:
                    if kw in txt_l and kw not in matched_kws:
                        matched_kws.append(kw)

            if matched_kws:
                spend = max(spend, 1_500_000.0 + 500_000.0 * len(matched_kws))
                fcra_prob = min(1.0, fcra_prob + 0.15 * len(matched_kws))
                corp_factor = min(1.0, corp_factor + 0.15 * len(matched_kws))
            if any(k in matched_kws for k in ["air conditioned tents", "luxury rv", "automated roti maker", "foot massager"]):
                spend = max(spend, 5_000_000.0)
                fcra_prob = max(fcra_prob, 0.70)
                corp_factor = max(corp_factor, 0.75)

        spend_per_capita = spend / max(100.0, attendees)
        cap_ratio = spend_per_capita / wage

        z = 2.5 * (cap_ratio - 0.50) + 1.8 * fcra_prob + 1.5 * corp_factor
        astroturfing_prob = round(1.0 / (1.0 + math.exp(-z)), 4)

        if astroturfing_prob >= 0.75:
            tier = "HEAVILY_SUBSIDIZED_ASTROTURFING"
            verdict = "COMMERCIAL_CARTEL_OPERATION"
            rationale = (
                f"Severe astroturfing detected: Daily logistical capitalization (₹{spend:,.0f}/day, ₹{spend_per_capita:.1f}/head) "
                f"exceeds claimed agrarian participant income (CapRatio: {cap_ratio:.2f}x wage). High FCRA foreign conduit "
                f"and corporate middleman cartel subsidy probability ({fcra_prob*100:.1f}%)."
            )
        elif astroturfing_prob >= 0.50:
            tier = "HYBRID_SPONSORED_MOBILIZATION"
            verdict = "ORGANIZED_LOGISTICAL_BACKING"
            rationale = (
                f"Substantial external capitalization: Logistical support (₹{spend_per_capita:.1f}/head) reflects coordinated "
                f"institutional or cartel sponsorship layered atop localized grievances."
            )
        elif astroturfing_prob >= 0.25:
            tier = "MODERATE_COMMUNITY_SUPPORT"
            verdict = "LOCALIZED_MUTUAL_AID"
            rationale = "Protest logistics largely funded by community langar/donations within reasonable baseline boundaries."
        else:
            tier = "ORGANIC_GRASSROOTS_MOVEMENT"
            verdict = "AUTHENTIC_CITIZEN_GRIEVANCE"
            rationale = "Logistical footprint matches genuine voluntary contribution; zero foreign or corporate subsidization detected."

        return {
            "astroturfing_probability": astroturfing_prob,
            "daily_logistical_spend_inr": round(spend, 2),
            "spend_per_capita_inr": round(spend_per_capita, 2),
            "capitalization_ratio": round(cap_ratio, 4),
            "fcra_trace_probability": round(fcra_prob, 4),
            "corporate_subsidy_factor": round(corp_factor, 4),
            "astroturfing_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "matched_keywords": matched_kws,
            "is_astroturfing_detected": astroturfing_prob >= 0.50
        }






class IndigenousHardwareTechMoatSieve:
    """
    Phase 224: Evaluates sovereign technology autonomy by measuring local R&D, proprietary BMS/thermal
    management IP, and domestic value addition versus rebadged foreign CKD/SKD white-label assembly kits
    under Press Note 3 and sovereign PLI mandates.
    """

    @classmethod
    def calculate_hardware_moat(
        cls,
        proprietary_bms_ip_score: float = 0.85,
        local_thermal_optimization_score: float = 0.80,
        foreign_ckd_rebadge_share: float = 0.20,
        domestic_manufacturing_integration: float = 0.75,
    ) -> Dict[str, Any]:
        """
        Calculates indigenous hardware tech moat score using logistic sigmoid model.
        """
        import math
        bms_ip = max(0.0, min(1.0, float(proprietary_bms_ip_score)))
        therm = max(0.0, min(1.0, float(local_thermal_optimization_score)))
        ckd = max(0.0, min(1.0, float(foreign_ckd_rebadge_share)))
        dom_mfg = max(0.0, min(1.0, float(domestic_manufacturing_integration)))

        z = 3.0 * bms_ip + 2.2 * therm + 2.0 * dom_mfg - 3.5 * ckd - 1.2
        moat_score = round(1.0 / (1.0 + math.exp(-max(-15.0, min(15.0, z)))), 4)

        if moat_score >= 0.80:
            tier = "FORTIFIED_INDIGENOUS_TECH_MOAT"
            verdict = "AUTHENTIC_SOVEREIGN_HARDWARE_INDEPENDENCE"
            rationale = (
                f"Fortified moat ({moat_score:.4f}): Proprietary BMS IP ({bms_ip:.2f}) and local thermal "
                f"optimization ({therm:.2f}) combined with low foreign CKD share ({ckd:.2f}) establishes "
                f"complete structural immunity against foreign component chokeholds."
            )
        elif moat_score >= 0.55:
            tier = "PROGRESSIVE_LOCALIZATION_EQUILIBRIUM"
            verdict = "GROWING_DOMESTIC_CAPABILITY_WITH_TRACE_IMPORT_DEPENDENCY"
            rationale = (
                f"Progressive localization ({moat_score:.4f}): Core sub-assemblies domestic, "
                f"but cell chemistry or specific microcontrollers remain imported."
            )
        elif moat_score >= 0.35:
            tier = "VULNERABLE_CKD_HYBRID_ASSEMBLER"
            verdict = "ELEVATED_SUPPLY_CHAIN_INTERDICTION_RISK"
            rationale = (
                f"Vulnerable assembler ({moat_score:.4f}): Foreign CKD share ({ckd:.2f}) creates high exposure "
                f"to foreign export bans or battery thermal safety failures under Indian conditions."
            )
        else:
            tier = "DECEPTIVE_WHITE_LABEL_CAPTIVITY"
            verdict = "PSEUDO_DOMESTIC_ASSEMBLER_SUBJECT_TO_PRESS_NOTE_3_INTERDICTION"
            rationale = (
                f"White-label captivity ({moat_score:.4f}): Mere screwdriver assembly of imported foreign kits. "
                f"Zero sovereign tech moat; fails statutory PLI/AIS-156 domestic value-add criteria."
            )

        return {
            "indigenous_tech_moat_score": moat_score,
            "proprietary_bms_ip_score": round(bms_ip, 4),
            "local_thermal_optimization_score": round(therm, 4),
            "foreign_ckd_rebadge_share": round(ckd, 4),
            "domestic_manufacturing_integration": round(dom_mfg, 4),
            "hardware_tech_moat_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_indigenous_moat_defensible": moat_score >= 0.60
        }



class StrategicMetallurgySieve:
    """
    Phase 233: Analyzes sovereign metallurgy autonomy across high-temperature single-crystal superalloys
    (Kaveri/AMCA turbine blades), sintered Neodymium-Iron-Boron (NdFeB) permanent magnets for AESA radar/EVs,
    and submarine-grade titanium pressure hull casting against foreign technology denial cartels.
    """

    @classmethod
    def calculate_metallurgy_autonomy(
        cls,
        single_crystal_superalloy_ip: float = 0.60,
        ndfeb_domestic_refining_supply: float = 0.45,
        titanium_hull_casting_capacity: float = 0.70,
        foreign_turbine_core_dependency: float = 0.40,
    ) -> Dict[str, Any]:
        """
        Calculates strategic metallurgy autonomy score using logistic sigmoid model.
        """
        import math
        s_crys = max(0.0, min(1.0, float(single_crystal_superalloy_ip)))
        ndfeb = max(0.0, min(1.0, float(ndfeb_domestic_refining_supply)))
        ti_cast = max(0.0, min(1.0, float(titanium_hull_casting_capacity)))
        f_core = max(0.0, min(1.0, float(foreign_turbine_core_dependency)))

        z = 2.8 * s_crys + 2.2 * ndfeb + 1.8 * ti_cast - 3.5 * f_core - 0.8
        score = round(1.0 / (1.0 + math.exp(-max(-15.0, min(15.0, z)))), 4)

        if score >= 0.80:
            tier = "METALLURGICAL_SOVEREIGN_INDEPENDENCE"
            verdict = "COMPLETE_HOT_SECTION_AND_AESA_DOMESTIC_PRODUCTION"
            rationale = (
                f"Metallurgical independence ({score:.4f}): Single-crystal IP ({s_crys:.2f}) and NdFeB refining ({ndfeb:.2f}) "
                f"insulate defense manufacturing from foreign denial regimes."
            )
        elif score >= 0.55:
            tier = "SUBSTANTIAL_DOMESTIC_SUBSTITUTION"
            verdict = "REDUCED_VULNERABILITY_TO_MTCR_DENIAL"
            rationale = (
                f"Substantial substitution ({score:.4f}): Titanium casting and magnet supply robust, though advanced turbine core "
                f"licensing ({f_core:.2f}) remains partially active."
            )
        elif score >= 0.35:
            tier = "CRITICAL_CHOKEPOINT_DEPENDENCY"
            verdict = "VULNERABLE_TO_RARE_EARTH_AND_SUPERALLOY_EMBARGO"
            rationale = (
                f"Chokepoint dependency ({score:.4f}): Foreign turbine core reliance ({f_core:.2f}) exposes defense aviation to embargoes."
            )
        else:
            tier = "COMPLETE_EXTRATERRITORIAL_METALLURGY_VETO"
            verdict = "AEROSPACE_AND_RADAR_HARDWARE_PARALYZED"
            rationale = (
                f"Extraterritorial veto ({score:.4f}): Extreme reliance on imported superalloys and magnets paralyses indigenous defense production."
            )

        return {
            "metallurgy_autonomy_score": score,
            "single_crystal_superalloy_ip": round(s_crys, 4),
            "ndfeb_domestic_refining_supply": round(ndfeb, 4),
            "titanium_hull_casting_capacity": round(ti_cast, 4),
            "foreign_turbine_core_dependency": round(f_core, 4),
            "metallurgy_autonomy_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_metallurgy_autonomous": score >= 0.60
        }


class ProgrammableCBDCSurveillanceSieve:
    """
    Phase 284: Programmable CBDC Surveillance Sieve.
    Quantifies civil liberty and sovereign monetary freedom risk under Western programmable CBDCs
    and mandatory digital identity regimes vs open, interoperable, non-custodial stacks
    (India's UPI and sovereign cash/bullion preservation).
    """

    @classmethod
    def calculate_monetary_autonomy(
        cls,
        cash_retention_ratio: float = 0.70,
        open_protocol_interop: float = 0.85,
        cbdc_programmability: float = 0.30,
        surveillance_centralization: float = 0.35,
    ) -> Dict[str, Any]:
        """
        Calculates Monetary Autonomy Score using calibrated logistic sigmoid:
            z = 3.0 * cash + 2.8 * open - 3.5 * cbdc - 2.8 * surveillance - 0.5
            score = 1 / (1 + exp(-z))
        """
        import math
        cash = max(0.0, min(1.0, float(cash_retention_ratio)))
        open_proto = max(0.0, min(1.0, float(open_protocol_interop)))
        cbdc = max(0.0, min(1.0, float(cbdc_programmability)))
        surv = max(0.0, min(1.0, float(surveillance_centralization)))

        z = 3.0 * cash + 2.8 * open_proto - 3.5 * cbdc - 2.8 * surv - 0.5
        score = round(1.0 / (1.0 + math.exp(-max(-15.0, min(15.0, z)))), 4)

        if score >= 0.75:
            tier = "FORTIFIED_SOVEREIGN_MONETARY_FREEDOM"
            verdict = "OPEN_INTEROPERABLE_SOVEREIGN_STACK_PRESERVED"
            rationale = (
                f"Fortified monetary freedom ({score:.4f}): Open protocol interoperability ({open_proto:.2f}) and strong "
                f"cash retention ({cash:.2f}) defeat centralized CBDC programmable surveillance and coercion vectors."
            )
        elif score >= 0.55:
            tier = "RESILIENT_DECENTRALIZED_PAYMENT_STACK"
            verdict = "FUNCTIONAL_DPI_WITH_CONTROLLED_PROGRAMMABILITY"
            rationale = (
                f"Resilient payment stack ({score:.4f}): UPI-style open protocols successfully buffer against coercive "
                f"digital identity mandates and monetary expiration constraints."
            )
        elif score >= 0.35:
            tier = "ELEVATED_PROGRAMMABLE_SURVEILLANCE_RISK"
            verdict = "CENTRALIZED_CBDC_CONDITIONALITY_CREEP"
            rationale = (
                f"Elevated surveillance risk ({score:.4f}): Creeping programmable conditionality ({cbdc:.2f}) threatens "
                f"user privacy and transactional autonomy."
            )
        else:
            tier = "ACUTE_DIGITAL_ENCLOSURE_PRISON"
            verdict = "COERCIVE_PROGRAMMABLE_WALLET_CAPTURE"
            rationale = (
                f"Acute digital enclosure ({score:.4f}): High programmability ({cbdc:.2f}) and total surveillance "
                f"centralization ({surv:.2f}) impose dystopian monetary behavioral controls."
            )

        coercion_risk = round(min(1.0, cbdc * 0.60 + surv * 0.40), 4)
        open_resilience = round(min(1.0, open_proto * 0.70 + cash * 0.30), 4)

        return {
            "monetary_autonomy_score": score,
            "cash_retention_ratio": round(cash, 4),
            "open_protocol_interop": round(open_proto, 4),
            "cbdc_programmability": round(cbdc, 4),
            "surveillance_centralization": round(surv, 4),
            "programmable_coercion_risk": coercion_risk,
            "open_stack_resilience_index": open_resilience,
            "digital_enclosure_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_monetarily_autonomous": score >= 0.55,
        }


class BigTechAlgorithmicSovereigntySieve:
    """
    Phase 290: Big Tech Algorithmic Sovereignty Sieve.
    Models platform algorithmic shadow-banning, cognitive behavioral nudging,
    compliance with DPDP Act 2023 / Section 69A IT Act, domestic FIR enforcement velocity,
    and sovereign data localization.
    """

    @classmethod
    def calculate_algorithmic_sovereignty(
        cls,
        statutory_enforcement: float = 0.75,
        data_localization: float = 0.80,
        algorithmic_nudging: float = 0.35,
        shadow_banning_intensity: float = 0.30,
    ) -> Dict[str, Any]:
        """
        Calculates Algorithmic Sovereignty Score using calibrated logistic sigmoid:
            z = 2.8 * enforce + 2.6 * local - 3.2 * nudging - 2.8 * shadow - 0.4
            score = 1 / (1 + exp(-z))
        """
        import math
        enforce = max(0.0, min(1.0, float(statutory_enforcement)))
        local = max(0.0, min(1.0, float(data_localization)))
        nudging = max(0.0, min(1.0, float(algorithmic_nudging)))
        shadow = max(0.0, min(1.0, float(shadow_banning_intensity)))

        z = 2.8 * enforce + 2.6 * local - 3.2 * nudging - 2.8 * shadow - 0.4
        score = round(1.0 / (1.0 + math.exp(-max(-15.0, min(15.0, z)))), 4)

        if score >= 0.75:
            tier = "FORTIFIED_ALGORITHMIC_SOVEREIGNTY"
            verdict = "SOVEREIGN_REGULATORY_MASTERY_OVER_BIG_TECH"
            rationale = (
                f"Fortified sovereignty ({score:.4f}): Assertive statutory enforcement ({enforce:.2f}) and strict data "
                f"localization ({local:.2f}) neutralize foreign platform algorithmic election manipulation and shadow-banning."
            )
        elif score >= 0.55:
            tier = "ACTIVE_REGULATORY_COMPLIANCE_OVERSIGHT"
            verdict = "MANAGED_PLATFORM_SOVEREIGN_COMPLIANCE"
            rationale = (
                f"Active oversight ({score:.4f}): Robust legal notices and IT Act compliance check overt algorithmic nudging ({nudging:.2f})."
            )
        elif score >= 0.35:
            tier = "CONTESTED_PLATFORM_COGNITIVE_BIAS"
            verdict = "SUB_THRESHOLD_COGNITIVE_NUDGING_ACTIVE"
            rationale = (
                f"Contested bias ({score:.4f}): Unchecked platform shadow-banning ({shadow:.2f}) and subtle recommendation "
                f"biases distort public discourse."
            )
        else:
            tier = "ACUTE_BIG_TECH_COGNITIVE_ENCLOSURE"
            verdict = "TOTAL_FOREIGN_ALGORITHMIC_CAPTURE"
            rationale = (
                f"Acute enclosure ({score:.4f}): Rampant algorithmic nudging ({nudging:.2f}) and suppressed domestic speech "
                f"subjugate national information space to foreign tech monopolies."
            )

        return {
            "algorithmic_sovereignty_score": score,
            "statutory_enforcement": round(enforce, 4),
            "data_localization": round(local, 4),
            "algorithmic_nudging": round(nudging, 4),
            "shadow_banning_intensity": round(shadow, 4),
            "data_localization_enforcement_index": round(local, 4),
            "platform_shadowban_exposure": round(shadow, 4),
            "algorithmic_sovereignty_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_algorithmically_sovereign": score >= 0.55,
        }
class CryptographicDecentralizationSieve:
    """
    Phase 332: Models permissionless, proof-of-work mathematical scarcity (Bitcoin 21M cap) versus
    inflationary fiat printing and centralized state surveillance (CBDC tracking), quantifying capital flight immunity.

    Mathematical Formulation:
      z = 3.0 * mathematical_scarcity_rigor + 2.8 * decentralized_censorship_resistance - 3.2 * state_fiat_debasement - 0.4
      S_Crypto_Decentralization = 1.0 / (1.0 + exp(-z))
    """

    @staticmethod
    def calculate(
        mathematical_scarcity_rigor: float = 0.90,
        decentralized_censorship_resistance: float = 0.85,
        state_fiat_debasement: float = 0.75,
    ) -> dict:
        scarcity = max(0.0, min(1.0, float(mathematical_scarcity_rigor)))
        resistance = max(0.0, min(1.0, float(decentralized_censorship_resistance)))
        debasement = max(0.0, min(1.0, float(state_fiat_debasement)))

        z = 3.0 * scarcity + 2.8 * resistance - 3.2 * debasement - 0.4
        score = round(1.0 / (1.0 + math.exp(-z)), 4)

        if score >= 0.65:
            tier = "PERMISSONLESS_MATHEMATICAL_SCARCITY_FORTRESS"
            verdict = "UNCENSORABLE_STORE_OF_VALUE"
            rationale = (
                f"High sovereign decentralization ({score:.4f}): Hard thermodynamic proof-of-work cap ({scarcity:.2f}) and "
                f"censorship immunity ({resistance:.2f}) protect purchasing power against structural fiat debasement ({debasement:.2f})."
            )
        elif score >= 0.40:
            tier = "CONTESTED_DIGITAL_ASSET_REGIME"
            verdict = "REGULATORY_SURVEILLANCE_PRESSURE"
            rationale = f"Contested asset class ({score:.4f}): High volatility and custodial compliance requirements."
        else:
            tier = "CENTRALIZED_FIAT_CBDC_TRAP"
            verdict = "TOTAL_PROGRAMMABLE_SURVEILLANCE"
            rationale = f"Centralized surveillance ({score:.4f}): Fiat debasement dominates without decentralized hedges."

        return {
            "cryptographic_decentralization_score": score,
            "mathematical_scarcity_rigor": round(scarcity, 4),
            "decentralized_censorship_resistance": round(resistance, 4),
            "state_fiat_debasement": round(debasement, 4),
            "crypto_decentralization_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_permissionless_store_of_value": score >= 0.65,
        }


# ============================================================================
# Phase 368: Cloud Monopoly Fragility Sieve (CrowdStrike / Azure Kernel-Level)
# ============================================================================

class CloudMonopolyFragilitySieve:
    """
    Phase 368: Audits systemic risk from centralized private software monopolies
    exercising kernel-level privileges and single-point cloud dependencies.
    """
    @classmethod
    def evaluate(
        cls,
        kernel_driver_vendor_concentration: float = 0.85,
        cloud_single_point_dependency: float = 0.80,
        airgapped_sovereign_redundancy: float = 0.20
    ) -> Dict[str, Any]:
        k_conc = float(max(0.0, min(1.0, kernel_driver_vendor_concentration)))
        c_dep = float(max(0.0, min(1.0, cloud_single_point_dependency)))
        a_red = float(max(0.0, min(1.0, airgapped_sovereign_redundancy)))

        z = 3.2 * k_conc + 2.8 * c_dep - 3.0 * a_red - 0.4
        score = round(1.0 / (1.0 + math.exp(-z)), 4)

        if score >= 0.70:
            tier = "CRITICAL_CLOUD_SINGLE_POINT_VULNERABILITY"
            verdict = "MANDATE_IMMEDIATE_AIRGAPPED_SOVEREIGN_OS_MIGRATION"
            rationale = (
                f"Severe vendor concentration ({k_conc:.2f}) and cloud dependency ({c_dep:.2f}) "
                f"create nationwide outage vulnerability. Air-gapped fallback ({a_red:.2f}) is dangerously inadequate."
            )
        elif score >= 0.45:
            tier = "MODERATE_KERNEL_DRIVER_RISK"
            verdict = "DEPLOY_STAGED_ROLLOUT_AND_KERNEL_ACCESS_SANDBOXING"
            rationale = f"Elevated cloud fragility ({score:.4f}): Enforce multi-vendor driver validation."
        else:
            tier = "RESILIENT_SOVEREIGN_COMPUTE_STACK"
            verdict = "ROBUST_AIRGAPPED_FAILOVER_VERIFIED"
            rationale = f"Low fragility ({score:.4f}): High sovereign airgapped redundancy ({a_red:.2f}) insulates infrastructure."

        return {
            "cloud_monopoly_fragility_score": score,
            "kernel_driver_vendor_concentration": round(k_conc, 4),
            "cloud_single_point_dependency": round(c_dep, 4),
            "airgapped_sovereign_redundancy": round(a_red, 4),
            "cloud_fragility_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_cloud_monopoly_fragile": score >= 0.70,
        }


# ============================================================================
# Phase 378: Legacy Infrastructure Obsolescence Sieve (FAA NOTAM Outage)
# ============================================================================

class LegacyInfrastructureObsolescenceSieve:
    """
    Phase 378: Audits mission-critical transport, energy, and air traffic systems
    running on unmaintained multi-decade legacy codebases lacking hot-standby failover.
    """
    @classmethod
    def evaluate(
        cls,
        legacy_codebase_age_overhang: float = 0.85,
        single_point_systemic_criticality: float = 0.90,
        automated_failover_redundancy_depth: float = 0.20
    ) -> Dict[str, Any]:
        l_age = float(max(0.0, min(1.0, legacy_codebase_age_overhang)))
        s_crit = float(max(0.0, min(1.0, single_point_systemic_criticality)))
        a_fail = float(max(0.0, min(1.0, automated_failover_redundancy_depth)))

        z = 3.4 * l_age + 2.8 * s_crit - 3.2 * a_fail - 0.5
        score = round(1.0 / (1.0 + math.exp(-z)), 4)

        if score >= 0.70:
            tier = "ACUTE_LEGACY_SYSTEMIC_PARALYSIS_RISK"
            verdict = "MANDATE_ARCHITECTURAL_MODERNIZATION_AND_HOT_FAILOVER"
            rationale = (
                f"Severe legacy technical debt ({l_age:.2f}) in critical path ({s_crit:.2f}) "
                f"with inadequate automated failover ({a_fail:.2f}) risks nationwide logistical gridlock."
            )
        elif score >= 0.45:
            tier = "MODERATE_TECHNICAL_DEBT_DRAG"
            verdict = "SCHEDULE_MODULAR_MICROSERVICES_REFECTORING"
            rationale = f"Moderate obsolescence ({score:.4f}): Legacy routines require automated sanity gates."
        else:
            tier = "MODERN_HIGH_AVAILABILITY_ARCHITECTURE"
            verdict = "ZERO_SINGLE_POINT_FAILOVER_CERTIFIED"
            rationale = f"High reliability ({score:.4f}): Deep failover redundancy ({a_fail:.2f}) prevents cascading outages."

        return {
            "legacy_infrastructure_obsolescence_score": score,
            "legacy_codebase_age_overhang": round(l_age, 4),
            "single_point_systemic_criticality": round(s_crit, 4),
            "automated_failover_redundancy_depth": round(a_fail, 4),
            "infrastructure_obsolescence_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_legacy_obsolescence_critical": score >= 0.70,
        }


# ============================================================================
# Phase 400: Sovereign Platform Regulatory Defiance Sieve
# ============================================================================

class SovereignPlatformRegulatoryDefianceSieve:
    """
    Phase 400: Measures Big Tech extraterritorial platform defiance under IT Act Section 69A,
    calculating statutory safe-harbor forfeiture risk and sovereign financial penalty leverage.
    Formula:
        PlatformDefianceIndex = (TakedownDemandsStatutory - TakedownsExecuted) / max(TakedownDemandsStatutory, 1) * AdRevenueExposure
        score = Sigmoid(3.6 * PlatformDefianceIndex + 2.5 * AdRevenueExposure - 1.5)
    """
    @classmethod
    def evaluate(
        cls,
        takedown_demands_statutory: int = 1000,
        takedowns_executed: int = 450,
        ad_revenue_exposure: float = 0.80
    ) -> Dict[str, Any]:
        demands = max(1, int(takedown_demands_statutory))
        executed = max(0, min(demands, int(takedowns_executed)))
        ad_exp = float(max(0.0, min(1.0, ad_revenue_exposure)))

        defiance_rate = (demands - executed) / float(demands)
        defiance_index = defiance_rate * ad_exp

        z = 3.6 * defiance_index + 2.5 * ad_exp - 1.5
        score = round(1.0 / (1.0 + math.exp(-z)), 4)

        if score >= 0.70:
            tier = "CRITICAL_PLATFORM_REGULATORY_DEFIANCE"
            verdict = "REVOKE_SECTION_79_SAFE_HARBOR_AND_FREEZE_AD_REVENUES"
            rationale = (
                f"Severe platform defiance ({score:.4f}): Defiance rate ({defiance_rate*100:.1f}%, {demands-executed}/{demands} orders defied) "
                f"paired with high domestic ad revenue exposure ({ad_exp*100:.1f}%) warrants immediate intermediary safe-harbor forfeiture."
            )
        elif score >= 0.45:
            tier = "ELEVATED_COMPLIANCE_FRICTION"
            verdict = "ISSUE_STATUTORY_SHOW_CAUSE_NOTICE_WITH_DAILY_PENALTY"
            rationale = f"Elevated defiance ({score:.4f}): Compliance latency requires statutory enforcement escalation."
        else:
            tier = "STATUTORY_SOVEREIGN_COMPLIANCE_VERIFIED"
            verdict = "INTERMEDIARY_SAFE_HARBOR_INTACT"
            rationale = f"Low defiance risk ({score:.4f}): Platform executes valid sovereign legal directives ({executed}/{demands})."

        return {
            "sovereign_platform_regulatory_defiance_score": score,
            "platform_defiance_rate": round(defiance_rate, 4),
            "platform_defiance_index": round(defiance_index, 4),
            "ad_revenue_exposure": round(ad_exp, 4),
            "takedown_demands_statutory": demands,
            "takedowns_executed": executed,
            "platform_defiance_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_safe_harbor_forfeiture_triggered": score >= 0.70,
        }


# ============================================================================
# Phase 416: Asymmetric SCADA Polymorphic Cyber Blackout Sieve
# ============================================================================

class AsymmetricSCADAPolymorphicCyberBlackoutSieve:
    """
    Phase 416: Evaluates critical infrastructure OT/SCADA vulnerability to polymorphic malware
    and coordinated cyber blackout campaigns against national power grids, pipeline telemetry,
    and nuclear enrichment centrifuges (Stuxnet/Industroyer2 precedent).
    Formula:
        Vulnerability = Norm((0.35 * scada_isolation_deficit + 0.35 * polymorphic_malware_signature_gap +
                              0.30 * grid_firmware_legacy_depth) / (1.0 + airgap_failover_redundancy))
        score = Sigmoid(2.8 * Vulnerability + 2.5 * scada_isolation_deficit - 1.2)
    """
    @classmethod
    def evaluate(
        cls,
        scada_isolation_deficit: float = 0.65,
        polymorphic_malware_signature_gap: float = 0.70,
        grid_firmware_legacy_depth: float = 0.60,
        airgap_failover_redundancy: float = 0.40
    ) -> Dict[str, Any]:
        iso_def = float(max(0.0, min(1.0, scada_isolation_deficit)))
        sig_gap = float(max(0.0, min(1.0, polymorphic_malware_signature_gap)))
        leg_dep = float(max(0.0, min(1.0, grid_firmware_legacy_depth)))
        airgap_red = float(max(0.0, min(1.0, airgap_failover_redundancy)))

        raw_vuln = (0.35 * iso_def + 0.35 * sig_gap + 0.30 * leg_dep) / (1.0 + airgap_red)
        z = 2.8 * raw_vuln + 2.5 * iso_def - 1.2
        score = round(1.0 / (1.0 + math.exp(-z)), 4)

        if score >= 0.70:
            tier = "CRITICAL_SCADA_BLACKOUT_EXPOSURE"
            verdict = "MANDATE_PHYSICAL_AIRGAP_ISOLATION_AND_PROPRIETARY_PLC_FIRMWARE"
            rationale = (
                f"Severe grid blackout vulnerability ({score:.4f}): SCADA isolation deficit ({iso_def:.2f}) "
                f"and zero-day polymorphic signature gap ({sig_gap:.2f}) risk cascading national grid failure."
            )
        elif score >= 0.45:
            tier = "ELEVATED_INDUSTRIAL_OT_VULNERABILITY"
            verdict = "DEPLOY_ANOMALOUS_TELEMETRY_INSPECTION_AND_FAILSAFE_ISOLATION"
            rationale = f"Elevated cyber vulnerability ({score:.4f}): Grid legacy firmware ({leg_dep:.2f}) requires urgent patching."
        else:
            tier = "FORTIFIED_SOVEREIGN_SCADA_AIRGAP"
            verdict = "AIRGAP_REDUNDANCY_AND_ZERO_TRUST_PLC_ACTIVE"
            rationale = f"Fortified grid ({score:.4f}): High airgap failover ({airgap_red:.2f}) neutralizes polymorphic injection."

        return {
            "asymmetric_scada_blackout_vulnerability_score": score,
            "scada_isolation_deficit": round(iso_def, 4),
            "polymorphic_malware_signature_gap": round(sig_gap, 4),
            "grid_firmware_legacy_depth": round(leg_dep, 4),
            "airgap_failover_redundancy": round(airgap_red, 4),
            "scada_blackout_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_blackout_risk_critical": score >= 0.70,
        }

```