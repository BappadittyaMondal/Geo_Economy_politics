"""
CLI Interface for the Geo-Engine.
Renders 5-tier summit intelligence reports with rich formatting, tables,
and epistemic audit logs for strategic decision-makers.
"""

import sys
import re
import logging
import argparse

logger = logging.getLogger(__name__)
from typing import Any, List, Optional, Union
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text
from rich import box

from .core.models import SummitEvent, StrategicEvent, TemporalMode
from .core.query_parser import QueryParser, StrategicQuery
from .ingestion import GDELTClient, SovereignRSSClient, IngestionNormalizer, EvidenceItem, ClaimType
from .forecasting import ForecastingEngine, BrierScorer
from .arbitration import SummitSynthesizer, PersonaNarrator
from .storage.event_store import EventStore
from .lenses import (
    LENS_REGISTRY,
    DeepTechLens,
    HistoryLens,
    CivilizationalLens,
    GeoEconomistLens,
    GeopoliticalLens,
    KinesicsLens,
    CashFlowLens,
    PropagandaLens,
    PetroLogisticsLens,
    BureaucraticInertiaLens,
    DigitalSovereigntyLens,
    HybridCovertLens,
    IndiaTimelineLens,
    DemographicInfiltrationLens,
    CriticalMineralsLens,
    InstitutionalLawfareLens,
)


if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass

console = Console(safe_box=True)


def render_full_report(
    summit_name: str = "BRICS 2026 Summit",
    year: int = 2026,
    persona: str = "neutral",
    target_event: Optional[Union[SummitEvent, StrategicEvent]] = None,
    claims: Optional[List[Any]] = None,
    evidence_items: Optional[List[Any]] = None,
    prioritized_lenses: Optional[List[str]] = None,
    export: Optional[str] = None,
    output_dir: str = "reports",
    fixture_mode: Optional[bool] = None,
):
    """Generates and renders the complete 5-tier report using rich terminal formatting."""
    if target_event is not None:
        summit = target_event
    else:
        summit = SummitEvent(
            summit_name=summit_name,
            year=year,
            host_country="India",
            location="New Delhi",
            member_countries=[
                "India", "China", "Russia", "Brazil", "South Africa",
                "Iran", "Saudi Arabia", "UAE", "Egypt", "Ethiopia"
            ]
        )

    resolved_fixture_mode = (target_event is None) if fixture_mode is None else bool(fixture_mode)
    report = SummitSynthesizer.synthesize_report(
        summit,
        claims=claims,
        evidence_items=evidence_items,
        prioritized_lenses=prioritized_lenses,
        fixture_mode=resolved_fixture_mode,
    )

    # Header Panel
    event_title = getattr(report.event, "summit_name", "") or getattr(report.event, "title", "Strategic Event")
    host_info = getattr(report.event, "host_country", getattr(report.event, "primary_region", "Multilateral"))
    loc_info = getattr(report.event, "location", "N/A")
    console.print(Panel(
        f"[bold cyan]{event_title} ({report.event.year})[/bold cyan]\n"
        f"[yellow]Host / Region:[/yellow] {host_info} ({loc_info}) | "
        f"[yellow]Temporal Mode:[/yellow] [bold red]{report.event.temporal_mode.value.upper()}[/bold red] | "
        f"[yellow]Epistemic Confidence:[/yellow] [bold green]{report.overall_confidence_score * 100:.1f}%[/bold green]\n"
        f"[dim]De-sanitized analysis produced by {len(LENS_REGISTRY)}-Lens Matrix & Epistemic Truth Hierarchy[/dim]",
        title="[bold white on blue] GEO-ECONOMIC & GEOPOLITICAL INTELLIGENCE REPORT [/bold white on blue]",
        border_style="cyan"
    ))

    # Grounded Prioritized Lens Telemetry & Forensic Findings
    if getattr(report, "lens_evaluations", None):
        active_findings = []
        for le in report.lens_evaluations:
            for f in le.key_findings:
                if any(tag in f for tag in ["[MERCENARY", "[STATUTORY", "[CULTURAL_GRAYZONE", "[GROUNDED", "[COVERT"]):
                    active_findings.append((le.lens_name, f))
        if active_findings:
            console.print("\n[bold yellow]=== GROUNDED FORENSIC TELEMETRY & SUB-SIEVE AUDIT SIGNALS ===[/bold yellow]")
            for lname, finding in active_findings:
                console.print(f" [bold cyan][{lname}][/bold cyan] {finding}")

    # TIER 1: Negative Space & Communique Diff
    console.print("\n[bold yellow]=== TIER 1: COMMUNIQUE DECONSTRUCTION & NEGATIVE SPACE (WHAT WAS DROPPED) ===[/bold yellow]")
    for item in report.negative_space_synopsis:
        if "[CRITICAL OMISSION]" in item:
            console.print(f" [bold red][X][/bold red] [red]{item}[/red]")
        elif "[DILUTION DETECTED]" in item:
            console.print(f" [bold yellow][!][/bold yellow] [yellow]{item}[/yellow]")
        else:
            console.print(f" [bold green][+][/bold green] [green]{item}[/green]")

    # TIER 2: Country-by-Country Ledger Table
    console.print("\n[bold yellow]=== TIER 2: COUNTRY-BY-COUNTRY LEDGER (OPTICS VS REAL YIELD) ===[/bold yellow]")
    country_table = Table(title="Member State Forensic Audit", border_style="bright_blue", show_lines=True)
    country_table.add_column("Country", style="bold white", width=16)
    country_table.add_column("Domestic Optics Narrative", style="cyan", width=26)
    country_table.add_column("Hard Geopolitical Yield", style="green", width=28)
    country_table.add_column("Effective CapEx", style="bold green", width=14)
    country_table.add_column("Vulnerabilities / Concessions", style="red", width=28)
    country_table.add_column("Autonomy", style="magenta", width=10)

    for c in report.country_ledgers:
        country_table.add_row(
            c.country_name,
            c.public_domestic_narrative,
            c.geopolitical_yield,
            f"${c.hard_cash_yield_usd/1e9:.1f}B",
            c.concessions_or_vulnerabilities,
            f"{c.strategic_autonomy_score*100:.0f}%"
        )
    console.print(country_table)

    # TIER 3: Kinesics & Body Language Forensics
    console.print("\n[bold yellow]=== TIER 3: DIPLOMATIC KINESICS & PHOTOCALL FORENSICS (PROTOCOL SUBTRACTED) ===[/bold yellow]")
    kinesic_table = Table(title="Leader Proxemics & Micro-Signals", border_style="magenta", show_lines=True)
    kinesic_table.add_column("Actors", style="bold white", width=22)
    kinesic_table.add_column("Setting", style="yellow", width=18)
    kinesic_table.add_column("Protocol Discount", style="cyan", width=18)
    kinesic_table.add_column("Handshake Vector", style="blue", width=18)
    kinesic_table.add_column("Tension Score", style="red", width=14)
    kinesic_table.add_column("Residual Warmth", style="bold green", width=16)
    kinesic_table.add_column("Forensic Notes", style="dim white", width=30)

    for k in report.kinesic_forensics:
        kinesic_table.add_row(
            f"{k.actor_primary} <-> {k.actor_secondary}",
            k.setting,
            "YES (Mandated)" if k.protocol_mandated else "NO (Spontaneous)",
            k.handshake_torque_vector,
            f"{k.residual_tension_score:.2f}",
            f"{k.genuine_warmth_index:.2f}",
            k.notes or ""
        )
    console.print(kinesic_table)

    # TIER 4: Hard Money & Petro-Logistics Reality Check
    console.print("\n[bold yellow]=== TIER 4: HARD-MONEY & PETRO-LOGISTICS AUDIT (CASH REALITY) ===[/bold yellow]")
    m = report.hard_money_audit
    cash_text = (
        f"[bold cyan]Total Announced Nominal Commitments:[/bold cyan] ${m['total_nominal_announced_usd']/1e9:.1f} Billion USD\n"
        f"[bold green]Effective Verified CapEx (Post-Haircut):[/bold green] ${m['total_effective_capex_usd']/1e9:.1f} Billion USD\n"
        f"[bold red]Haircut Discount Rate:[/bold red] {m['aggregate_haircut_pct']}% (85% haircut on unfinanced MOUs enforced)\n"
        f"[bold yellow]Common Reserve Currency Feasibility:[/bold yellow] [bold red]{m['common_reserve_currency_status']}[/bold red]\n"
        f"[bold cyan]Bilateral Local Currency Settlement Share:[/bold cyan] {m['bilateral_local_currency_clearing_share_pct']}%\n"
        f"[bold green]Physical Crude Diverted to Asia:[/bold green] {m['physical_crude_re_routed_bpd']}\n"
        f"[bold magenta]Shadow Tanker Fleet Dependency:[/bold magenta] {m['shadow_tanker_fleet_pct']}%\n"
        f"[bold red]Western P&I Maritime Reinsurance Bottleneck:[/bold red] {m['western_pi_maritime_insurance_chokepoint_pct']}%"
    )
    if "vostro_capital_recycling_velocity" in m:
        cash_text += (
            f"\n[bold cyan]SRVA Capital Recycling Velocity:[/bold cyan] {m['vostro_capital_recycling_velocity']}x "
            f"(Trapped Balances: ${m.get('vostro_balance_trapped_usd_b', 42.0):.1f}B USD, Reinvestment: {m.get('sovereign_debt_reinvestment_ratio', 0.65)*100:.0f}%)"
        )
    console.print(Panel(cash_text, title="Financial Ground Truth vs. Rhetoric", border_style="green"))

    # Strategic Resilience & Escalation Readiness Matrix (Lenses 13-20)
    if getattr(report, "strategic_resilience_matrix", None):
        res = report.strategic_resilience_matrix
        res_text = (
            f"[bold green]Strategic Grain Buffer Ratio (FCI):[/bold green] {res.get('strategic_grain_buffer_ratio', 0.0):.2f}x statutory norm  |  "
            f"[bold yellow]Potash (MOP) Import Dependency:[/bold yellow] {res.get('potash_mop_dependency_pct', 0.0):.1f}%\n"
            f"[bold cyan]Two-Front Deterrence Posture Score:[/bold cyan] {res.get('two_front_deterrence_posture', 0.0):.2f}  |  "
            f"[bold magenta]WWR Ammunition Reserve Depth:[/bold magenta] {res.get('wwr_ammunition_reserve_days', 0.0):.1f} Days\n"
            f"[bold green]IADS Integrated Air Defense Coverage:[/bold green] {res.get('iads_air_defense_coverage', 0.0):.2f}  |  "
            f"[bold red]HREE Refining Monopoly Exposure:[/bold red] {res.get('hree_refining_monopoly_pct', 0.0):.1f}%\n"
            f"[bold red]Demographic Border Transit Vulnerability:[/bold red] {res.get('demographic_border_vulnerability', 0.0):.2f}  |  "
            f"[bold yellow]Institutional Lawfare & OFAC Risk:[/bold yellow] {res.get('institutional_lawfare_ofac_risk', 0.0):.2f}\n"
            f"[bold cyan]Subsea Bandwidth Dependency:[/bold cyan] {res.get('subsea_bandwidth_dependency_pct', 0.0):.1f}%  |  "
            f"[bold green]Hydro-Spatial Seabed Sovereignty:[/bold green] {res.get('hydro_spatial_sovereignty_score', 0.0):.2f}\n"
            f"[bold magenta]SatCom Sovereignty Coverage (NavIC):[/bold magenta] {res.get('satcom_sovereignty_coverage_pct', 0.0):.1f}%  |  "
            f"[bold green]Orbital Anti-ASAT Sovereignty Index:[/bold green] {res.get('orbital_sovereignty_index', 0.0):.2f}"
        )
        if res.get("sugarcane_water_inequality_ratio"):
            res_text += (
                f"\n[bold green]Sugarcane Crop-Water Inequality:[/bold green] {res['sugarcane_water_inequality_ratio']:.1f}x  |  "
                f"[bold red]Manufactured Drought Vulnerability:[/bold red] {res.get('manufactured_drought_vulnerability_score', 0.0):.2f}  |  "
                f"[bold cyan]Naam Community Resilience Multiplier:[/bold cyan] {res.get('community_watershed_multiplier', 1.0):.1f}x"
            )
        if res.get("quantum_superposition_status"):
            res_text += (
                f"\n[bold magenta]Quantum Strategic Superposition:[/bold magenta] {res['quantum_superposition_status']}  |  "
                f"[bold yellow]PQC Sovereign Vulnerability:[/bold yellow] {res.get('pqc_vulnerability_score', 0.0):.1%}"
            )
        if res.get("judicial_subversion_score") is not None:
            res_text += (
                f"\n[bold red]Judicial Subversion Threat:[/bold red] {(res.get('judicial_subversion_score') or 0.0):.2f}  |  "
                f"[bold cyan]Tech Sovereignty Auction Protection:[/bold cyan] {(res.get('tech_sovereignty_score') or 0.0):.2f}  |  "
                f"[bold yellow]Urban Insurrection Risk:[/bold yellow] {(res.get('urban_insurrection_risk_score') or 0.0):.2f}"
            )
        if res.get("telecom_pipes_risk_score") is not None or res.get("coercion_premium_score") is not None:
            res_text += (
                f"\n[bold red]Imperial Telecom Pipes Risk:[/bold red] {(res.get('telecom_pipes_risk_score') or 0.0):.2f}  |  "
                f"[bold cyan]Protocol-Layer Sovereignty (DPI):[/bold cyan] {(res.get('protocol_layer_sovereignty_score') or 0.0):.2f}  |  "
                f"[bold yellow]Asymmetric Coercion Premium:[/bold yellow] {(res.get('coercion_premium_score') or 0.0):.2f}"
            )
        if res.get("crowd_cascade_probability") is not None or res.get("state_inaction_score") is not None or res.get("astroturfing_probability") is not None:
            res_text += (
                f"\n[bold magenta]Crowd Cascade Probability:[/bold magenta] {(res.get('crowd_cascade_probability') or 0.0):.2f}  |  "
                f"[bold blue]State Machiavellian Inaction:[/bold blue] {(res.get('state_inaction_score') or 0.0):.2f}  |  "
                f"[bold red]Corporate Astroturfing Factor:[/bold red] {(res.get('astroturfing_probability') or 0.0):.2f}"
            )
        if res.get("basing_interdiction_index") is not None or res.get("civilizational_vulnerability_index") is not None or res.get("oligarch_subordination_factor") is not None or res.get("sanctions_firewall_score") is not None:
            res_text += (
                f"\n[bold cyan]Maritime Basing Interdiction:[/bold cyan] {(res.get('basing_interdiction_index') or 0.0):.2f}  |  "
                f"[bold yellow]Civ Vulnerability Index:[/bold yellow] {(res.get('civilizational_vulnerability_index') or 0.0):.2f}  |  "
                f"[bold green]Oligarch Subordination Factor:[/bold green] {(res.get('oligarch_subordination_factor') or 0.0):.2f}  |  "
                f"[bold magenta]Sanctions Firewall Score:[/bold magenta] {(res.get('sanctions_firewall_score') or 0.0):.2f}"
            )
        if (
            res.get("cable_vulnerability_index") is not None
            or res.get("refining_concentration_risk") is not None
            or res.get("strategic_equilibrium_ratio") is not None
            or res.get("cultural_grayzone_hijack_probability") is not None
        ):
            cable_vuln = (res.get("cable_vulnerability_index") or 0.0)
            refining_risk = (res.get("refining_concentration_risk") or 0.0)
            equilibrium = (res.get("strategic_equilibrium_ratio") or 1.0)
            grayzone = (res.get("cultural_grayzone_hijack_probability") or 0.0)
            res_text += (
                f"\n[bold red]Subsea Cable Vulnerability Index:[/bold red] {cable_vuln:.2f}  |  "
                f"[bold yellow]Critical Minerals Refining Crisis Risk:[/bold yellow] {refining_risk:.2f}\n"
                f"[bold cyan]National Champion Strategic Equilibrium:[/bold cyan] {equilibrium:.2f}  |  "
                f"[bold magenta]Cultural Grayzone Dharma Hijack Probability:[/bold magenta] {grayzone:.2f}"
            )
        if (
            res.get("supply_chain_capture_potential") is not None
            or res.get("media_lawfare_vulnerability") is not None
            or res.get("commercial_fud_probability") is not None
            or res.get("indigenous_tech_moat_score") is not None
        ):
            sc_pot = (res.get("supply_chain_capture_potential") or 0.0)
            sc_usd = (res.get("captured_order_value_usd_b") or 0.0)
            med_law = (res.get("media_lawfare_vulnerability") or 0.0)
            fud_prob = (res.get("commercial_fud_probability") or 0.0)
            deb_thr = (res.get("debiased_structural_threat") or 0.0)
            tech_moat = (res.get("indigenous_tech_moat_score") or 0.0)
            res_text += (
                f"\n[bold green]Supply Chain Vacuum Capture:[/bold green] {sc_pot:.2f} (${sc_usd:.1f}B)  |  "
                f"[bold yellow]Media Lawfare Vulnerability:[/bold yellow] {med_law:.2f}\n"
                f"[bold red]Commercial Panic/FUD Probability:[/bold red] {fud_prob:.2f} (Debiased Threat: {deb_thr:.2f})  |  "
                f"[bold cyan]Indigenous Tech Moat Score:[/bold cyan] {tech_moat:.2f}"
            )
        if (
            res.get("street_lawfare_score") is not None
            or res.get("capital_magnetism_score") is not None
            or res.get("high_altitude_defense_score") is not None
            or res.get("tripartite_coherence_score") is not None
            or res.get("demographic_sovereignty_score") is not None
            or res.get("metallurgy_autonomy_score") is not None
            or res.get("nuclear_ambiguity_score") is not None
            or res.get("resource_curse_vulnerability") is not None
            or res.get("cognitive_sovereignty_score") is not None
            or res.get("astro_sovereignty_score") is not None
            or res.get("riparian_resilience_score") is not None
        ):
            sl_sc = (res.get("street_lawfare_score") or 0.0)
            cm_sc = (res.get("capital_magnetism_score") or 0.0)
            ha_sc = (res.get("high_altitude_defense_score") or 0.0)
            tc_sc = (res.get("tripartite_coherence_score") or 0.0)
            ds_sc = (res.get("demographic_sovereignty_score") or 0.0)
            sm_sc = (res.get("metallurgy_autonomy_score") or 0.0)
            na_sc = (res.get("nuclear_ambiguity_score") or 0.0)
            rc_sc = (res.get("resource_curse_vulnerability") or 0.0)
            cs_sc = (res.get("cognitive_sovereignty_score") or 0.0)
            as_sc = (res.get("astro_sovereignty_score") or 0.0)
            rr_sc = (res.get("riparian_resilience_score") or 0.0)
            res_text += (
                f"\n[bold magenta]Street Lawfare Risk:[/bold magenta] {sl_sc:.2f}  |  "
                f"[bold green]Capital Magnetism (GIFT IFSC):[/bold green] {cm_sc:.2f}  |  "
                f"[bold cyan]High-Altitude Aero Defense:[/bold cyan] {ha_sc:.2f}\n"
                f"[bold blue]Tripartite Coherence:[/bold blue] {tc_sc:.2f}  |  "
                f"[bold yellow]Border Demography Sovereignty:[/bold yellow] {ds_sc:.2f}  |  "
                f"[bold white]Strategic Metallurgy Autonomy:[/bold white] {sm_sc:.2f}\n"
                f"[bold red]Nuclear Ambiguity Deterrence:[/bold red] {na_sc:.2f}  |  "
                f"[bold dark_orange]Resource Curse Vulnerability:[/bold dark_orange] {rc_sc:.2f}  |  "
                f"[bold bright_cyan]Cognitive Sovereignty:[/bold bright_cyan] {cs_sc:.2f}\n"
                f"[bold bright_yellow]Astro-Political Extra-Terrestrial Sovereignty:[/bold bright_yellow] {as_sc:.2f}  |  "
                f"[bold bright_blue]Riparian Disaster Resilience:[/bold bright_blue] {rr_sc:.2f}"
            )
        if (
            res.get("veto_entrapment_risk") is not None
            or res.get("fissile_chokepoint_vulnerability") is not None
            or res.get("sovereign_longevity_score") is not None
            or res.get("epistemic_smuggling_risk") is not None
            or res.get("hostage_coercion_leverage") is not None
            or res.get("sovereign_default_contagion_risk") is not None
        ):
            ve_sc = (res.get("veto_entrapment_risk") or 0.0)
            fc_sc = (res.get("fissile_chokepoint_vulnerability") or 0.0)
            lo_sc = (res.get("sovereign_longevity_score") or 0.0)
            es_sc = (res.get("epistemic_smuggling_risk") or 0.0)
            hc_sc = (res.get("hostage_coercion_leverage") or 0.0)
            sd_sc = (res.get("sovereign_default_contagion_risk") or 0.0)
            res_text += (
                f"\n[bold red]UNSC Veto Entrapment Risk:[/bold red] {ve_sc:.2f}  |  "
                f"[bold yellow]Fissile Chokepoint Vulnerability:[/bold yellow] {fc_sc:.2f}  |  "
                f"[bold green]Sovereign Longevity Dividend:[/bold green] {lo_sc:.2f}\n"
                f"[bold magenta]Epistemic Smuggling Risk:[/bold magenta] {es_sc:.2f}  |  "
                f"[bold cyan]Hostage Coercion Leverage:[/bold cyan] {hc_sc:.2f}  |  "
                f"[bold red]Sovereign Default Contagion:[/bold red] {sd_sc:.2f}"
            )
        if (
            res.get("digital_enclosure_trap_score") is not None
            or res.get("diversionary_escalation_risk") is not None
        ):
            de_sc = (res.get("digital_enclosure_trap_score") or 0.0)
            de_risk = (res.get("diversionary_escalation_risk") or 0.0)
            res_text += (
                f"\n[bold magenta]Digital Enclosure Trap Score:[/bold magenta] {de_sc:.2f}  |  "
                f"[bold red]Kinetic Diversionary Escalation Risk:[/bold red] {de_risk:.2f}"
            )
        if any(
            res.get(k) is not None
            for k in [
                "cultural_grayzone_risk",
                "partisan_blowback_risk",
                "abyssal_sovereignty_score",
                "trophic_cascade_risk",
                "cognitive_enclosure_risk",
                "bullion_dislocation_risk",
                "chronological_validity_score",
            ]
        ):
            cgr = (res.get("cultural_grayzone_risk") or 0.0)
            pbr = (res.get("partisan_blowback_risk") or 0.0)
            ass = (res.get("abyssal_sovereignty_score") or 0.0)
            tcr = (res.get("trophic_cascade_risk") or 0.0)
            cer = (res.get("cognitive_enclosure_risk") or 0.0)
            bdr = (res.get("bullion_dislocation_risk") or 0.0)
            cvs = (res.get("chronological_validity_score") or 0.0)
            res_text += (
                f"\n[bold yellow]Phases 253-259 Strategic Telemetry:[/bold yellow]\n"
                f"  [cyan]Cultural Grayzone Risk:[/cyan] {cgr:.2f}  |  "
                f"[red]Insurgency Blowback Risk:[/red] {pbr:.2f}  |  "
                f"[blue]Abyssal Sovereignty Score:[/blue] {ass:.2f}\n"
                f"  [green]Trophic Cascade Risk:[/green] {tcr:.2f}  |  "
                f"[magenta]Cognitive Enclosure Risk:[/magenta] {cer:.2f}  |  "
                f"[yellow]Bullion Dislocation Risk:[/yellow] {bdr:.2f}\n"
                f"  [bold white]Archaeo-Astronomical Chronology Validity:[/bold white] {cvs:.2f}"
            )
        if any(
            res.get(k) is not None
            for k in [
                "pnt_sovereignty_score",
                "ai_regulatory_moat_risk",
                "asymmetric_attrition_threat",
                "textual_fidelity_score",
                "cognitive_subversion_risk",
                "hydro_weaponization_resilience",
                "sacred_heritage_restitution_score",
                "transnational_extremism_threat_score",
            ]
        ):
            pnt = (res.get("pnt_sovereignty_score") or 0.0)
            aim = (res.get("ai_regulatory_moat_risk") or 0.0)
            aat = (res.get("asymmetric_attrition_threat") or 0.0)
            tfs = (res.get("textual_fidelity_score") or 0.0)
            csr = (res.get("cognitive_subversion_risk") or 0.0)
            hwr = (res.get("hydro_weaponization_resilience") or 0.0)
            shr = (res.get("sacred_heritage_restitution_score") or 0.0)
            tet = (res.get("transnational_extremism_threat_score") or 0.0)
            res_text += (
                f"\n[bold yellow]Phases 260-267 Strategic Telemetry:[/bold yellow]\n"
                f"  [cyan]PNT Autonomy Score:[/cyan] {pnt:.2f}  |  "
                f"[magenta]AI Regulatory Moat Risk:[/magenta] {aim:.2f}  |  "
                f"[red]Proxy Warfare Threat:[/red] {aat:.2f}\n"
                f"  [green]Sanskrit Textual Fidelity:[/green] {tfs:.2f}  |  "
                f"[yellow]Media Cognitive Capture Risk:[/yellow] {csr:.2f}  |  "
                f"[blue]Hydro Weaponization Resilience:[/blue] {hwr:.2f}\n"
                f"  [bold cyan]Sacred Murti Restitution:[/bold cyan] {shr:.2f}  |  "
                f"[bold red]Diaspora Sanctuary Threat:[/bold red] {tet:.2f}"
            )
        if any(
            res.get(k) is not None
            for k in [
                "bullion_sovereignty_score",
                "hydrocarbon_chokepoint_vulnerability_score",
                "cognitive_sovereignty_score",
                "nuclear_fuel_cycle_autonomy_score",
                "sovereign_bop_shield_score",
                "electoral_governance_stability_score",
            ]
        ):
            bss = (res.get("bullion_sovereignty_score") or 0.0)
            hcv = (res.get("hydrocarbon_chokepoint_vulnerability_score") or 0.0)
            css = (res.get("cognitive_sovereignty_score") or 0.0)
            nfa = (res.get("nuclear_fuel_cycle_autonomy_score") or 0.0)
            bop = (res.get("sovereign_bop_shield_score") or 0.0)
            egs = (res.get("electoral_governance_stability_score") or 0.0)
            res_text += (
                f"\n[bold yellow]Phases 268-273 Strategic Telemetry:[/bold yellow]\n"
                f"  [bold yellow]Bullion Physical Sovereignty:[/bold yellow] {bss:.2f}  |  "
                f"[bold red]Hydrocarbon Chokepoint Risk:[/bold red] {hcv:.2f}  |  "
                f"[bold green]Cognitive Cortical Immunity:[/bold green] {css:.2f}\n"
                f"  [bold cyan]Fast Breeder Nuclear Autonomy:[/bold cyan] {nfa:.2f}  |  "
                f"[bold blue]Sovereign BoP Shield:[/bold blue] {bop:.2f}  |  "
                f"[bold magenta]Electoral Stability Consensus:[/bold magenta] {egs:.2f}"
            )
        console.print("\n[bold yellow]=== STRATEGIC RESILIENCE & ESCALATION READINESS (LENSES 13-20) ===[/bold yellow]")
        console.print(Panel(res_text, title="Physical Caloric, Military, Subsea & Orbital Sovereignty Matrix", border_style="cyan"))

    # Analysis of Competing Hypotheses (ACH) Deep Reasoning Matrix
    if getattr(report, "ach_evaluation", None):
        ach = report.ach_evaluation
        console.print("\n[bold yellow]=== ANALYSIS OF COMPETING HYPOTHESES (ACH) DEEP REASONING MATRIX ===[/bold yellow]")
        ach_table = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
        ach_table.add_column("Causal Hypothesis", style="bold white", width=38)
        ach_table.add_column("Prior", style="dim", justify="right", width=8)
        ach_table.add_column("Likelihood", style="yellow", justify="right", width=12)
        ach_table.add_column("Posterior", style="bold green", justify="right", width=11)
        ach_table.add_column("Evidence Grounding", style="dim white", width=36)

        for h in ach.get("hypotheses", []):
            is_dom = (h.get("id") == ach.get("dominant_hypothesis_id"))
            p_style = "[bold green]" if is_dom else ""
            p_end = "[/bold green]" if is_dom else ""
            label_str = f"[bold yellow]* {h.get('label')}[/bold yellow]" if is_dom else h.get("label")
            ev_summary = f"{h.get('supporting_count', 0)} supporting, {h.get('contradicting_count', 0)} contradicting"
            ach_table.add_row(
                label_str,
                f"{h.get('prior', 0.25):.2f}",
                f"{h.get('likelihood', 0.50):.2f}",
                f"{p_style}{h.get('posterior', 0.25):.1%}{p_end}",
                ev_summary
            )
        console.print(ach_table)
        if ach.get("epistemic_warning"):
            console.print(Panel(
                f"[bold red]ACH CAUTION / TRUTH GUARD:[/bold red]\n{ach['epistemic_warning']}",
                border_style="red"
            ))

    # TIER 5: Strategic Inner Meaning (Civilizational & Geopolitical Synthesis)
    console.print("\n[bold yellow]=== TIER 5: STRATEGIC 'INNER MEANING' (CIVILIZATIONAL SYNTHESIS) ===[/bold yellow]")
    s = report.civilizational_synthesis
    co_line = f"\n\n[bold yellow]Chanakya Optics (Nīti Operational Vetting):[/bold yellow]\n{s['chanakya_optics']}" if s.get("chanakya_optics") else ""
    syn_text = (
        f"[bold yellow]The Civilizational Core:[/bold yellow]\n{s['civilizational_core']}\n\n"
        f"[bold yellow]Sanatan Dharmic Statecraft & Rajdharma (Bharat):[/bold yellow]\n{s['sanatan_dharmic_statecraft']}\n\n"
        f"[bold yellow]The Polycentric Strategic Endgame:[/bold yellow]\n{s['strategic_endgame']}{co_line}"
    )
    console.print(Panel(syn_text, title="The Civilizational & Kautilyan Matrix", border_style="yellow"))

    # Epistemic Arbitration Audit Log
    console.print("\n[bold dim cyan]--- EPISTEMIC TRUTH ARBITRATION AUDIT LOG ---[/bold dim cyan]")
    for entry in report.epistemic_arbitration_log:
        console.print(f"[dim]* {entry}[/dim]")
    console.print()

    # Strategic Persona Archetype Projection
    if persona and persona.lower() != "neutral":
        p_data = PersonaNarrator.apply_persona(report, persona)
        p_recs = "\n".join([f"  [bold green]*[/bold green] {r}" for r in p_data["strategic_recommendations"]])
        weights_str = ", ".join([f"{k} ({v}x)" for k, v in p_data.get("lens_weights", {}).items()])
        disclaimer_str = p_data.get("disclaimer", "")
        p_box = (
            f"[dim italic]{disclaimer_str}[/dim italic]\n\n"
            f"[bold cyan]Intellectual Tradition:[/bold cyan] {p_data['archetype_name']}\n"
            f"[bold yellow]Doctrinal Axis:[/bold yellow] {p_data['doctrinal_axis']}\n"
            f"[bold magenta]Prioritized Lens Weights:[/bold magenta] {weights_str}\n\n"
            f"[bold white]Executive Takeaway:[/bold white]\n{p_data['executive_takeaway']}\n\n"
            f"[bold green]Key Strategic Recommendations:[/bold green]\n{p_recs}"
        )
        console.print(Panel(p_box, title=f"[bold white on red] STRATEGIC PERSONA PROJECTION: {p_data['archetype_key'].upper()} ({p_data.get('board_tier', 'COUNCIL')}) [/bold white on red]", border_style="red"))
        console.print()

    # Track 1 Plain-Language Citizen Brief
    layman = getattr(report, "layman_intuitive_summary", None)
    if isinstance(layman, dict) and layman:
        t1 = layman.get("track_1_citizen_brief") or {}
        t1_bullets = "\n".join([f"  * {b}" for b in (t1.get("citizen_investor_bullets") or layman.get("layman_takeaways") or [])])
        t1_box = (
            f"[bold]{layman.get('headline', 'Plain-Language Summary')}[/bold]\n\n"
            f"{t1.get('summary') or (layman.get('core_metaphor') or {}).get('narrative', '')}\n\n"
            f"{t1_bullets}\n\n"
            f"[bold yellow]Bottom Line:[/bold yellow] {layman.get('verdict', '')}"
        )
        console.print(Panel(t1_box, title="[bold white on blue] TRACK 1: PLAIN-LANGUAGE CITIZEN & INVESTOR BRIEF [/bold white on blue]", border_style="blue"))
        console.print()

    if export:
        try:
            from .visualization import export_report
            exported = export_report(
                report,
                formats=export,
                output_dir=output_dir,
                persona=persona
            )
            if exported:
                export_lines = []
                for fmt, path in exported.items():
                    if fmt == "pdf_error":
                        export_lines.append(f"[bold yellow][!][/bold yellow] [yellow]PDF Notice:[/yellow] {path}")
                    else:
                        export_lines.append(f"[bold green][+][/bold green] [bold cyan]{fmt.upper()}:[/bold cyan] [underline]{path}[/underline]")
                console.print(Panel(
                    "\n".join(export_lines),
                    title="[bold white on green] SOVEREIGN DASHBOARD & MULTI-FORMAT EXPORTS (PHASE 72) [/bold white on green]",
                    border_style="green"
                ))
        except Exception as ex:
            console.print(f"[bold yellow][!][/bold yellow] [yellow]Export notice:[/yellow] {ex}")

    return report


def render_lenses_summary(summit_name: str = "BRICS 2026 Summit", persona: str = "neutral"):
    """Displays alignment scores and key findings from all registered lenses, optionally weighted by persona."""
    summit = SummitEvent(summit_name=summit_name, year=2026, host_country="India", location="New Delhi")
    
    # Check persona weights
    persona_weights = {}
    p_data = None
    if persona and persona.lower() != "neutral":
        from .arbitration.persona_narrator import PersonaNarrator
        key = persona.lower().strip()
        if key in PersonaNarrator.ARCHETYPES:
            p_data = PersonaNarrator.ARCHETYPES[key]
            persona_weights = p_data.get("lens_weights", {})

    title_suffix = f" (Persona Weighted: {persona.upper()})" if persona_weights else ""
    table = Table(title=f"The {len(LENS_REGISTRY)}-Lens Analytical Matrix Evaluation{title_suffix}", border_style="cyan")
    table.add_column("Lens #", style="bold white", width=6)
    table.add_column("Lens Name", style="bold cyan", width=34)
    table.add_column("Epistemic Tier", style="magenta", width=18)
    table.add_column("Alignment Score", style="green", width=16)
    table.add_column("Confidence", style="yellow", width=12)
    if persona_weights:
        table.add_column("Persona Weight", style="bold yellow", width=14)
    table.add_column("Primary Analytical Finding", style="white", width=45)

    for i, lens in enumerate(LENS_REGISTRY, 1):
        ev = lens.evaluate(summit)
        score_color = "green" if ev.alignment_score > 0.5 else "yellow" if ev.alignment_score > 0.3 else "red"
        row_items = [
            str(i),
            ev.lens_name,
            ev.primary_epistemic_tier.name,
            f"[{score_color}]{ev.alignment_score:+.2f}[/{score_color}]",
            f"{ev.confidence*100:.0f}%",
        ]
        if persona_weights:
            weight = persona_weights.get(lens.__name__, 1.0)
            w_str = f"[bold green]{weight:.1f}x[/bold green]" if weight > 1.0 else f"[dim]{weight:.1f}x[/dim]"
            row_items.append(w_str)
        row_items.append(ev.key_findings[0] if ev.key_findings else "N/A")
        table.add_row(*row_items)
    console.print(table)

    if p_data:
        console.print(Panel(
            f"[bold cyan]Intellectual Tradition:[/bold cyan] {p_data['name']}\n"
            f"[bold yellow]Doctrinal Axis:[/bold yellow] {p_data['doctrinal_axis']}\n\n"
            f"[bold white]Doctrinal Framing:[/bold white]\n{p_data['conceptual_framing']}",
            title=f"[bold white on red] STRATEGIC PERSONA PROFILE: {persona.upper()} [/bold white on red]",
            border_style="red"
        ))


def render_query_pipeline(prompt: str, persona: str = "neutral", export: Optional[str] = None, output_dir: str = "reports", auto_learn: bool = True):
    """Dynamically parses arbitrary user prompts, ingests open evidence, and executes calibrated forecasting."""
    # 1. Dynamic Query Deconstruction
    query = QueryParser.parse(prompt)

    
    resolved_preview_countries = QueryParser.resolve_target_countries(query)
    console.print(Panel(
        f"[bold yellow]Prompt Analyzed:[/bold yellow] \"{query.raw_prompt}\"\n\n"
        f"[bold cyan]Target Event:[/bold cyan] {query.target_summit} (Horizon: {query.year}) | "
        f"[bold cyan]Countries Detected:[/bold cyan] {', '.join(resolved_preview_countries)}\n"
        f"[bold cyan]Forensic Modules Required:[/bold cyan] Kinesics: {query.requires_kinesics} | Cash: {query.requires_cash_audit} | Negative Space: {query.requires_negative_space} | Civilizational: {query.requires_civilizational_depth} | India Timeline: {query.requires_india_timeline} | Demographic: {query.requires_demographic_audit} | Critical Minerals: {query.requires_minerals_audit} | Lawfare: {query.requires_lawfare_audit} | Epistemic Validation: {getattr(query, 'requires_epistemic_validation', False)} | Industrial Propulsion: {getattr(query, 'requires_industrial_propulsion', False)} | Corp R&D/IPR: {getattr(query, 'requires_corporate_rnd_ipr_contagion', False)} | Extraterritorial OEM: {getattr(query, 'requires_extraterritorial_oem_precursor_choke', False)} | Creator Audit: {getattr(query, 'requires_creator_channel_audit', False)}",
        title="[bold white on green] 1. DYNAMIC STRATEGIC QUERY DECONSTRUCTION [/bold white on green]",
        border_style="green"
    ))

    # 1B. Historical Calendar Mirrors & Anniversary Matching
    month_num = None
    day_num = None
    if query.focal_date:
        m_match = re.search(r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", query.focal_date.lower())
        d_match = re.search(r"(\d{1,2})", query.focal_date)
        if m_match:
            months = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
            month_num = months.index(m_match.group(1)[:3]) + 1
        if d_match:
            day_num = int(d_match.group(1))

    if month_num:
        try:
            store = EventStore()
            annivs = store.match_anniversaries(month_num, day_num)
            if annivs:
                console.print("\n[bold yellow]=== HISTORICAL CALENDAR MIRRORS & CIVILIZATIONAL TURNING POINTS (SQLite) ===[/bold yellow]")
                for a in annivs:
                    console.print(Panel(
                        f"[bold cyan]Historical Event:[/bold cyan] {a['event_title']} ({a['year']} AD) | [yellow]Region:[/yellow] {a['region']}\n"
                        f"[bold white]Summary:[/bold white] {a['historical_summary']}\n"
                        f"[bold green]Strategic Mirror Significance:[/bold green] {a['strategic_mirror_significance']}",
                        title=f"[bold white on magenta] HISTORICAL ANNIVERSARY MATCH: {a['month']}/{a['day']} [/bold white on magenta]",
                        border_style="magenta"
                    ))
        except Exception as exc:
            logger.debug("Historical anniversary lookup skipped: %s", exc)

    # 1C. Multi-Pillar Historical Chronology Arbitration (if detected)
    if getattr(query, "requires_chronology_arbitration", False):
        render_chronology_arbitration(query.raw_prompt)

    # 2. Ingest Sovereign Evidence & GDELT Telemetry
    console.print("\n[bold yellow]=== 2. INGESTING OPEN SOVEREIGN EVIDENCE & GLOBAL TELEMETRY ===[/bold yellow]")
    evidence_items = GDELTClient.query_events(query.target_summit, max_records=2) + SovereignRSSClient.fetch_primary_statements()
    for ev in evidence_items:
        console.print(f" [bold green][+][/bold green] [cyan]{ev.source_name}[/cyan] ({ev.source_type} - {ev.timestamp[:10]}): [dim]{ev.raw_text[:120]}...[/dim]")

    # Ingest user strategic query prompt as primary analytical claim
    import hashlib
    prompt_evidence = EvidenceItem(
        evidence_id=f"PROMPT-{hashlib.md5(query.raw_prompt.encode()).hexdigest()[:8]}",
        source_name="StrategicPromptInquiry",
        source_type="PRIMARY_USER_PROMPT",
        timestamp=f"{query.year}-01-01",
        raw_text=query.raw_prompt,
        reliability_weight=0.95,
        claim_type=ClaimType.GENERAL_INTEL
    )
    evidence_items.insert(0, prompt_evidence)

    # Ingest matching historical ground truth events from EventStore
    try:
        store = EventStore()
        prompt_tokens = [t for t in re.findall(r"[A-Za-z0-9_-]+", query.raw_prompt) if len(t) > 3]
        matched_events = []
        seen_event_ids = set()
        for tok in prompt_tokens:
            evs = store.query_events(tok)
            for ev in evs:
                eid = ev.get("event_id")
                if eid and eid not in seen_event_ids:
                    seen_event_ids.add(eid)
                    matched_events.append(ev)
        for me in matched_events:
            ev_item = EvidenceItem(
                evidence_id=me.get("event_id", "HIST-EVENT"),
                source_name=f"EventStore:{me.get('event_id')}",
                source_type="official_gazette",
                timestamp=me.get("event_date", f"{query.year}-01-01"),
                raw_text=f"{me.get('title', '')}: {me.get('summary', '')}",
                reliability_weight=0.98,
                claim_type=ClaimType.PHYSICAL_PRESENCE
            )
            evidence_items.append(ev_item)
            console.print(f" [bold green][+][/bold green] [magenta]EventStore Ground Truth Seed[/magenta] ([yellow]{me.get('event_id')}[/yellow]): [dim]{me.get('title', '')}[/dim]")
    except Exception:
        pass

    # Normalize into structured claims with batch SHA-256 wire deduplication
    all_claims = IngestionNormalizer.normalize_evidence_batch(evidence_items)

    # 3. Calibrated Forecasting & Scenario Engine (Bayesian Evidence Updated)
    strata = ForecastingEngine.generate_strata(
        query.target_summit,
        query.year,
        evidence_claims=all_claims,
        event_type=query.event_type,
        include_unmodeled=True
    )
    console.print("\n[bold yellow]=== 3. CALIBRATED FORECASTING & SCENARIO DECOMPOSITION (BAYESIAN UPDATED) ===[/bold yellow]")
    
    scenario_table = Table(title="Probabilistic Scenario Tree (Brier Calibrated)", border_style="yellow", show_lines=True)
    scenario_table.add_column("Scenario Branch", style="bold white", width=34)
    scenario_table.add_column("Probability", style="bold green", width=14)
    scenario_table.add_column("Key Drivers", style="cyan", width=38)
    scenario_table.add_column("Early Warning Indicators", style="magenta", width=36)

    for sc in strata.scenario_branches:
        prob_color = "green" if sc.probability > 0.5 else "yellow" if sc.probability > 0.2 else "red"
        scenario_table.add_row(
            sc.scenario_name,
            f"[{prob_color}]{sc.probability*100:.0f}%[/{prob_color}]",
            "; ".join(sc.key_drivers),
            "; ".join(sc.early_indicators)
        )
    console.print(scenario_table)

    forecast_box = "\n".join([
        f"[bold cyan]* Hypothesis:[/bold cyan] {f.target_hypothesis}\n"
        f"  [bold green]Calibrated Probability:[/bold green] {f.forecast_probability*100:.0f}% (90% CI: {f.confidence_interval_low*100:.0f}% - {f.confidence_interval_high*100:.0f}% | Horizon: {f.time_horizon_months}m)\n"
        f"  [dim]Epistemic Basis: {f.epistemic_basis}[/dim]"
        for f in strata.calibrated_forecasts
    ])
    console.print(Panel(forecast_box, title="Calibrated Probabilistic Forecasts (Persistent Ledger)", border_style="cyan"))

    # 4. Render 5-Tier Report
    console.print("\n[bold yellow]=== 4. EXECUTING 5-TIER MULTI-LENS TRUTH ARBITRATION ===[/bold yellow]")
    target_countries = QueryParser.resolve_target_countries(query)
    host_c = target_countries[0] if target_countries else "India"
    event_obj = SummitEvent(
        summit_name=query.target_summit,
        year=query.year,
        event_type=query.event_type,
        host_country=host_c,
        location=host_c,
        member_countries=target_countries,
        focal_date=query.focal_date,
        communique_text=prompt,
        metadata={"raw_prompt": prompt},
    )
    report = render_full_report(
        query.target_summit,
        query.year,
        persona=persona,
        target_event=event_obj,
        claims=all_claims,
        evidence_items=evidence_items,
        prioritized_lenses=query.prioritized_lenses,
        export=export,
        output_dir=output_dir,
        fixture_mode=False,
    )

    if auto_learn:
        try:
            from geo_engine.verification.learner import AutonomousLearner
            prompt_ev_ids = {
                ev.evidence_id
                for ev in (evidence_items or [])
                if getattr(ev, "source_type", "") == "PRIMARY_USER_PROMPT"
            }
            grounded_lines = [
                c.asserted_fact
                for c in (all_claims or [])
                if getattr(c, "source_evidence_id", "") not in prompt_ev_ids
                and not str(getattr(c, "asserted_fact", "")).strip().endswith("?")
            ]
            if grounded_lines:
                learner = AutonomousLearner()
                learner_res = learner.learn_from_text(
                    raw_text=" ".join(grounded_lines[:6]),
                    source_name="CLI Safe Quarantine Hook",
                    auto_promote=False,
                )
                harm_res = learner.auto_harmonize_quarantine(min_corroboration_count=3)
                console.print(
                    f"[dim][AUTO-QUARANTINE MEMORY] Session {learner_res['learning_session_id']} | "
                    f"Extracted: {learner_res['total_claims_extracted']} | Quarantined: "
                    f"{learner_res['retained_in_quarantine_count']} | Harmonized: {harm_res.get('promoted_count', 0)}[/dim]"
                )
        except Exception as exc:
            logger.warning("CLI auto-quarantine memory hook skipped: %s", exc)


def render_forecast_ledger(status: Optional[str] = None, resolve_id: Optional[str] = None, outcome: Optional[int] = None):
    """Displays and resolves persistent calibrated forecasts in SQLite ledger with Bayesian lens backpropagation."""
    store = EventStore()
    if resolve_id and outcome is not None:
        bayes_res = ForecastingEngine.resolve_forecast_with_bayesian_update(resolve_id, outcome, store=store)
        brier = bayes_res["brier_score"]
        upd_cnt = len(bayes_res.get("updated_multipliers") or {})
        console.print(
            f"[bold green][+][/bold green] Resolved forecast [cyan]{resolve_id}[/cyan] with outcome [yellow]{outcome}[/yellow]. "
            f"Brier score: [bold green]{brier:.4f}[/bold green] | Updated lens weights: [cyan]{upd_cnt}[/cyan]"
        )
        return

    records = store.get_forecast_ledger(status=status)
    if not records:
        console.print(f"[yellow]No forecast records found matching status={status}.[/yellow]")
        return

    table = Table(title=f"Calibrated Forecast Ledger (SQLite: events.db) [Count: {len(records)}]", border_style="cyan")
    table.add_column("Forecast ID", style="bold cyan", width=22)
    table.add_column("Target Date", style="yellow", width=12)
    table.add_column("Event / Summit", style="white", width=20)
    table.add_column("Hypothesis", style="bold white", width=36)
    table.add_column("Predicted", style="green", width=10)
    table.add_column("Outcome", style="magenta", width=10)
    table.add_column("Brier", style="bold yellow", width=10)
    table.add_column("Status", style="bold green", width=10)

    for r in records:
        out_str = str(r["actual_outcome"]) if r.get("actual_outcome") is not None else "N/A"
        brier_str = f"{r['brier_score']:.4f}" if r.get("brier_score") is not None else "N/A"
        table.add_row(
            r["forecast_id"],
            r.get("target_date", "N/A"),
            r.get("event_name", "N/A"),
            r["hypothesis"][:34] + "..." if len(r["hypothesis"]) > 34 else r["hypothesis"],
            f"{r['predicted_probability']*100:.0f}%",
            out_str,
            brier_str,
            r.get("status", "ACTIVE")
        )
    console.print(table)

    try:
        from .forecasting.calibration import ForecastingEngine
        brier_report = ForecastingEngine.compute_longitudinal_brier_from_store(event_store=store)
        if brier_report.get("status") == "LONGITUDINAL_CALIBRATED":
            console.print(Panel(
                f"[bold green]Longitudinal Brier Score (BS):[/bold green] [bold yellow]{brier_report['longitudinal_brier_score']:.4f}[/bold yellow] | "
                f"[bold green]Calibration Grade:[/bold green] [bold cyan]{brier_report['epistemic_calibration_grade']}[/bold cyan]\n"
                f"[dim]Backtested across {brier_report['total_resolved_forecasts']} resolved historical crises in SQLite forecast_ledger[/dim]",
                title="[bold yellow]LONGITUDINAL FORECAST BRIER CALIBRATION AUDIT[/bold yellow]",
                border_style="green"
            ))
    except Exception:
        pass


def render_video_intelligence(video_url: str, query: str):
    """Executes question-first video intelligence and prints timestamp citations and synthesis."""
    from geo_engine.video import VideoSynthesizer
    report = VideoSynthesizer.synthesize_video_query(video_url=video_url, query=query)

    console.print(Panel(
        f"[bold cyan]Video ID:[/bold cyan] {report.video_id}\n"
        f"[bold cyan]Canonical URL:[/bold cyan] {report.canonical_url}\n"
        f"[bold yellow]Query Question:[/bold yellow] {report.query}\n"
        f"[bold magenta]Transcript Mode:[/bold magenta] "
        + (
            "[red][T_UNTRANSCRIBED / QUARANTINED - Captions Disabled][/red]"
            if getattr(report, "transcripts_disabled", False)
            else (
                "[red][HTTP_429_RATE_LIMITED - Captions Blocked][/red]"
                if getattr(report, "rate_limited_429", False)
                else ("[yellow][Simulated Offline Fallback - Unverified][/yellow]" if report.is_simulated_transcript else "[green][Verified Captions][/green]")
            )
        ),
        title="Question-First Video Intelligence",
        border_style="cyan"
    ))

    console.print("\n[bold yellow]=== TIMESTAMPED CITATIONS & EVIDENCE JUMP LINKS ===[/bold yellow]")
    for item in report.cited_timestamps:
        console.print(f"* [bold green][{item['timestamp']}][/bold green] ({item['url']}): {item['text_snippet']}")

    console.print("\n[bold yellow]=== PHYSICAL REALITY VS. RHETORIC AUDIT ===[/bold yellow]")
    console.print(Panel(report.rhetoric_vs_reality_check, title="20-Lens Physical Audit", border_style="green"))

    console.print("\n[bold yellow]=== STRATEGIC SYNTHESIS ===[/bold yellow]")
    console.print(Panel(report.synthesis_markdown, title="Verifiable Intelligence Brief", border_style="yellow"))


def render_cascading_simulation(domain: str, severity: float = 0.8, description: str = "Exogenous Geopolitical Shock Event"):
    from .simulation import CascadingSimulationEngine, SimulationShock
    shock = SimulationShock(
        shock_id=f"shock_{domain}_{int(severity*100)}",
        domain=domain,
        description=description,
        severity=severity
    )
    res = CascadingSimulationEngine.simulate_shock(shock)
    console.print(Panel(
        f"[bold red]Cascading Shock Simulation: {shock.shock_id}[/bold red]\n"
        f"Domain: [cyan]{shock.domain}[/cyan] | Severity: [yellow]{shock.severity:.2f}[/yellow]\n"
        f"Systemic Vulnerability Index: [bold magenta]{res.systemic_vulnerability_index:.2f}[/bold magenta]",
        title="[bold yellow]Multi-Order Contagion Simulation[/bold yellow]",
        border_style="red"
    ))

    for order_name, impacts in [("Order 1: Direct Impacts", res.order_1_impacts),
                                ("Order 2: Secondary Contagion", res.order_2_impacts),
                                ("Order 3: Tertiary Realignment", res.order_3_impacts)]:
        tbl = Table(title=order_name, show_lines=True)
        tbl.add_column("Lens", style="bold cyan", width=24)
        tbl.add_column("Impact Score", justify="center", width=14)
        tbl.add_column("Mitigated", justify="center", width=12)
        tbl.add_column("Mechanism & Strategic Impact", style="white")
        for imp in impacts:
            mit_text = "[green]YES[/green]" if imp.mitigated_by_resilience else "[dim]NO[/dim]"
            tbl.add_row(imp.lens, f"{imp.impact_score:.2f}", mit_text, imp.mechanism)
        console.print(tbl)

    if res.recommended_mitigations:
        console.print("\n[bold green]Recommended Systemic Mitigations:[/bold green]")
        for m in res.recommended_mitigations:
            console.print(f" • {m}")


def render_game_theoretic_simulation(
    initiator: str = "China",
    target: str = "India",
    domain: str = "critical_minerals",
    severity: float = 0.85,
    action: str = "Export restrictions on sintered NdFeB permanent magnets",
    intent: str = "",
    persist: bool = False,
    session_id: Optional[str] = None
):
    from .simulation import GameTheoreticEngine

    res = GameTheoreticEngine.simulate_interaction(
        initiator_name=initiator,
        target_name=target,
        domain=domain,
        severity=severity,
        action_description=action,
        intent=intent,
        persist=persist,
        session_id=session_id
    )

    console.print(Panel(
        f"[bold white]{res.simulation_id}: Sequential Game-Theoretic Red-Team[/bold white]\n"
        f"[cyan]Initiator:[/cyan] {res.initiator.name} (Autonomy: {res.initiator.strategic_autonomy_score:.2f}, Risk: {res.initiator.risk_tolerance:.2f})\n"
        f"[cyan]Target:[/cyan] {res.target.name} (Autonomy: {res.target.strategic_autonomy_score:.2f}, Risk: {res.target.risk_tolerance:.2f})\n"
        f"[cyan]Equilibrium Stability Index:[/cyan] [bold yellow]{res.equilibrium_stability_index:.2f}[/bold yellow] | "
        f"[cyan]Spiral Risk:[/cyan] [bold red]{res.turn_3_backlash.escalation_spiral_risk:.2f}[/bold red]",
        title="[bold yellow]STRATEGIC RED-TEAMING & COUNTER-MOVE SIMULATION[/bold yellow]",
        border_style="yellow"
    ))

    tbl = Table(title="3-Turn Game-Theoretic Interaction Sequence", show_lines=True)
    tbl.add_column("Turn", justify="center", width=8, style="bold cyan")
    tbl.add_column("Actor & Direction", style="bold white", width=22)
    tbl.add_column("Domain / Category", justify="center", width=24)
    tbl.add_column("Severity / Metric", justify="center", width=18)
    tbl.add_column("Strategic Maneuver & Impact Rationale", style="white")

    tbl.add_row(
        "Turn 1",
        f"{res.turn_1_action.initiator} -> {res.turn_1_action.target}",
        res.turn_1_action.domain,
        f"{res.turn_1_action.severity:.2f}",
        f"{res.turn_1_action.action_description}\n[dim]Declared Intent: {res.turn_1_action.declared_intent}[/dim]"
    )
    tbl.add_row(
        "Turn 2",
        f"{res.turn_2_reaction.responder} (Counter)",
        f"{res.turn_2_reaction.counter_domain} ({res.turn_2_reaction.response_type})",
        f"{res.turn_2_reaction.severity:.2f}",
        f"{res.turn_2_reaction.action_description}\n[dim]Strategic Rationale: {res.turn_2_reaction.strategic_rationality}[/dim]"
    )
    tbl.add_row(
        "Turn 3",
        "Systemic Equilibrium",
        "Putnam Two-Level Game",
        f"Friction: {res.turn_3_backlash.domestic_political_friction:.2f}\nInflation: {res.turn_3_backlash.inflationary_backlash_score:.2f}",
        f"Alliance Shift: {res.turn_3_backlash.third_party_realignment}\n[green]Off-Ramp: {res.turn_3_backlash.de_escalation_off_ramp}[/green]"
    )
    console.print(tbl)

    console.print("\n[bold green]Strategic Payoff Assessment:[/bold green]")
    for actor_name, payoff in res.net_strategic_payoff.items():
        color = "green" if payoff >= 0 else "red"
        console.print(f" • {actor_name} Net Strategic Payoff: [{color}]{payoff:+.2f}[/{color}]")
    console.print(f"\n[italic]{res.summary}[/italic]")
    if persist:
        console.print(f"\n[bold green]✓ Campaign session persisted to EventStore:[/bold green] [cyan]{res.simulation_id}[/cyan]")


def render_mcmc_simulation(
    initiator: str = "India",
    target: str = "China",
    initial_state: str = "S1_GREY_ZONE_FRICTION",
    horizon_months: int = 24,
    num_simulations: int = 1000,
    seed_summit: Optional[str] = None
):
    """Executes and renders an Indefinite-Horizon MCMC stochastic conflict simulation."""
    from .simulation import MCMCGeopoliticalWargamer, MCMCScenarioConfig, ConflictState
    from .core.models import SummitEvent
    from .lenses import LENS_REGISTRY

    if seed_summit:
        event = SummitEvent(
            summit_name=seed_summit,
            year=2026,
            member_countries=[initiator, target]
        )
        evals = [lens_cls.evaluate(event) for lens_cls in LENS_REGISTRY]
        config = MCMCGeopoliticalWargamer.seed_from_lens_evaluations(
            evaluations=evals,
            initiator=initiator,
            target=target,
            horizon_months=horizon_months,
            num_simulations=num_simulations
        )
        console.print(f"[bold cyan][LENS_COUPLING][/bold cyan] Seeded MCMC parameters from 20-lens evaluation of '{seed_summit}'. Initial State: [bold yellow]{config.initial_state.name}[/bold yellow]")
    else:
        try:
            state_enum = getattr(ConflictState, initial_state.upper())
        except Exception:
            state_enum = ConflictState.S1_GREY_ZONE_FRICTION

        config = MCMCScenarioConfig(
            initiator_name=initiator,
            target_name=target,
            initial_state=state_enum,
            horizon_months=horizon_months,
            num_simulations=num_simulations
        )

    res = MCMCGeopoliticalWargamer.simulate_campaign(config)

    console.print(Panel(
        f"[bold white]{res.simulation_id}: Indefinite-Horizon MCMC Wargaming Campaign[/bold white]\n"
        f"[cyan]Initiator:[/cyan] {res.initiator} vs [cyan]Target:[/cyan] {res.target}\n"
        f"[cyan]Horizon:[/cyan] {res.horizon_months} Months | [cyan]Monte Carlo Iterations:[/cyan] {res.num_simulations}\n"
        f"[cyan]Negotiated Settlement Probability:[/cyan] [bold green]{res.settlement_probability * 100:.1f}%[/bold green] | "
        f"[cyan]High-Intensity Escalation Risk:[/cyan] [bold red]{res.high_intensity_escalation_probability * 100:.1f}%[/bold red]\n"
        f"[cyan]Strategic Verdict:[/cyan] [bold yellow]{res.resilience_verdict}[/bold yellow]",
        title="[bold yellow]MCMC STOCHASTIC WARGAMING & ATTRITION SIMULATION[/bold yellow]",
        border_style="yellow"
    ))

    tbl = Table(title=f"MCMC Trajectory Milestones ({res.horizon_months} Months)", show_lines=True)
    tbl.add_column("Month", justify="center", width=8, style="bold cyan")
    tbl.add_column("Dominant State", justify="center", width=28, style="bold white")
    tbl.add_column("Deterrence", justify="center", width=12)
    tbl.add_column("Grey-Zone", justify="center", width=12)
    tbl.add_column("Economic", justify="center", width=12)
    tbl.add_column("Localized", justify="center", width=12)
    tbl.add_column("Escalated", justify="center", width=12)
    tbl.add_column("Settlement", justify="center", width=12)

    sample_months = sorted(list(set([0, max(1, res.horizon_months // 4), max(2, res.horizon_months // 2), max(3, (res.horizon_months * 3) // 4), res.horizon_months])))

    for m in sample_months:
        if m < len(res.trajectories):
            traj = res.trajectories[m]
            d = traj.distribution
            tbl.add_row(
                f"M{traj.month:02d}",
                traj.dominant_state.name,
                f"{d.get(ConflictState.S0_DETERRENCE_EQUILIBRIUM, 0.0)*100:.1f}%",
                f"{d.get(ConflictState.S1_GREY_ZONE_FRICTION, 0.0)*100:.1f}%",
                f"{d.get(ConflictState.S2_ECONOMIC_ATTRITION, 0.0)*100:.1f}%",
                f"{d.get(ConflictState.S3_LOCALIZED_KINETIC, 0.0)*100:.1f}%",
                f"{d.get(ConflictState.S4_HIGH_INTENSITY_ESCALATION, 0.0)*100:.1f}%",
                f"{d.get(ConflictState.S5_NEGOTIATED_SETTLEMENT, 0.0)*100:.1f}%",
            )
    console.print(tbl)

    console.print("\n[bold green]Expected Cumulative Economic Loss:[/bold green]")
    for actor_name, loss in res.expected_economic_loss_usd_b.items():
        console.print(f" • {actor_name}: [bold red]${loss:.2f} Billion USD[/bold red]")
    console.print(f"\n[italic]{res.summary}[/italic]")


def render_audit_ingestion(audit_path: str):
    """Parses a forensic audit markdown document and persists normalized claims into EventStore SQLite."""
    import os
    from .ingestion.telemetry_adapter import MacroTelemetryAdapter
    from .storage.event_store import EventStore

    resolved_path = os.path.abspath(audit_path)
    if not os.path.exists(resolved_path):
        console.print(f"[bold red][ERROR][/bold red] Audit file not found: {resolved_path}")
        sys.exit(1)

    console.print(f"\n[bold cyan]=== INGESTING FORENSIC AUDIT TELEMETRY INTO EVENT STORE ===[/bold cyan]")
    console.print(f"[dim]Audit Source File: {resolved_path}[/dim]")

    claims = MacroTelemetryAdapter.extract_claims_from_audit_markdown(resolved_path)
    if not claims:
        console.print(f"[yellow]No structured audit claims extracted from {resolved_path}.[/yellow]")
        return

    store = EventStore()
    ingested_count = MacroTelemetryAdapter.ingest_to_event_store(claims, store=store)

    tbl = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
    tbl.add_column("Claim ID", style="bold cyan", width=18)
    tbl.add_column("Tier", justify="center", width=10)
    tbl.add_column("Target Lenses", style="green", width=32)
    tbl.add_column("Summary / Asserted Fact", style="white")

    for c in claims[:12]:
        tbl.add_row(
            c.claim_id,
            f"Tier {c.epistemic_tier.value}",
            ", ".join(c.target_lenses),
            c.asserted_fact[:95] + "..." if len(c.asserted_fact) > 95 else c.asserted_fact
        )

    console.print(tbl)
    console.print(f"\n[bold green]✓ Successfully normalized {len(claims)} audit findings and persisted {ingested_count} verified events into SQLite EventStore![/bold green]\n")


def render_chronology_arbitration(event_name: str = "Mahabharata War Chronology"):
    """Executes multi-pillar cross-disciplinary chronology arbitration and renders terminal table."""
    from .arbitration import MultiPillarChronologyArbiter
    report = MultiPillarChronologyArbiter.arbitrate(event_name=event_name)

    console.print(f"\n[bold cyan]=== MULTI-PILLAR HISTORICAL CHRONOLOGY ARBITRATION (MPCA) ===[/bold cyan]")
    console.print(f"[dim]Disputed Event: {report.event_name} | Epistemic Sieve: 4 Orthogonal Evidentiary Pillars[/dim]\n")

    tbl = Table(box=box.ROUNDED, show_header=True, header_style="bold magenta")
    tbl.add_column("Rank", justify="center", width=6)
    tbl.add_column("Epoch (BCE)", justify="center", style="bold cyan", width=12)
    tbl.add_column("Model / Hypothesis", style="white", width=34)
    tbl.add_column("Astro (Degeneracy)", justify="center", width=18)
    tbl.add_column("Arch / C14", justify="center", width=12)
    tbl.add_column("Hydro-Geo", justify="center", width=12)
    tbl.add_column("BORI Text", justify="center", width=12)
    tbl.add_column("Coherence", justify="center", style="bold green", width=12)
    tbl.add_column("Collision", justify="center", width=14)

    for i, c in enumerate(report.ranked_candidates, 1):
        coll_str = "[bold red]YES (0.25x)[/bold red]" if c.has_material_culture_collision else "[green]No[/green]"
        coh_color = "bold green" if c.composite_coherence_score > 0.70 else "yellow" if c.composite_coherence_score > 0.40 else "red"
        astro_str = f"{c.pillar_scores.astronomy_score:.2f} (d={c.pillar_scores.astronomy_degeneracy_factor:.2f})"
        tbl.add_row(
            str(i),
            f"{c.proposed_year_bce} BCE",
            c.label,
            astro_str,
            f"{c.pillar_scores.archaeology_score:.2f}",
            f"{c.pillar_scores.hydro_geology_score:.2f}",
            f"{c.pillar_scores.textual_provenance_score:.2f}",
            f"[{coh_color}]{c.composite_coherence_score:.4f}[/{coh_color}]",
            coll_str
        )

    console.print(tbl)

    res_box = (
        f"[bold green]Dominant Consensus Candidate:[/bold green] {report.dominant_candidate_label}\n"
        f"[bold yellow]Composite Coherence Score:[/bold yellow] {report.dominant_coherence_score:.4f}\n"
    )
    if report.epistemic_warning:
        res_box += f"\n[bold magenta]Epistemic Warning / Guardrail:[/bold magenta]\n{report.epistemic_warning}\n"

    console.print(Panel(res_box, title="[bold white on blue] MPCA ARBITRATION CONSENSUS VERDICT [/bold white on blue]", border_style="cyan"))


def render_conversation_learning(text_or_path: Optional[str] = None, subject: Optional[str] = None, session_id: Optional[str] = None, text: Optional[str] = None) -> None:
    """Renders autonomous conversation self-learning and distillation results."""
    from .ingestion.chat_distiller import ChatConversationDistiller
    import pathlib

    target = text if text is not None else (text_or_path or "")
    content = target
    p = pathlib.Path(target)
    if p.exists() and p.is_file():
        content = p.read_text(encoding="utf-8")

    console.print(Panel(
        f"[bold cyan]Initiating Closed-Loop Conversation Self-Learning & Epistemic Distillation[/bold cyan]\n"
        f"[dim]Input Length: {len(content)} characters | Target Subject: {subject or 'Auto-Detect'}[/dim]",
        border_style="cyan"
    ))

    result = ChatConversationDistiller.distill_and_persist(
        conversation_text=content,
        session_id=session_id,
        entity_or_subject=subject
    )

    t = Table(title="Autonomous Epistemic Distillation Summary", border_style="green", box=box.ROUNDED)
    t.add_column("Attribute", style="bold white", width=26)
    t.add_column("Value / Forensic State", style="cyan")

    t.add_row("Status", f"[bold green]{result['status']}[/bold green]")
    t.add_row("Encounter ID", result["encounter_id"])
    t.add_row("Focal Subject / Entity", result["entity_or_subject"])
    t.add_row("Claims Extracted", str(result["claims_extracted"]))
    t.add_row("Claims Persisted to EventStore", f"[bold green]{result['claims_persisted']}[/bold green]")
    t.add_row("Primary Epistemic Tier", result["primary_epistemic_tier"])
    t.add_row("Longitudinal Memory Updated", "[bold green]YES (SQLite events.db)[/bold green]")

    console.print(t)


def render_studio_production(
    prompt: str,
    mode: str = "faceless",
    duration_minutes: float = 3.0,
    aspect_ratio: str = "16:9",
    output_dir: Optional[str] = "studio_output",
    cinema: bool = False,
    render: bool = False,
    pipeline: bool = False,
    resolution: Optional[str] = None,
    fps: int = 30,
    channel_name: Optional[str] = None,
    logo: Optional[str] = None,
    language: Optional[str] = None,
    max_exposition_sec: Optional[float] = None,
    series_id: str = "default",
    burn_subtitles: bool = True,
    tts_backend: str = "auto",
) -> None:
    """Renders autonomous video studio production package, scattered-notes cinema, or 7-stage creator pipeline."""
    from .studio import (
        AutonomousVideoStudio,
        VideoPresentationMode,
        AspectRatio,
        PipelineInputs,
        AutonomousCreatorPipeline,
    )
    import pathlib

    # Check if prompt points to a file containing scattered text
    p = pathlib.Path(prompt)
    raw_content = prompt
    if p.exists() and p.is_file():
        raw_content = p.read_text(encoding="utf-8")

    if pipeline:
        console.print(Panel(
            f"[bold cyan]AUTONOMOUS 7-STAGE YOUTUBE CREATOR PIPELINE[/bold cyan]\n"
            f"[dim]Topic: {raw_content[:80]} | Length: {duration_minutes}m | Aspect: {aspect_ratio} | FPS: {fps}[/dim]",
            border_style="cyan",
        ))
        out_res = AutonomousCreatorPipeline.run_pipeline(PipelineInputs(
            topic=raw_content,
            target_length_min=float(duration_minutes),
            aspect_ratio=aspect_ratio,
            resolution=resolution,
            fps=int(fps),
            channel_name=channel_name,
            logo_path=logo,
            language=language,
            max_exposition_sec=max_exposition_sec,
            burn_subtitles=burn_subtitles,
            series_id=series_id,
            tts_backend=tts_backend,
            output_dir=output_dir,
        ))
        t_pipe = Table(title=f"7-Stage Production Summary ({out_res['job_id']})", border_style="green", box=box.ROUNDED)
        t_pipe.add_column("Stage / Artifact", style="bold white", width=26)
        t_pipe.add_column("Verified Outcome", style="cyan")
        t_pipe.add_row("Overall Status", f"[bold green]{out_res['status']}[/bold green]")
        t_pipe.add_row("Creative Angle (Stage 1)", out_res["stage1"]["creative_angle"][:140] + "...")
        t_pipe.add_row("Scenes & Hook (Stage 2)", f"{len(out_res['stage2']['scenes'])} scenes | Hook={out_res['stage2']['scenes'][0]['estimated_duration_sec']}s")
        t_pipe.add_row("Reorg & QDT (Stage 3)", f"{len(out_res['stage3']['revised_scenes'])} scenes | Entropy={out_res['stage3']['emotion_entropy_ratio']} | Chars={len(out_res['stage3']['character_sheet'])}")
        t_pipe.add_row("Final Video (Stage 6)", f"[bold yellow]{out_res['final_video_path']}[/bold yellow] ({out_res['stage6']['total_duration_sec']}s)")
        t_pipe.add_row("QA Pass (Stage 7)", f"Passed={out_res['stage7_qa']['passed']} | Repairs={len(out_res['changelog']['repairs'])} | Captions={out_res['stage7_qa']['caption_coverage']:.1%}")
        t_pipe.add_row("Changelog", out_res["changelog_md_path"])
        console.print(t_pipe)
        return

    pres_mode = VideoPresentationMode.WITH_FACE_AVATAR if mode == "avatar" else VideoPresentationMode.FACELESS_DOCUMENTARY
    aspect = AspectRatio.PORTRAIT_9_16 if aspect_ratio == "9:16" else (AspectRatio.SQUARE_1_1 if aspect_ratio == "1:1" else AspectRatio.LANDSCAPE_16_9)

    if cinema:
        console.print(Panel(
            f"[bold magenta]AUTONOMOUS SCATTERED-STORY CINEMA STUDIO PRODUCTION[/bold magenta]\n"
            f"[dim]Mode: {pres_mode.value} | Duration: {duration_minutes}m | Aspect: {aspect.value}[/dim]\n"
            f"[dim]Input: {len(raw_content)} chars | Pipeline: StoryDistiller + CharacterContinuityEngine | Render: {render}[/dim]",
            border_style="magenta"
        ))

        result = AutonomousVideoStudio.produce_cinema_from_scattered_notes(
            raw_notes=raw_content,
            target_duration_minutes=duration_minutes,
            presentation_mode=pres_mode,
            aspect_ratio=aspect,
            export_dir=output_dir,
            render_video=render,
        )

        t = Table(title=f"Cinema Production Package: {result['package_id']}", border_style="magenta", box=box.ROUNDED)
        t.add_column("Attribute", style="bold white", width=24)
        t.add_column("Value / Forensic Detail", style="cyan")

        t.add_row("Status", f"[bold green]{result['status']}[/bold green]")
        t.add_row("Manifest ID", result["manifest_id"])
        t.add_row("Core Thesis", result["core_thesis"])
        t.add_row("Dramatic Hook", result["dramatic_hook"])
        t.add_row("Locked Characters", ", ".join(result["identified_characters"]) if result["identified_characters"] else "None")
        t.add_row("Locked Locations", ", ".join(result["identified_locations"]) if result["identified_locations"] else "None")
        t.add_row("Duration", f"{result['duration_sec']} seconds ({result['duration_minutes']} minutes)")
        t.add_row("Total Scenes", str(result["total_scenes"]))
        t.add_row("Languages", ", ".join(result["supported_languages"]).upper())
        t.add_row("Learned Claims (EventStore)", f"[bold green]{result.get('learned_claims_count', 0)} claims distilled & persisted[/bold green]")
        if result.get("export_info"):
            t.add_row("Export Directory", result["export_info"]["output_dir"])
            t.add_row("Batch Render Script", result["export_info"]["bat_script"])
            t.add_row("PowerShell Render Script", result["export_info"]["ps_script"])

        console.print(t)

        acts_tbl = Table(title="3-Act Dramatic Screenplay Breakdown", border_style="green", box=box.SIMPLE)
        acts_tbl.add_column("Act", width=10, style="bold yellow")
        acts_tbl.add_column("Dramatic Beat Narrative", style="white")
        acts_tbl.add_row("Act I", result["act_structure"]["act_1"])
        acts_tbl.add_row("Act II", result["act_structure"]["act_2"])
        acts_tbl.add_row("Act III", result["act_structure"]["act_3"])
        console.print(acts_tbl)

        if result.get("render_result"):
            rr = result["render_result"]
            r_tbl = Table(title="Local Binary Video Rendering Status (1080p Master)", border_style="bold green", box=box.ROUNDED)
            r_tbl.add_column("Render Attribute", style="bold white", width=24)
            r_tbl.add_column("Status & File Output", style="green")
            r_tbl.add_row("Render Engine Status", f"[bold green]{rr.get('status')}[/bold green]")
            r_tbl.add_row("Base Video Stream", str(rr.get("video_base_path", "N/A")))
            r_tbl.add_row("Broadcast Master MP4", f"[bold yellow]{rr.get('final_master_path', 'N/A')}[/bold yellow]")
            r_tbl.add_row("Clips Generated", str(rr.get("clips_count", 0)))
            r_tbl.add_row("Camera Motion Engine", "[cyan]Ken Burns Dynamic Zoom/Pan/Tilt (FFmpeg zoompan)[/cyan]")
            r_tbl.add_row("Ambient Soundscape", "[cyan]Procedural Sub-Bass Drone Pad (-22dB Ducking)[/cyan]" if rr.get("ambient_soundscape_mixed") else "[dim]Disabled[/dim]")
            size_mb = rr.get("output_size_bytes", 0) / (1024 * 1024)
            r_tbl.add_row("File Size", f"{size_mb:.2f} MB")
            console.print(r_tbl)

        console.print(Panel(
            f"[bold yellow]Multi-Audio Mux Recipe (YouTube Native):[/bold yellow]\n[green]{result['render_manifest']['multi_audio_mux_command']}[/green]",
            title="FFmpeg Command",
            border_style="yellow"
        ))
        return

    console.print(Panel(
        f"[bold cyan]AUTONOMOUS SOVEREIGN VIDEO STUDIO PRODUCTION[/bold cyan]\n"
        f"[dim]Topic: {prompt} | Mode: {pres_mode.value} | Duration: {duration_minutes}m | Aspect: {aspect.value}[/dim]",
        border_style="cyan"
    ))

    result = AutonomousVideoStudio.produce_video_package(
        topic_or_prompt=prompt,
        presentation_mode=pres_mode,
        target_duration_minutes=duration_minutes,
        aspect_ratio=aspect,
        export_dir=output_dir,
        render_video=render,
    )

    t = Table(title=f"Production Package: {result['package_id']}", border_style="green", box=box.ROUNDED)
    t.add_column("Attribute", style="bold white", width=24)
    t.add_column("Value / Forensic Detail", style="cyan")

    t.add_row("Status", f"[bold green]{result['status']}[/bold green]")
    t.add_row("Manifest ID", result["manifest_id"])
    t.add_row("Title", result["title"])
    t.add_row("Duration", f"{result['duration_sec']} seconds ({result['duration_minutes']} minutes)")
    t.add_row("Total Scenes", str(result["total_scenes"]))
    t.add_row("Languages", ", ".join(result["supported_languages"]).upper())
    if result.get("export_info"):
        t.add_row("Export Directory", result["export_info"]["output_dir"])
        t.add_row("Batch Render Script", result["export_info"]["bat_script"])
        t.add_row("PowerShell Render Script", result["export_info"]["ps_script"])

    console.print(t)

    if result.get("render_result"):
        rr = result["render_result"]
        r_tbl = Table(title="Local Binary Video Rendering Status (1080p Master)", border_style="bold green", box=box.ROUNDED)
        r_tbl.add_column("Render Attribute", style="bold white", width=24)
        r_tbl.add_column("Status & File Output", style="green")
        r_tbl.add_row("Render Engine Status", f"[bold green]{rr.get('status')}[/bold green]")
        r_tbl.add_row("Base Video Stream", str(rr.get("video_base_path", "N/A")))
        r_tbl.add_row("Broadcast Master MP4", f"[bold yellow]{rr.get('final_master_path', 'N/A')}[/bold yellow]")
        r_tbl.add_row("Clips Generated", str(rr.get("clips_count", 0)))
        size_mb = rr.get("output_size_bytes", 0) / (1024 * 1024)
        r_tbl.add_row("File Size", f"{size_mb:.2f} MB")
        console.print(r_tbl)

    # Print first 3 scenes preview
    scene_table = Table(title="Scene Storyboard Preview (First 3 Scenes)", border_style="blue", box=box.SIMPLE)
    scene_table.add_column("ID", width=4)
    scene_table.add_column("Timecode", width=12)
    scene_table.add_column("English Narrative", width=36)
    scene_table.add_column("Hindi Narrative", width=36)
    scene_table.add_column("Visual Prompt", width=32)

    for sc in result["script_package"]["scenes"][:3]:
        tc = f"{sc['timestamp_start_sec']}s - {sc['timestamp_end_sec']}s"
        scene_table.add_row(
            str(sc["scene_id"]),
            tc,
            sc["spoken_text"].get("en", "")[:80] + "...",
            sc["spoken_text"].get("hi", "")[:80] + "...",
            sc["visual_prompt"][:70] + "..."
        )

    console.print(scene_table)
    console.print(Panel(
        f"[bold yellow]Multi-Audio Mux Recipe (YouTube Native):[/bold yellow]\n[green]{result['render_manifest']['multi_audio_mux_command']}[/green]",
        title="FFmpeg Command",
        border_style="yellow"
    ))


def render_fact_verification(statement: str):
    """Executes the Evidence Intelligence & Fact Verification Engine and renders rich forensic output."""
    from .verification import FactVerificationEngine, VerificationVerdict

    console.print(Panel(
        f"[bold cyan]EVIDENCE INTELLIGENCE & FACT VERIFICATION ENGINE[/bold cyan]\n"
        f"[dim]Input: {statement}[/dim]",
        border_style="cyan"
    ))

    engine = FactVerificationEngine()
    report = engine.verify_text(statement)

    verdict_colors = {
        VerificationVerdict.VERIFIED: "bold green",
        VerificationVerdict.MOSTLY_ACCURATE: "green",
        VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT: "bold yellow",
        VerificationVerdict.DISPUTED: "bold blue",
        VerificationVerdict.UNSUPPORTED: "yellow",
        VerificationVerdict.FALSE: "bold red",
        VerificationVerdict.UNVERIFIABLE: "dim white",
    }
    v_color = verdict_colors.get(report.overall_verdict, "white")

    summary_tbl = Table(title=f"Verification Report: {report.report_id}", border_style="cyan", box=box.ROUNDED)
    summary_tbl.add_column("Audit Metric", style="bold white", width=26)
    summary_tbl.add_column("Evidence Grounding Detail", style="cyan")

    summary_tbl.add_row("Overall Verdict", f"[{v_color}]{report.overall_verdict.value}[/{v_color}]")
    summary_tbl.add_row("Composite Confidence", f"{report.composite_confidence:.2f} ([dim]{report.confidence_metadata.label}[/dim])")
    summary_tbl.add_row("Calibration Status", f"[yellow]{report.confidence_metadata.calibration_status}[/yellow] ({report.confidence_metadata.explanation})")
    summary_tbl.add_row("Claims Analyzed", str(report.total_claims_analyzed))
    summary_tbl.add_row("Verdict Breakdown", (
        f"[green]{report.verified_claims_count} Verified[/green] | "
        f"[yellow]{report.misleading_claims_count} Misleading[/yellow] | "
        f"[red]{report.false_claims_count} False[/red] | "
        f"[dim]{report.unverifiable_claims_count} Unverifiable[/dim]"
    ))
    summary_tbl.add_row("Executive Summary", report.executive_summary)
    summary_tbl.add_row("Reproducibility Hash", report.reproducibility_hash)
    console.print(summary_tbl)

    if report.claim_results:
        claims_tbl = Table(title="Atomic Claim Provenance & Verification Matrix", border_style="blue", box=box.SIMPLE_HEAVY)
        claims_tbl.add_column("Claim ID", width=14, style="bold")
        claims_tbl.add_column("Domain", width=18, style="magenta")
        claims_tbl.add_column("Extracted Proposition", width=36)
        claims_tbl.add_column("Verdict", width=16)
        claims_tbl.add_column("Conf.", width=6)
        claims_tbl.add_column("Evidentiary Rationale", width=38)

        for res in report.claim_results:
            c_color = verdict_colors.get(res.verdict, "white")
            prop_display = res.claim.extracted_proposition[:80] + ("..." if len(res.claim.extracted_proposition) > 80 else "")
            if res.claim.qualifiers:
                prop_display += f"\n[dim yellow]Qualifiers: {', '.join(res.claim.qualifiers)}[/dim yellow]"
            claims_tbl.add_row(
                res.claim.claim_id,
                res.claim.domain.value,
                prop_display,
                f"[{c_color}]{res.verdict.value}[/{c_color}]",
                f"{res.confidence_score:.2f}",
                res.verdict_rationale[:85] + ("..." if len(res.verdict_rationale) > 85 else "")
            )
        console.print(claims_tbl)


def render_quantum_evaluation(
    statement: str = "Multi-vector strategic alignment",
    c_west: float = 0.45,
    c_eurasia: float = 0.55,
    c_south: float = 0.70,
    kinetic_escalation_score: float = 0.20,
    collapse_threshold: float = 0.75,
):
    from geo_engine.lenses.deep_tech import QuantumInformationSieve

    q_res = QuantumInformationSieve.calculate_geopolitical_superposition(
        c_west=c_west,
        c_eurasia=c_eurasia,
        c_south=c_south,
        kinetic_escalation_score=kinetic_escalation_score,
        collapse_threshold=collapse_threshold,
    )
    pqc_res = QuantumInformationSieve.evaluate_pqc_sovereignty()
    obs_res = QuantumInformationSieve.calculate_channel_observer_disturbance()

    console.print(Panel(
        f"[bold cyan]QUANTUM INFORMATION & STRATEGIC SUPERPOSITION DIAGNOSTICS[/bold cyan]\n"
        f"Input Statement: [dim]{statement}[/dim]\n"
        f"Superposition Status: [bold magenta]{q_res['superposition_status']}[/bold magenta] | "
        f"Verdict: [bold yellow]{q_res['operational_verdict']}[/bold yellow]",
        title="[bold yellow]Quantum Strategic Radar[/bold yellow]",
        border_style="cyan"
    ))

    tbl = Table(title="State Vector & Entropy Calibration", box=box.ROUNDED)
    tbl.add_column("Parameter", style="bold white", width=28)
    tbl.add_column("Quantum Value / Metric", style="cyan")

    tbl.add_row("Normalized |Psi> Vector", f"{q_res['amplitudes']['west']:.2f}|W> + {q_res['amplitudes']['eurasia']:.2f}|E> + {q_res['amplitudes']['south']:.2f}|S>")
    tbl.add_row("Alignment Shannon Entropy", f"{q_res['alignment_entropy']:.4f} (Ratio: {q_res['entropy_ratio']:.2f})")
    tbl.add_row("Wavefunction Collapse", f"[red]{q_res['is_collapsed']}[/red] (Escalation: {kinetic_escalation_score:.2f} vs Threshold: {collapse_threshold:.2f})")
    tbl.add_row("PQC Vulnerability Score", f"{pqc_res['vulnerability_score']:.4f} ([yellow]{pqc_res['pqc_tier']}[/yellow])")
    tbl.add_row("Observer Channel Disturbance", f"{obs_res['measurement_disturbance']:.4f} ([green]Integrity: {obs_res['channel_integrity']:.4f}[/green])")
    console.print(tbl)


def render_chokepoint_sensitivity(
    crude_shock: float = 20.0,
    red_sea_blocked: bool = False,
    hormuz_risk: float = 0.30,
    buffer_months: float = 2.5,
):
    from geo_engine.lenses.food_security import EnergyFertilizerChokepointSieve

    e_res = EnergyFertilizerChokepointSieve.calculate_energy_macro_sensitivity(
        brent_price_shock_usd=crude_shock
    )
    n_res = EnergyFertilizerChokepointSieve.calculate_nutrient_chokepoint_vulnerability(
        red_sea_bab_el_mandeb_blocked=red_sea_blocked,
        strait_of_hormuz_risk_factor=hormuz_risk,
        domestic_soil_nutrient_buffer_months=buffer_months,
    )

    console.print(Panel(
        f"[bold red]ENERGY & AGRARIAN NUTRIENT CHOKEPOINT SENSITIVITY AUDIT[/bold red]\n"
        f"Crude Shock: [yellow]+${crude_shock:.1f}/bbl Brent[/yellow] | "
        f"Red Sea Blocked: [magenta]{red_sea_blocked}[/magenta] | "
        f"Hormuz Risk: [cyan]{hormuz_risk:.2f}[/cyan]",
        title="[bold yellow]Basal Vulnerability Simulator[/bold yellow]",
        border_style="red"
    ))

    tbl = Table(title="Macroeconomic & Food Security Passthrough", box=box.ROUNDED)
    tbl.add_column("Sovereign Metric", style="bold white", width=28)
    tbl.add_column("Calculated Impact", style="yellow")
    tbl.add_column("Strategic Severity Tier", style="cyan")

    tbl.add_row("Current Account Deficit (CAD)", f"+${e_res['cad_expansion_usd_b']} Billion USD (Projected: {e_res['projected_cad_gdp_pct']}% of GDP)", e_res["energy_stress_tier"])
    tbl.add_row("Consumer Price Index (CPI)", f"+{e_res['cpi_inflation_impact_pct']}% Headline Inflation", e_res["energy_stress_tier"])
    tbl.add_row("OMC Under-Recovery / Subsidy", f"₹{e_res['omc_under_recovery_crore_inr']:,.0f} Crore INR", e_res["energy_stress_tier"])
    tbl.add_row("Nutrient Chokepoint Score", f"{n_res['chokepoint_vulnerability_score']:.4f} (Buffer: {buffer_months} mos)", n_res["nutrient_security_tier"])
    tbl.add_row("Operational Mitigation", e_res["operational_verdict"] + "\n" + n_res["operational_verdict"], "ACTION REQUIRED")
    console.print(tbl)


def render_quarantine_learning(
    text: str,
    source_name: str = "Conversational Stream",
    auto_promote: bool = True,
    harmonize: bool = False,
):
    from geo_engine.verification.learner import AutonomousLearner

    learner = AutonomousLearner()
    res = learner.learn_from_text(raw_text=text, source_name=source_name, auto_promote=auto_promote)
    if harmonize:
        res["harmonization"] = learner.auto_harmonize_quarantine()

    harm_line = ""
    if "harmonization" in res:
        h = res["harmonization"]
        harm_line = f"\nQuarantine Harmonizer: [cyan]{h.get('harmonizer_status')}[/cyan] | Newly Promoted: [bold green]{h.get('promoted_count', 0)}[/bold green]"

    console.print(Panel(
        f"[bold green]GOVERNED AUTONOMOUS LEARNING & QUARANTINE PIPELINE[/bold green]\n"
        f"Session: [dim]{res['learning_session_id']}[/dim] | Source: [cyan]{res['source_name']}[/cyan]\n"
        f"Claims Extracted: [bold]{res['total_claims_extracted']}[/bold] | "
        f"Quarantined: [yellow]{res['quarantined_count']}[/yellow] | "
        f"Promoted to Verified: [bold green]{res['promoted_count']}[/bold green]" + harm_line,
        title="[bold yellow]Autonomous Safe Learner[/bold yellow]",
        border_style="green"
    ))

    if res["claims_summary"]:
        tbl = Table(title="Ingested Claims Learning Matrix", box=box.SIMPLE_HEAVY)
        tbl.add_column("Claim ID", width=14, style="bold")
        tbl.add_column("Domain", width=16, style="magenta")
        tbl.add_column("Proposition", width=40)
        tbl.add_column("Verdict", width=14)
        tbl.add_column("Status", width=22)

        for c in res["claims_summary"]:
            tbl.add_row(
                c["claim_id"],
                c["domain"],
                c["proposition"][:75] + ("..." if len(c["proposition"]) > 75 else ""),
                c["verdict"],
                f"[green]{c['learning_status']}[/green]" if "PROMOTED" in c["learning_status"] else f"[yellow]{c['learning_status']}[/yellow]"
            )
        console.print(tbl)


def render_channel_audit(channel_handle: str, max_results: int = 25):
    """CLI handler for Phase 467/468 checkpointed YouTube channel & stylometry audit."""
    from geo_engine.ingestion import CheckpointedYouTubeChannelIngestor
    from geo_engine.verification import EvidentiaryTriangulator
    from geo_engine.arbitration.synthesizer import audit_cross_video_batch_integrity

    ingestor = CheckpointedYouTubeChannelIngestor()
    api_res = ingestor.fetch_via_youtube_api_v3(channel_handle=channel_handle, max_results=max_results)
    cp = ingestor.store.get_channel_checkpoint(ingestor.normalize_handle(channel_handle)) or {}
    cred = EvidentiaryTriangulator.evaluate_creator_channel_credibility(
        unlisted_playlist_drift=float(cp.get("playlist_only_count", 0)),
        tab_total=max(1.0, float(cp.get("items_indexed", 100))),
    )
    batch_records = [
        {
            "media_id": str(v.get("media_id") or v.get("id") or ""),
            "channel": channel_handle,
            "title": str(v.get("title") or ""),
            "spoken_text": str(v.get("spoken_text") or v.get("description") or ""),
            "channel_host": str(v.get("channel_host") or v.get("host") or cp.get("primary_host") or ""),
            "reality_score": v.get("reality_score"),
            "guest": str(cp.get("guest") or ""),
        }
        for v in (api_res.get("videos") or api_res.get("items") or [])
        if isinstance(v, dict)
    ]
    batch_audit = audit_cross_video_batch_integrity(batch_records) if batch_records else {"cross_batch_flags": []}
    cross_flags = batch_audit.get("cross_batch_flags") or batch_audit.get("flags") or []

    console.print(Panel(
        f"[bold cyan]CHECKPOINTED CHANNEL & STYLOMETRY AUDIT (PHASE 467/468)[/bold cyan]\n"
        f"Handle: [bold yellow]{api_res.get('channel_handle')}[/bold yellow] | "
        f"Status: [bold green]{api_res.get('status')}[/bold green] | "
        f"Batch Coherence Flags ({len(cross_flags)}): [bold]{', '.join(cross_flags) if cross_flags else 'NONE'}[/bold]\n"
        f"Adjusted Source Credibility: [bold]{cred['adjusted_source_credibility']:.4f}[/bold] | "
        f"Tier: {cred['stylometry_audit']['creator_stylometry_tier']}",
        title="YouTube Channel Provenance Checkpoint",
        border_style="cyan",
    ))


def render_knowledge_library(
    query: str = "",
    domain: Optional[str] = None,
    council: Optional[str] = None,
    section: Optional[int] = None,
    reindex: bool = False,
    limit: int = 10
):
    from geo_engine.storage.event_store import EventStore

    store = EventStore()

    if reindex:
        console.print("[bold cyan][BSKM][/bold cyan] Re-indexing full knowledge library from source...")
        try:
            from scripts.build_knowledge_library import modularize_and_index_library
            modularize_and_index_library(store)
            total = store.count_knowledge_discourses()
            console.print(f"[bold green][OK][/bold green] Re-indexed {total} video discourses into SQLite events.db.")
        except Exception as e:
            console.print(f"[bold red][ERROR][/bold red] Re-indexing failed: {e}")
        return

    if section is not None:
        disc = store.get_knowledge_discourse_by_section(section)
        if not disc:
            console.print(f"[bold red][ERROR][/bold red] Section {section} not found in BSKM Knowledge Library.")
            return
        console.print(Panel(
            f"[bold cyan]BSKM SECTION {disc['section_number']}: {disc['title']}[/bold cyan]\n"
            f"Domain: [magenta]{disc['domain_category']}[/magenta] | Speaker: [yellow]{disc['source_speaker']}[/yellow]\n"
            f"Council Mentors: [green]{disc['council_members']}[/green]\n"
            f"Key Thesis: [white]{disc['key_thesis']}[/white]\n"
            f"Strategic Doctrine: [bold]{disc['strategic_doctrine']}[/bold]",
            title=f"Discourse ID: {disc['discourse_id']}",
            border_style="cyan"
        ))
        preview = disc["content_markdown"][:1200] + "..." if len(disc["content_markdown"]) > 1200 else disc["content_markdown"]
        console.print(Panel(
            preview,
            title="[bold yellow]Discourse Epistemic Excerpt[/bold yellow]",
            border_style="dim"
        ))
        return

    results = store.search_knowledge_discourses(query=query, domain=domain, council=council, limit=limit)
    total_in_db = store.count_knowledge_discourses()

    filter_desc = []
    if query:
        filter_desc.append(f"Query: '{query}'")
    if domain:
        filter_desc.append(f"Domain: '{domain}'")
    if council:
        filter_desc.append(f"Council: '{council}'")
    filter_str = " | ".join(filter_desc) if filter_desc else "All Discourses"

    console.print(Panel(
        f"[bold cyan]BHARAT-CENTRIC SOVEREIGN KNOWLEDGE MATRIX (BSKM) LIBRARY[/bold cyan]\n"
        f"Total Discourses in Database: [bold]{total_in_db}[/bold] | Filter: [yellow]{filter_str}[/yellow] | Matches Shown: [green]{len(results)}[/green]",
        title="[bold yellow]Video Intelligence Knowledge Router[/bold yellow]",
        border_style="cyan"
    ))

    if results:
        tbl = Table(title="Indexed Video Intelligence Discourses", box=box.SIMPLE_HEAVY)
        tbl.add_column("Sec", width=5, justify="right", style="bold")
        tbl.add_column("Title", width=38, style="white")
        tbl.add_column("Domain Category", width=25, style="magenta")
        tbl.add_column("Speaker / Council", width=20, style="yellow")
        tbl.add_column("Key Thesis", width=40, style="dim")

        for r in results:
            tbl.add_row(
                str(r["section_number"]),
                r["title"][:36] + ("..." if len(r["title"]) > 36 else ""),
                r["domain_category"][:23] + ("..." if len(r["domain_category"]) > 23 else ""),
                r["source_speaker"] if r["source_speaker"] != "General Epistemology" else r["council_members"][:18],
                r["key_thesis"][:38] + ("..." if len(r["key_thesis"]) > 38 else "")
            )
        console.print(tbl)
    else:
        console.print("[yellow]No video discourses matched the specified criteria.[/yellow]")


def main():
    parser = argparse.ArgumentParser(description="Geo-Economic & Geopolitical Intelligence Engine CLI")
    subparsers = parser.add_subparsers(dest="command", help="Sub-commands")


    # Command: quantum
    quantum_parser = subparsers.add_parser("quantum", help="Evaluate quantum information superposition and PQC resilience")
    quantum_parser.add_argument("statement", nargs="?", default="Multi-vector strategic alignment", help="Scenario or statement")
    quantum_parser.add_argument("--west", type=float, default=0.45, help="Western alignment amplitude")
    quantum_parser.add_argument("--eurasia", type=float, default=0.55, help="Eurasian alignment amplitude")
    quantum_parser.add_argument("--south", type=float, default=0.70, help="Global South alignment amplitude")
    quantum_parser.add_argument("--escalation", type=float, default=0.20, help="Kinetic escalation score (0.0 - 1.0)")
    quantum_parser.add_argument("--threshold", type=float, default=0.75, help="Collapse threshold (0.0 - 1.0)")

    # Command: chokepoint
    choke_parser = subparsers.add_parser("chokepoint", help="Evaluate basal energy crude shock and nutrient chokepoint sensitivity")
    choke_parser.add_argument("--crude-shock", type=float, default=20.0, help="Brent crude price shock in USD/bbl")
    choke_parser.add_argument("--red-sea-blocked", action="store_true", help="Red Sea / Bab-el-Mandeb transit blocked")
    choke_parser.add_argument("--hormuz-risk", type=float, default=0.30, help="Strait of Hormuz risk factor (0.0 - 1.0)")
    choke_parser.add_argument("--buffer-months", type=float, default=2.5, help="Domestic fertilizer buffer in months")

    # Command: quarantine-learn
    qlearn_parser = subparsers.add_parser("quarantine-learn", help="Run governed autonomous learning and quarantine ingestion")
    qlearn_parser.add_argument("text", help="Text to ingest, extract propositions, quarantine, and audit")
    qlearn_parser.add_argument("--source", default="Conversational Stream", help="Source provenance identifier")
    qlearn_parser.add_argument("--no-auto-promote", action="store_true", help="Do not auto-promote high-confidence claims")
    qlearn_parser.add_argument("--harmonize", action="store_true", help="Run corroborated quarantine harmonization scan")

    AVAILABLE_PERSONAS = list(PersonaNarrator.ARCHETYPES.keys())

    # Command: audit
    audit_parser = subparsers.add_parser("audit", help="Run full 5-tier audit on a summit")
    audit_parser.add_argument("--summit", default="BRICS 2026 Summit", help="Summit title")
    audit_parser.add_argument("--year", type=int, default=2026, help="Summit year")
    audit_parser.add_argument("--persona", default="neutral", choices=AVAILABLE_PERSONAS, help="Strategic analytical archetype projection")
    audit_parser.add_argument("--export", choices=["html", "pdf", "md", "all"], default=None, help="Export format for sovereign intelligence report")
    audit_parser.add_argument("--output-dir", default="reports", help="Directory to save exported files")

    # Command: learn
    learn_parser = subparsers.add_parser("learn", help="Autonomous self-learning: distill conversation/text into ClaimItems & persist to EventStore")
    learn_parser.add_argument("text", type=str, help="Conversation text or file path (.md / .txt) to distill and learn from")
    learn_parser.add_argument("--subject", default=None, help="Optional subject/entity label for diagnostic logging")
    learn_parser.add_argument("--session-id", default=None, help="Optional session ID for tracking")

    # Command: dashboard
    dash_parser = subparsers.add_parser("dashboard", help="Generate and export interactive sovereign intelligence dashboard")
    dash_parser.add_argument("--summit", default="BRICS 2026 Summit", help="Summit title or strategic event name")
    dash_parser.add_argument("--year", type=int, default=2026, help="Event year")
    dash_parser.add_argument("--persona", default="neutral", choices=AVAILABLE_PERSONAS, help="Strategic analytical archetype projection")
    dash_parser.add_argument("--export", choices=["html", "pdf", "md", "all"], default="all", help="Export formats for dashboard")
    dash_parser.add_argument("--output-dir", default="reports", help="Directory to save exported files")

    # Command: lenses
    lens_parser = subparsers.add_parser("lenses", help="Display evaluation across all registered lenses")
    lens_parser.add_argument("--summit", default="BRICS 2026 Summit", help="Summit title")
    lens_parser.add_argument("--persona", default="neutral", choices=AVAILABLE_PERSONAS, help="Strategic analytical archetype projection")

    # Command: query
    query_parser = subparsers.add_parser("query", help="Run natural-language query routing through dynamic lens activation")
    query_parser.add_argument("prompt", type=str, help="Analytical question or scenario prompt")
    query_parser.add_argument("--persona", default="neutral", choices=AVAILABLE_PERSONAS, help="Strategic analytical archetype projection")
    query_parser.add_argument("--export", choices=["html", "pdf", "md", "all"], default=None, help="Export format for sovereign intelligence report")
    query_parser.add_argument("--output-dir", default="reports", help="Directory to save exported files")
    query_parser.add_argument("--no-auto-learn", action="store_true", help="Disable post-query safe claim_quarantine capture")

    # Command: forecasts
    fc_parser = subparsers.add_parser("forecasts", help="Inspect and resolve calibrated strategic forecasts")
    fc_parser.add_argument("--status", choices=["ACTIVE", "RESOLVED"], default=None, help="Filter by forecast resolution status")
    fc_parser.add_argument("--resolve", type=str, default=None, help="Forecast ID to resolve")
    fc_parser.add_argument("--outcome", type=int, choices=[0, 1], default=None, help="Actual binary outcome (1=occurred, 0=did not occur)")

    # Command: video
    video_parser = subparsers.add_parser("video", help="Run multi-lens open-source video intelligence audit")
    video_parser.add_argument("--url", "-u", type=str, required=True, help="YouTube video or shorts URL")
    video_parser.add_argument("--query", "-q", type=str, required=True, help="Question to answer from video")

    # Command: simulate
    sim_parser = subparsers.add_parser("simulate", help="Run multi-order cascading shock simulation across lenses")
    sim_parser.add_argument("--domain", required=True, help="Originating domain/lens (e.g. petro_logistics, critical_minerals, institutional_lawfare)")
    sim_parser.add_argument("--severity", type=float, default=0.8, help="Shock severity magnitude (0.0 - 1.0)")
    sim_parser.add_argument("--description", default="Exogenous Geopolitical Shock Event", help="Description of shock event")

    # Command: red-team
    rt_parser = subparsers.add_parser("red-team", help="Run sequential 3-turn game-theoretic strategic red-teaming")
    rt_parser.add_argument("--initiator", default="China", help="Initiating sovereign actor")
    rt_parser.add_argument("--target", default="India", help="Target sovereign actor")
    rt_parser.add_argument("--domain", default="critical_minerals", help="Domain of opening move")
    rt_parser.add_argument("--severity", type=float, default=0.85, help="Severity magnitude (0.0 - 1.0)")
    rt_parser.add_argument("--action", default="Export restrictions on sintered NdFeB permanent magnets", help="Description of action")
    rt_parser.add_argument("--intent", default="", help="Declared intent of initiating move")
    rt_parser.add_argument("--persist", action="store_true", help="Persist wargame campaign session and turns into EventStore SQLite")
    rt_parser.add_argument("--session-id", default=None, help="Custom identifier for persistent wargame campaign")
    rt_parser.add_argument("--mcmc", action="store_true", help="Execute Indefinite-Horizon MCMC stochastic simulation across months")
    rt_parser.add_argument("--horizon-months", type=int, default=24, help="Horizon in months for MCMC simulation")
    rt_parser.add_argument("--simulations", type=int, default=1000, help="Number of Monte Carlo trajectories")
    rt_parser.add_argument("--initial-state", default="S1_GREY_ZONE_FRICTION", help="Initial conflict state for MCMC simulation")
    rt_parser.add_argument("--seed-summit", default=None, help="Summit name or strategic event to dynamically seed MCMC parameters via 20-lens outputs")

    # Command: chronology
    chrono_parser = subparsers.add_parser("chronology", help="Arbitrate disputed ancient historical and civilizational timelines")
    chrono_parser.add_argument("--event", default="Mahabharata War Chronology", help="Historical event or dispute name to arbitrate")

    # Command: ingest-audit
    ingest_parser = subparsers.add_parser("ingest-audit", help="Ingest forensic audit markdown findings into SQLite EventStore")
    ingest_parser.add_argument("path", nargs="?", default="FORENSIC_AUDIT_INDIA_1991_2026.md", help="Path to forensic audit markdown file")

    # Command: studio
    studio_parser = subparsers.add_parser("studio", help="Autonomous Sovereign Video Studio: Generate multilingual production packages & MP4s")
    studio_parser.add_argument("prompt", help="Topic or prompt for video production")
    studio_parser.add_argument("--mode", choices=["faceless", "avatar"], default="faceless", help="Visual presentation mode")
    studio_parser.add_argument("--duration", type=float, default=3.0, help="Target video length in minutes (0.5 to 45)")
    studio_parser.add_argument("--aspect", choices=["16:9", "9:16", "1:1"], default="16:9", help="Video framing aspect ratio")
    studio_parser.add_argument("--output-dir", default="studio_output", help="Output directory for generated packages and scripts")
    studio_parser.add_argument("--cinema", action="store_true", help="Enable scattered-notes story distillation and character continuity cinema mode")
    studio_parser.add_argument("--render", action="store_true", help="Compile and render actual 1080p MP4 broadcast video locally with FFmpeg and Edge-TTS")
    studio_parser.add_argument("--pipeline", action="store_true", help="Run full 7-stage autonomous YouTube creator pipeline (final_video.mp4 + changelog)")
    studio_parser.add_argument("--resolution", default=None, help="Target video resolution e.g. 1920x1080, 1280x720, 1080x1920")
    studio_parser.add_argument("--fps", type=int, default=30, help="Target frame rate (default: 30)")
    studio_parser.add_argument("--channel-name", default=None, help="Optional channel name for intro/outro & corner branding")
    studio_parser.add_argument("--logo", default=None, help="Optional PNG logo file path for channel branding")
    studio_parser.add_argument("--language", choices=["en", "hi", "bn", "sa"], default=None, help="Optional language override (otherwise inferred)")
    studio_parser.add_argument("--max-exposition-sec", type=float, default=None, help="Max exposition duration before beat split")
    studio_parser.add_argument("--series-id", default="default", help="Series identifier for persistent character reuse")
    studio_parser.add_argument("--no-burn-subs", action="store_true", help="Mux soft toggleable subtitles instead of burning ASS captions")

    # Command: mcp
    mcp_parser = subparsers.add_parser("mcp", help="Run Model Context Protocol (MCP) JSON-RPC 2.0 stdio server")

    # Command: verify
    verify_parser = subparsers.add_parser("verify", help="Run Evidence Intelligence & Fact Verification on statement or text")
    verify_parser.add_argument("statement", help="Statement, claim, speech excerpt, or article to verify")

    whistle_parser = subparsers.add_parser("whistle", help="Evaluate whistleblower payload, provenance, debt contagion & retributive liability")
    whistle_parser.add_argument("dossier_text", help="Whistleblower narrative, leaked memo, or transcript")
    whistle_parser.add_argument("--title", default="Whistleblower Disclosure", help="Title of the disclosure")
    whistle_parser.add_argument("--target", default="Target Enterprise", help="Target entity or organization")
    whistle_parser.add_argument("--domain", default="CORPORATE", choices=["CORPORATE", "DEFENSE", "ECOLOGY", "FINANCIAL", "HEALTHCARE", "HERITAGE"], help="Sectoral domain")
    whistle_parser.add_argument("--bsa-cert", action="store_true", help="Flag if electronic record certificate under BSA 2023 Sec 63 is present")

    dharmik_parser = subparsers.add_parser("dharmik", help="Evaluate scenario under Chanakya Neeti, Kautilya Arthashastra, and Sri Krishna Rajadharma")
    dharmik_parser.add_argument("scenario_text", help="Geopolitical, strategic, or treaty scenario text")
    dharmik_parser.add_argument("--title", default="Strategic Statecraft Scenario", help="Scenario title")
    dharmik_parser.add_argument("--target", default="Adversary / Partner State", help="Target nation or entity")
    dharmik_parser.add_argument("--swami", type=float, default=0.85, help="Swami leadership clarity score (0.0 to 1.0)")
    dharmik_parser.add_argument("--kosha", type=float, default=0.85, help="Kosha treasury depth score (0.0 to 1.0)")
    dharmik_parser.add_argument("--danda", type=float, default=0.85, help="Danda military deterrence score (0.0 to 1.0)")
    dharmik_parser.add_argument("--peace-exhausted", type=float, default=0.85, help="Peace initiatives exhausted ratio (0.0 to 1.0)")
    dharmik_parser.add_argument("--moha", type=float, default=0.20, help="Sentimental hesitation Moha index (0.0 to 1.0)")
    dharmik_parser.add_argument("--dharmopadha", type=float, default=0.20, help="Chanakya Dharmopadha moral/ideological risk (0.0 to 1.0)")
    dharmik_parser.add_argument("--arthopadha", type=float, default=0.25, help="Chanakya Arthopadha wealth inducement risk (0.0 to 1.0)")
    dharmik_parser.add_argument("--kamopadha", type=float, default=0.15, help="Chanakya Kamopadha vanity/honeytrap risk (0.0 to 1.0)")
    dharmik_parser.add_argument("--bhayopadha", type=float, default=0.30, help="Chanakya Bhayopadha coercion risk (0.0 to 1.0)")
    dharmik_parser.add_argument("--mantra-gupti", type=float, default=0.80, help="Chanakya Mantra-Gupti counsel secrecy index (0.0 to 1.0)")

    # Command: library (BSKM Knowledge Matrix)
    library_parser = subparsers.add_parser("library", help="Query and retrieve multi-domain video intelligence discourses from the BSKM Knowledge Library")
    library_parser.add_argument("--search", "-s", default="", help="Keyword search across 202+ indexed video discourses")
    library_parser.add_argument("--domain", "-d", default=None, help="Filter by domain category (e.g. cash flow, defense, deep-tech)")
    library_parser.add_argument("--council", "-c", default=None, help="Filter by Council mentor (e.g. Jaishankar, Doval, Ankit Shah, Amit Shah)")
    library_parser.add_argument("--section", "-n", type=int, default=None, help="Direct retrieval of specific Section number")
    library_parser.add_argument("--reindex", action="store_true", help="Rebuild modular files and reindex all discourses into SQLite")
    library_parser.add_argument("--limit", type=int, default=10, help="Maximum number of discourses to display (default: 10)")

    # Command: channel-audit (Phase 467/468 Checkpointed Ingestor & Stylometry)
    ch_parser = subparsers.add_parser("channel-audit", help="Audit a YouTube @Handle with SQLite checkpointed pagination and stylometry")
    ch_parser.add_argument("handle", help="YouTube channel handle (e.g., @ThinkSchool)")
    ch_parser.add_argument("--max-results", type=int, default=25, help="Maximum playlist items per checkpoint page")

    try:

        args = parser.parse_args()

        if args.command == "studio":
            render_studio_production(
                prompt=args.prompt,
                mode=getattr(args, "mode", "faceless"),
                duration_minutes=getattr(args, "duration", 3.0),
                aspect_ratio=getattr(args, "aspect", "16:9"),
                output_dir=getattr(args, "output_dir", "studio_output"),
                cinema=getattr(args, "cinema", False),
                render=getattr(args, "render", False),
                pipeline=getattr(args, "pipeline", False),
                resolution=getattr(args, "resolution", None),
                fps=getattr(args, "fps", 30),
                channel_name=getattr(args, "channel_name", None),
                logo=getattr(args, "logo", None),
                language=getattr(args, "language", None),
                max_exposition_sec=getattr(args, "max_exposition_sec", None),
                series_id=getattr(args, "series_id", "default"),
                burn_subtitles=not getattr(args, "no_burn_subs", False),
            )
        elif args.command == "dashboard":
            summit_title = getattr(args, "summit", "BRICS 2026 Summit")
            year = getattr(args, "year", 2026)
            persona = getattr(args, "persona", "neutral")
            export_fmt = getattr(args, "export", "all")
            out_dir = getattr(args, "output_dir", "reports")
            render_full_report(summit_title, year, persona=persona, export=export_fmt, output_dir=out_dir)
        elif args.command == "lenses":
            persona = getattr(args, "persona", "neutral")
            render_lenses_summary(args.summit, persona=persona)
        elif args.command == "query":
            persona = getattr(args, "persona", "neutral")
            export_fmt = getattr(args, "export", None)
            out_dir = getattr(args, "output_dir", "reports")
            auto_learn = not getattr(args, "no_auto_learn", False)
            render_query_pipeline(args.prompt, persona=persona, export=export_fmt, output_dir=out_dir, auto_learn=auto_learn)
        elif args.command == "chronology":
            event_name = getattr(args, "event", "Mahabharata War Chronology")
            render_chronology_arbitration(event_name)
        elif args.command == "forecasts":
            render_forecast_ledger(status=args.status, resolve_id=args.resolve, outcome=args.outcome)
        elif args.command == "video":
            render_video_intelligence(args.url, args.query)
        elif args.command == "simulate":
            render_cascading_simulation(args.domain, severity=args.severity, description=args.description)
        elif args.command == "red-team":
            if getattr(args, "mcmc", False):
                render_mcmc_simulation(
                    initiator=args.initiator,
                    target=args.target,
                    initial_state=getattr(args, "initial_state", "S1_GREY_ZONE_FRICTION"),
                    horizon_months=getattr(args, "horizon_months", 24),
                    num_simulations=getattr(args, "simulations", 1000),
                    seed_summit=getattr(args, "seed_summit", None)
                )
            else:
                render_game_theoretic_simulation(
                    initiator=args.initiator,
                    target=args.target,
                    domain=args.domain,
                    severity=args.severity,
                    action=args.action,
                    intent=args.intent,
                    persist=getattr(args, "persist", False),
                    session_id=getattr(args, "session_id", None)
                )
        elif args.command == "ingest-audit":
            render_audit_ingestion(args.path)
        elif args.command == "learn":
            render_conversation_learning(args.text, subject=getattr(args, "subject", None), session_id=getattr(args, "session_id", None))
        elif args.command == "mcp":
            from .mcp import run_stdio_server
            run_stdio_server()
        elif args.command == "whistle":
            import os
            from .arbitration.whistleblower import WhistleblowerDossier, SatyamevaSuchakaPipeline
            from rich.console import Console
            from rich.panel import Panel
            from rich.table import Table

            console = Console()
            dossier = WhistleblowerDossier(
                dossier_id="DOSSIER-" + os.urandom(4).hex().upper(),
                title=getattr(args, "title", "Whistleblower Disclosure"),
                target_entity=getattr(args, "target", "Target Enterprise"),
                domain=getattr(args, "domain", "CORPORATE"),
                narrative_text=args.dossier_text,
                has_bsa_cert=getattr(args, "bsa_cert", False),
            )
            eval_res = SatyamevaSuchakaPipeline.evaluate_dossier(dossier)
            console.print(Panel(
                f"[bold cyan]SATYAMEVA-SUCHAKA 2.0: WHISTLEBLOWER & FORENSIC SPEECH AUDIT[/bold cyan]\n"
                f"Target: [bold yellow]{eval_res.target_entity}[/bold yellow] | Domain: [bold green]{eval_res.domain}[/bold green]\n"
                f"Epistemic Classification: [bold]{eval_res.epistemic_classification}[/bold]\n"
                f"Composite Authenticity Index: [bold magenta]{eval_res.composite_sovereign_authenticity_index:.4f}[/bold magenta]\n"
                f"Operational Action: {eval_res.operational_action}",
                title="Sovereign Whistleblower Evaluation",
                border_style="cyan"
            ))

            t = Table(title="Analysis of Competing Hypotheses (ACH) - Whistleblower Truth State")
            t.add_column("Causal Hypothesis", style="bold")
            t.add_column("Probability", justify="right")
            for h, prob in eval_res.competing_hypotheses.items():
                t.add_row(h, f"{prob * 100:.2f}%")
            console.print(t)

            tc = Table(title="Sovereign Multi-Domain Council Perspectives")
            tc.add_column("Council Member", style="bold yellow")
            tc.add_column("Strategic Analysis & Directive")
            for member, comment in eval_res.council_perspectives.items():
                tc.add_row(member.replace("_", " "), comment)
            console.print(tc)
        elif args.command == "dharmik":
            import os
            from .arbitration.dharmik_statecraft import DharmikStatecraftDossier, DharmikStatecraftPipeline
            from rich.console import Console
            from rich.panel import Panel
            from rich.table import Table

            console = Console()
            dossier = DharmikStatecraftDossier(
                dossier_id="DHARMIK-" + os.urandom(4).hex().upper(),
                title=getattr(args, "title", "Strategic Statecraft Scenario"),
                target_nation_or_entity=getattr(args, "target", "Adversary / Partner State"),
                narrative_context=args.scenario_text,
                swami_leadership_clarity=getattr(args, "swami", 0.85),
                kosha_treasury_depth=getattr(args, "kosha", 0.85),
                danda_military_deterrence=getattr(args, "danda", 0.85),
                peace_initiatives_exhausted_ratio=getattr(args, "peace_exhausted", 0.85),
                sentimental_hesitation_moha=getattr(args, "moha", 0.20),
                dharmopadha_vulnerability=getattr(args, "dharmopadha", 0.20),
                arthopadha_vulnerability=getattr(args, "arthopadha", 0.25),
                kamopadha_vulnerability=getattr(args, "kamopadha", 0.15),
                bhayopadha_vulnerability=getattr(args, "bhayopadha", 0.30),
                mantra_gupti_secrecy_index=getattr(args, "mantra_gupti", 0.80),
            )
            eval_res = DharmikStatecraftPipeline.evaluate_scenario(dossier)
            co_dh = getattr(eval_res, "chanakya_optics", None) or {}
            co_dh_line = (
                f"\nChanakya Optics: [bold cyan]{co_dh.get('primary_upaya')}/{co_dh.get('secondary_upaya')}[/bold cyan] "
                f"({co_dh.get('asana_dhairya_stance')} | {co_dh.get('mitra_amitra_filter')})"
                if co_dh else ""
            )
            console.print(Panel(
                f"[bold cyan]DHARMIK STATECRAFT ENGINE: TRI-PILLAR BHARATIYA EVALUATION[/bold cyan]\n"
                f"Target: [bold yellow]{eval_res.target_nation_or_entity}[/bold yellow] | Policy: [bold green]{eval_res.optimal_sadgunya_policy}[/bold green]\n"
                f"Saptāṅga Health Score: [bold]{eval_res.kautilya_saptanga_score:.4f}[/bold]\n"
                f"Composite Sovereignty Index: [bold magenta]{eval_res.composite_dharmik_sovereignty_index:.4f}[/bold magenta]\n"
                f"Rājadharma Authorization: [bold red]{eval_res.rajadharma_authorization_tier}[/bold red]\n"
                f"Operational Directive: {eval_res.operational_directive}{co_dh_line}",
                title="Tri-Pillar Dharmik Statecraft Evaluation",
                border_style="yellow"
            ))

            t = Table(title="Competing Strategic Doctrines (ACH Normalization)")
            t.add_column("Strategic Doctrine", style="bold")
            t.add_column("Probability", justify="right")
            for h, prob in eval_res.competing_strategic_doctrines.items():
                t.add_row(h, f"{prob * 100:.2f}%")
            console.print(t)

            tc = Table(title=f"Complete {len(eval_res.council_perspectives)}-Member Sovereign Epistemic Council Directives")
            tc.add_column("Council Member", style="bold yellow")
            tc.add_column("Strategic Directive & Shastric Lens")
            for member, comment in eval_res.council_perspectives.items():
                tc.add_row(member.replace("_", " "), comment)
            console.print(tc)
        elif args.command == "verify":
            render_fact_verification(args.statement)
        elif args.command == "quantum":
            render_quantum_evaluation(
                statement=args.statement,
                c_west=getattr(args, "west", 0.45),
                c_eurasia=getattr(args, "eurasia", 0.55),
                c_south=getattr(args, "south", 0.70),
                kinetic_escalation_score=getattr(args, "escalation", 0.20),
                collapse_threshold=getattr(args, "threshold", 0.75),
            )
        elif args.command == "chokepoint":
            render_chokepoint_sensitivity(
                crude_shock=getattr(args, "crude_shock", 20.0),
                red_sea_blocked=getattr(args, "red_sea_blocked", False),
                hormuz_risk=getattr(args, "hormuz_risk", 0.30),
                buffer_months=getattr(args, "buffer_months", 2.5),
            )
        elif args.command == "quarantine-learn":
            render_quarantine_learning(
                text=args.text,
                source_name=getattr(args, "source", "Conversational Stream"),
                auto_promote=not getattr(args, "no_auto_promote", False),
                harmonize=getattr(args, "harmonize", False),
            )
        elif args.command == "channel-audit":
            render_channel_audit(
                channel_handle=args.handle,
                max_results=getattr(args, "max_results", 25),
            )
        elif args.command == "library":
            render_knowledge_library(
                query=getattr(args, "search", ""),
                domain=getattr(args, "domain", None),
                council=getattr(args, "council", None),
                section=getattr(args, "section", None),
                reindex=getattr(args, "reindex", False),
                limit=getattr(args, "limit", 10),
            )
        elif args.command == "audit" or args.command is None:


            summit_title = getattr(args, "summit", "BRICS 2026 Summit")
            year = getattr(args, "year", 2026)
            persona = getattr(args, "persona", "neutral")
            export_fmt = getattr(args, "export", None)
            out_dir = getattr(args, "output_dir", "reports")
            render_full_report(summit_title, year, persona=persona, export=export_fmt, output_dir=out_dir)
    except Exception as e:
        console.print(f"[bold red][ERROR][/bold red] CLI Execution Failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

