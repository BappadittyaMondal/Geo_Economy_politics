"""
Dynamic Query Parser and Strategic Intent Extractor.
Parses arbitrary natural language queries into structured analytical instructions,
extracting entities (countries, leaders, summits), temporal horizons, and prioritized lens foci.
"""

import re
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field



class StrategicQuery(BaseModel):
    """Structured analytical specification derived from an arbitrary user prompt."""
    raw_prompt: str
    target_summit: str = Field(default="Multilateral Summit")
    target_event: str = Field(default="Strategic Event")
    event_type: str = Field(default="SUMMIT")
    focal_date: Optional[str] = None
    year: int = Field(default=2026)
    target_countries: List[str] = Field(default_factory=list)
    secondary_summits: List[str] = Field(default_factory=list)
    target_leaders: List[str] = Field(default_factory=list)
    prioritized_lenses: List[str] = Field(default_factory=list)
    requires_kinesics: bool = False
    requires_cash_audit: bool = False
    requires_negative_space: bool = False
    requires_civilizational_depth: bool = False
    requires_india_timeline: bool = False
    requires_demographic_audit: bool = False
    requires_minerals_audit: bool = False
    requires_lawfare_audit: bool = False
    requires_chronology_arbitration: bool = False
    requires_abyssal_sovereignty: bool = False
    requires_trophic_biosecurity: bool = False
    requires_cognitive_sovereignty: bool = False
    requires_bullion_audit: bool = False
    requires_insurgency_audit: bool = False
    requires_quantum_statecraft: bool = False
    requires_grayzone_micro_signal: bool = False
    requires_pnt_autonomy: bool = False
    requires_ai_governance: bool = False
    requires_proxy_warfare: bool = False
    requires_textual_triangulation: bool = False
    requires_media_capture: bool = False
    requires_hydro_weaponization: bool = False
    requires_antiquity_restitution: bool = False
    requires_diaspora_sanctuary: bool = False
    requires_precious_metals: bool = False
    requires_hydrocarbon_chokepoints: bool = False
    requires_cognitive_resilience: bool = False
    requires_nuclear_autonomy: bool = False
    requires_bop_shield: bool = False
    requires_electoral_polarization: bool = False
    requires_refinery_sabotage: bool = False
    requires_hnwi_capital: bool = False
    requires_gold_repatriation: bool = False
    requires_multi_agent_consensus: bool = False
    requires_paleogenomics: bool = False
    requires_epistemic_triangulation: bool = False
    requires_soil_resilience: bool = False
    requires_dharmic_sovereignty: bool = False
    requires_sectoral_rotation: bool = False
    requires_island_net_security: bool = False
    requires_cbdc_surveillance: bool = False
    requires_interagency_synergy: bool = False
    requires_bank_crar: bool = False
    requires_bureaucratic_friction: bool = False
    requires_gan_radar: bool = False
    requires_high_altitude_airlift: bool = False
    requires_bigtech_algorithmic_sovereignty: bool = False
    requires_sacred_economy: bool = False
    requires_outward_asset_capture: bool = False
    requires_archaeo_astronomy: bool = False
    requires_black_projects: bool = False
    requires_trans_himalayan_hydrology: bool = False
    requires_predatory_dumping: bool = False
    requires_apaurusheya_epistemic: bool = False
    requires_sacred_heritage_encroachment: bool = False
    requires_narrative_inversion: bool = False
    requires_malacca_chokepoint: bool = False
    requires_ritual_ecological_sovereignty: bool = False
    requires_dharmic_constitutionalism: bool = False
    requires_partition_demystification: bool = False
    requires_canonical_epic_fidelity: bool = False
    requires_theological_apostasy_velocity: bool = False
    requires_aurobindonian_integration: bool = False
    requires_shastric_dietary_plurality: bool = False
    requires_archival_primary_source: bool = False
    requires_academic_gatekeeping: bool = False
    requires_succession_continuity: bool = False
    requires_linguistic_sprachbund: bool = False
    requires_indigenous_stem: bool = False
    requires_subaltern_memory: bool = False
    requires_industrial_attrition: bool = False
    requires_imperial_debt_overreach: bool = False
    requires_colonial_drain_extraction: bool = False
    requires_basel_gold: bool = False
    requires_mnemonic_fidelity: bool = False
    requires_mitrokhin_deep_state: bool = False
    requires_puranic_boundary: bool = False
    requires_polemics_ratio: bool = False
    requires_kishkindha_geography: bool = False
    requires_vedic_decolonization: bool = False
    requires_quantum_spacetime: bool = False
    requires_semiconductor_antitrust: bool = False
    requires_fcra_ecclesiastical: bool = False
    requires_cinematic_sacrality: bool = False
    requires_infrastructure_capex_multiplier: bool = False
    requires_classical_bullion_trade: bool = False
    requires_asymmetric_statutory_lawfare: bool = False
    requires_cryptographic_decentralization: bool = False
    requires_hormuz_escalation: bool = False
    requires_eurodollar_shadow_liquidity: bool = False
    requires_black_swan_disruption: bool = False
    requires_sovereign_gold_velocity: bool = False
    requires_geopolitical_speech_forensics: bool = False
    requires_sovereign_public_interest: bool = False
    requires_adversary_timing_correlation: bool = False
    requires_documentary_provenance: bool = False
    requires_bear_raid_derivative: bool = False
    requires_offshore_debt_covenant: bool = False
    requires_exfiltration_sanctuary: bool = False
    requires_retaliation_threat: bool = False
    requires_vigilance_remedy: bool = False
    requires_speech_kinesic_chromatic: bool = False
    requires_speech_omission: bool = False
    requires_tbml_customs: bool = False
    requires_defense_scada_tamper: bool = False
    requires_cultural_sacrality_breach: bool = False
    requires_perjury_retributive_liability: bool = False
    requires_qdt_whistleblower: bool = False
    requires_sovereign_capex_impact: bool = False
    requires_bis_hidden_fx_swap: bool = False
    requires_offshore_ubo_shell: bool = False
    requires_speech_to_balance_sheet_divergence: bool = False
    requires_kinesic_contextual_baseline: bool = False
    requires_chanakya_neeti_upadha: bool = False
    requires_kautilya_mandala_shadgunya: bool = False
    requires_krishna_rajadharma_exhaustion: bool = False
    requires_cloud_monopoly_fragility: bool = False
    requires_cognitive_deception_misdirection: bool = False
    requires_counter_intel_honeytrap: bool = False
    requires_maritime_net_security: bool = False
    requires_false_flag_narrative: bool = False
    requires_sovereign_cyber_extortion: bool = False
    requires_maritime_port_dual_use: bool = False
    requires_revealed_preference_divergence: bool = False
    requires_sovereign_debt_syndicate: bool = False
    requires_asymmetric_weapon_proliferation: bool = False
    requires_legacy_infra_obsolescence: bool = False
    requires_speculative_capex_overhang: bool = False
    requires_subnational_fragmentation_lawfare: bool = False
    requires_civilizational_epistemic_integrity: bool = False
    requires_algorithmic_cognitive_subversion: bool = False
    requires_critical_scada_hardware_backdoor: bool = False
    requires_circular_venture_valuation: bool = False
    requires_monopoly_patent_suppression: bool = False
    requires_sub_replacement_demographic_extinction: bool = False
    requires_physical_capex_multiplier: bool = False
    requires_open_system_asymmetric_infiltration: bool = False
    requires_dynastic_shadow_cabinet: bool = False
    requires_superpower_naval_coercion: bool = False
    requires_semiconductor_executive_kompromat: bool = False
    requires_media_intelligence_leak_timing: bool = False
    requires_generative_media_hegemony: bool = False
    requires_silicon_microcode_killswitch: bool = False
    requires_gpu_debt_contagion: bool = False
    # Phases 396-415: Sovereign Asymmetric War, Balance-Sheet Realism & Civilizational Sovereignty Matrix
    requires_informal_sector_divergence: bool = False
    requires_pboc_lgfv_liquidity_trap: bool = False
    requires_asymmetric_air_defense_cost_exchange: bool = False
    requires_hypersonic_glide_penetration: bool = False
    requires_sovereign_platform_regulatory_defiance: bool = False
    requires_institutional_cartel_cross_shareholding: bool = False
    requires_msme_solvency_asphyxiation: bool = False
    requires_nuclear_launch_under_attack_latency: bool = False
    requires_border_state_narco_fiscal_subversion: bool = False
    requires_trilateral_superpower_condominium_exclusion: bool = False
    requires_quantum_hndl_vulnerability: bool = False
    requires_diplomatic_nonverbal_optics: bool = False
    requires_cultural_religious_grayzone_lawfare: bool = False
    requires_critical_mineral_weaponization: bool = False
    requires_agrochemical_food_weaponization: bool = False
    requires_aviation_transit_slot_cartel: bool = False
    requires_airborne_command_survivability: bool = False
    requires_sub_tactical_honeytrap_espionage: bool = False
    requires_naval_electronic_warfare_suppression: bool = False
    requires_civilizational_epistemic_historiography: bool = False
    # Phases 416-433: Sovereign Forensic Sieves & Strategic Council Titans (18 Flags)
    requires_asymmetric_scada_blackout: bool = False
    requires_synchronized_media_cartel: bool = False
    requires_deep_state_banking_lawfare: bool = False
    requires_directed_energy_weapon: bool = False
    requires_multilateral_alliance_autonomy: bool = False
    requires_offshore_banking_repatriation: bool = False
    requires_foreign_intel_penetration: bool = False
    requires_cognitive_atrophy_displacement: bool = False
    requires_demographic_border_fortification: bool = False
    requires_algorithmic_faceless_procurement: bool = False
    requires_investigative_forensics_negative_space: bool = False
    requires_sovereign_debt_rollover_risk: bool = False
    requires_asymmetric_subversion_counter_penetration: bool = False
    requires_sovereign_capex_escape_velocity: bool = False
    requires_multipolar_hedging_reciprocal_leverage: bool = False
    requires_credit_rating_cartel_bias: bool = False
    requires_civilizational_jurisprudence_decolonial: bool = False
    requires_empirical_falsification_cryptographic: bool = False
    # Phases 434-440: Semiotic Iconography, Global Polycrisis Cascades & Sovereign Resilient Sieves
    requires_semiotic_deconstruction: bool = False
    requires_polycrisis_cascade: bool = False
    requires_cultural_religious_grayzone_subversion: bool = False
    requires_glp1_metabolic_shift: bool = False
    requires_leo_orbital_weaponization: bool = False
    requires_taiwan_semiconductor_choke: bool = False
    requires_electoral_lawfare_polarization: bool = False
    # Phases 441-447: Sovereign Forensic Sieves & Multilateral Autonomy Tensors
    requires_tripolar_condominium: bool = False
    requires_ai_labor_displacement: bool = False
    requires_diaspora_subversion: bool = False
    requires_gpu_export_chokepoint: bool = False
    requires_reer_appreciation_friction: bool = False
    requires_supranational_deep_state: bool = False
    requires_bullion_cyber_sovereignty: bool = False
    # Phases 448-449: Horizon Polycrisis & Multilateral Defense Interoperability
    requires_economist_polycrisis: bool = False
    requires_defense_interoperability: bool = False
    # Phase 450: Subcontinental Proxy Risk & Silicon Venture Oligarchies
    requires_subcontinental_proxy_risk: bool = False
    # Phase 454: Sovereign Cognitive Subterranean & Kinetic Interoperability
    requires_sovereign_hyper_resilience: bool = False
    # Phases 455-460 Capstones: Epistemic Validation & Sovereign Industrial Propulsion
    requires_epistemic_validation: bool = False
    requires_industrial_propulsion: bool = False
    # Phases 461-464: Sovereign Bullion/Marine/Brand, Impossible Trinity/OPSEC, Constitutional/Grayzone, Mother-Machine/Sonar/Hydrocide
    requires_bullion_marine_brand_sovereignty: bool = False
    requires_impossible_trinity_tbml_opsec: bool = False
    requires_constitutional_grayzone_proxy: bool = False
    requires_mother_machine_sonar_hydrocide: bool = False
    # Phase 465: Corporate R&D/IPR Leakage, Bank RWA Concentration & Brain-Gain
    requires_corporate_rnd_ipr_contagion: bool = False
    # Phase 466: Extraterritorial Allied-OEM Choke & Maritime Precursor Contraband
    requires_extraterritorial_oem_precursor_choke: bool = False
    # Phase 467: Checkpointed Creator Channel Ingestion & Stylometry Audit
    requires_creator_channel_audit: bool = False
    speaker_profiles: List[Dict[str, Any]] = Field(default_factory=list)
    confidence_threshold: float = Field(default=0.75, ge=0.0, le=1.0)



_COMPILED_WORD_PATTERNS: Dict[str, re.Pattern] = {}


def get_word_boundary_pattern(kw: str) -> re.Pattern:
    """Returns a compiled regex pattern matching kw at discrete word boundaries."""
    kw_key = kw.strip().lower()
    if kw_key not in _COMPILED_WORD_PATTERNS:
        escaped = re.escape(kw_key)
        pattern_str = r"(?<!\w)" + escaped + r"(?!\w)"
        _COMPILED_WORD_PATTERNS[kw_key] = re.compile(pattern_str, re.IGNORECASE)
    return _COMPILED_WORD_PATTERNS[kw_key]


class QueryParser:
    """Extracts geopolitical entities, temporal horizons, and analytical intent from raw text."""

    @classmethod
    def matches_keyword(cls, text: str, keyword: str) -> bool:
        r"""
        Determines whether a keyword matches within text with word-boundary isolation.
        Uses regex lookbehind/lookahead `(?<!\w)pattern(?!\w)` so short tokens
        (e.g., 'ai', 'sc', 'lac') do not match within larger words ('said', 'scale', 'black').
        """
        if not keyword or not text:
            return False
        return bool(get_word_boundary_pattern(keyword).search(text))

    SUMMIT_PATTERNS: Dict[str, str] = {
        r"\bbrics\b": "BRICS Summit",
        r"\bsco\b|shanghai cooperation": "SCO Summit",
        r"\bg[-\s]?20\b": "G20 Summit",
        r"\bg[-\s]?7\b": "G7 Summit",
        r"\bquad\b": "Quad Leaders Summit",
        r"\basean\b": "ASEAN Summit",
        r"\bbimstec\b": "BIMSTEC Summit",
        r"\bsaarc\b": "SAARC Regional Forum",
        r"\bimec\b": "IMEC Corridor Forum",
        r"\bunga\b|united nations": "UN General Assembly",
    }

    BLOC_DEFAULT_ROSTERS: Dict[str, List[str]] = {
        "G20 Summit": [
            "India", "USA", "China", "Germany", "Japan", "United Kingdom",
            "France", "Italy", "Canada", "Russia", "Brazil", "Australia",
            "South Korea", "South Africa", "Saudi Arabia", "Indonesia",
            "Mexico", "Argentina", "Turkey", "European Union", "African Union"
        ],
        "G7 Summit": ["USA", "United Kingdom", "France", "Germany", "Italy", "Japan", "Canada"],
        "Quad Leaders Summit": ["India", "USA", "Japan", "Australia"],
        "SCO Summit": [
            "India", "China", "Russia", "Pakistan", "Kazakhstan",
            "Kyrgyzstan", "Tajikistan", "Uzbekistan", "Iran", "Belarus"
        ],
        "BRICS Summit": [
            "India", "China", "Russia", "Brazil", "South Africa",
            "Iran", "Saudi Arabia", "UAE", "Egypt", "Ethiopia"
        ],
    }

    @classmethod
    def resolve_target_countries(
        cls,
        parsed_query: "StrategicQuery",
        default_countries: Optional[List[str]] = None,
    ) -> List[str]:
        """Single source of truth for bloc/event stakeholder resolution across CLI and MCP."""
        if getattr(parsed_query, "target_countries", None):
            return list(parsed_query.target_countries)
        summit_low = str(getattr(parsed_query, "target_summit", "") or "").lower()
        if "g20" in summit_low or "g-20" in summit_low:
            return list(cls.BLOC_DEFAULT_ROSTERS["G20 Summit"])
        if "g7" in summit_low or "g-7" in summit_low:
            return list(cls.BLOC_DEFAULT_ROSTERS["G7 Summit"])
        if "quad" in summit_low:
            return list(cls.BLOC_DEFAULT_ROSTERS["Quad Leaders Summit"])
        if "sco" in summit_low:
            return list(cls.BLOC_DEFAULT_ROSTERS["SCO Summit"])
        if "brics" in summit_low:
            return list(cls.BLOC_DEFAULT_ROSTERS["BRICS Summit"])
        if "verification" in summit_low:
            return ["Unverified Claim Subject"]
        if default_countries is not None:
            return list(default_countries)
        return list(cls.BLOC_DEFAULT_ROSTERS["BRICS Summit"])

    COUNTRY_PATTERNS: Dict[str, str] = {
        r"\bindia\b|\bindian\b|\bbharat\b|\bbharatiya\b": "India",
        r"\bchina\b|\bchinese\b|\bbeijing\b": "China",
        r"\brussia\b|\brussian\b|\bmoscow\b": "Russia",
        r"\bbrazil\b|\bbrazilian\b": "Brazil",
        r"\bsouth africa\b|\bsouth african\b": "South Africa",
        r"\biran\b|\biranian\b|\birenian\b|\birani\b|\btehran\b": "Iran",
        r"\bsaudi\b|\bsaudi arabia\b|\briyadh\b": "Saudi Arabia",
        r"\buae\b|\bemirates\b|\bdubai\b|\babu dhabi\b": "UAE",
        r"\begypt\b|\begyptian\b|\bcairo\b": "Egypt",
        r"\bethiopia\b|\bethiopian\b|\baddis\b": "Ethiopia",
        r"\bbangladesh\b|\bbangladeshi\b|\bdhaka\b": "Bangladesh",
        r"\bnepal\b|\bnepali\b|\bkathmandu\b": "Nepal",
        r"\bsri lanka\b|\bsri lankan\b|\bcolombo\b": "Sri Lanka",
        r"\bmyanmar\b|\bburma\b|\bburmese\b": "Myanmar",
        r"\bpakistan\b|\bpakistani\b|\bislamabad\b": "Pakistan",
        r"\bmaldives\b|\bmaldivian\b|\bmale\b": "Maldives",
        r"\bbhutan\b|\bbhutanese\b|\bthimphu\b": "Bhutan",
        r"\bspain\b|\bspanish\b|\bmadrid\b|\bandalucia\b": "Spain",
        r"\bmorocco\b|\bmoroccan\b|\brabat\b": "Morocco",
        r"\btaiwan\b|\btaiwanese\b|\btaipei\b": "Taiwan",
        r"\bukraine\b|\bukrainian\b|\bkyiv\b": "Ukraine",
        r"\busa\b|\bunited states\b|\bamerica\b|\bamerican\b|\bwashington\b": "USA",
        r"\bgermany\b|\bgerman\b|\bberlin\b": "Germany",
        r"\bjapan\b|\bjapanese\b|\btokyo\b": "Japan",
        r"\bunited kingdom\b|\bbritain\b|\bbritish\b|\blondon\b|\buk\b": "United Kingdom",
        r"\bfrance\b|\bfrench\b|\bparis\b": "France",
        r"\bitaly\b|\bitalian\b|\brome\b": "Italy",
        r"\bcanada\b|\bcanadian\b|\bottawa\b": "Canada",
        r"\baustralia\b|\baustralian\b|\bcanberra\b": "Australia",
        r"\bsouth korea\b|\bkorean\b|\bseoul\b": "South Korea",
        r"\bindonesia\b|\bindonesian\b|\bjakarta\b": "Indonesia",
        r"\bmexico\b|\bmexican\b|\bmexico city\b": "Mexico",
        r"\bargentina\b|\bargentine\b|\bbuenos aires\b": "Argentina",
        r"\bturkey\b|\bturkiye\b|\bturkish\b|\bankara\b": "Turkey",
        r"\beuropean union\b|\bbrussels\b": "European Union",
        r"\bafrican union\b": "African Union",
    }

    LEADER_PATTERNS: Dict[str, str] = {
        r"\bmodi\b": "Narendra Modi",
        r"\bxi\b|\bxi jinping\b": "Xi Jinping",
        r"\bputin\b": "Vladimir Putin",
        r"\blula\b": "Luiz Inacio Lula da Silva",
        r"\bpezeshkian\b": "Masoud Pezeshkian",
        r"\bmbs\b|\bmohammed bin salman\b": "Mohammed bin Salman",
        r"\bmbz\b": "Mohammed bin Zayed",
        r"\bsisi\b": "Abdel Fattah el-Sisi",
        r"\bhasina\b|\bsheikh hasina\b": "Sheikh Hasina",
        r"\byunus\b|\bmuhammad yunus\b": "Muhammad Yunus",
        r"\bnetaji\b|\bsubhas\b|\bsubhas chandra bose\b": "Netaji Subhas Chandra Bose",
        r"\boli\b|\bk\.?p\.?\s*oli\b": "K.P. Sharma Oli",
        r"\bdissanayake\b|\banura\b": "Anura Kumara Dissanayake",
        r"\bmuizzu\b": "Mohamed Muizzu",
        r"\bdoval\b|\bajit doval\b": "Ajit Doval",
        r"\bhimanta\b|\bhimanta biswa sarma\b|\bhbs\b": "Himanta Biswa Sarma",
        r"\bneeraj\b|\bneeraj atri\b": "Neeraj Atri",
        r"\bambedkar\b|\bbhimrao\b|\bbabasaheb\b": "B.R. Ambedkar",
        r"\bvandyke\b|\bvan dyke\b|\bmatthew vandyke\b": "Matthew VanDyke",
        r"\bansari\b|\bhamid ansari\b": "Hamid Ansari",
        r"\bsrijan\b|\bsrijan pal singh\b": "Srijan Pal Singh",
        r"\bsai deepak\b|\bj\.?\s*sai deepak\b": "J. Sai Deepak",
        r"\bmeenakshi\b|\bmeenakshi jain\b|\bdr meenakshi jain\b": "Dr. Meenakshi Jain",
        r"\bami\b|\bami ganatra\b": "Ami Ganatra",
        r"\bgaurav arya\b|\bmajor gaurav arya\b|\bmajor arya\b": "Major Gaurav Arya",
    }

    MILITARY_BORDER_KEYWORDS: List[str] = [
        "lac", "loc", "troop", "troops", "deployment", "standoff", "clash", "skirmish",
        "patrol", "patrolling", "artillery", "infantry", "galwan", "doklam", "tawang", "depasang", "demchok"
    ]
    DEMOGRAPHIC_BORDER_KEYWORDS: List[str] = [
        "infiltrat", "migrant", "migration", "ceuta", "melilla", "refugee",
        "asylum", "demographic", "andalucia", "schengen", "border fence", "human trafficking"
    ]

    COLLOQUIAL_ROUTING_MAP: Dict[str, List[str]] = {
        "food_security": ["khana peena", "roti", "kisan", "annadata", "fasal", "gehun", "chawal", "anaj", "food security", "food crisis", "grain shortage", "fertilizer subsidy", "ration", "crop failure", "urea shortage", "potash supply"],
        "military_readiness": ["fauji", "sena", "goli", "barood", "hathiyar", "fouj", "topkhana", "jang", "drone burnout", "cost exchange", "sm-2", "sm-6"],
        "geo_economist": ["dhandha", "paisa", "rupaya", "kamai", "vyapar", "karz", "byaj"],
        "cash_flow": ["munafe", "kharcha", "jama", "nikasi", "hundi"],
        "propaganda": ["afwah", "dhokhadhadi", "farzi khabar", "bhatkana", "propoganda", "hisab chukta", "hisaab chukta", "hisab karega", "settle scores", "oratorical priming", "antithetical priming"],
        "institutional_lawfare": ["kacheri", "adalat", "vakil", "mudda", "chori", "dharna", "samundari kanoon", "eez kanoon", "sc st act", "section 18a", "kashinath", "general category", "ancestral sin"],
        "hybrid_covert": ["vandyke", "van dyke", "mercenary trainer", "sons of liberty", "camp victoria", "managed off-ramp", "sovereign compromise", "hamid ansari", "tehran raw", "nusrat mirza"],
        "petro_logistics": ["tel", "petrol", "diesel", "jahaz", "tatt", "samundar", "sagar"],
        "subsea_cables": ["samundari tar", "subsea tar", "sagar cable", "undersea internet", "internet cable", "cable cut", "landing station", "undersea fiber", "data corridor"],
        "astro_politics": ["antriksh", "graha", "upagraha", "space defense", "space weapon", "orbital asset", "satellite navigation", "isro mission"],
        "civilizational": ["itihaas", "purana", "puratan", "parampara", "sanskriti"],
        "demographic_infiltration": ["diaspora under siege", "texas hanuman", "sb 403", "caste lawfare"],
        "deep_tech": ["stem dilution", "grievance curricula", "lab capex"]
    }

    LENS_KEYWORDS: Dict[str, List[str]] = {
        "deep_tech": ["ai", "deep tech", "quantum", "compute", "algorithm", "frontier tech", "supercomputer", "synthetic", "biotech", "avionics", "digital leash", "odin", "alis", "mission data file", "electronic sovereignty", "stem dilution", "grievance curricula", "engineering capex", "technological dividend", "demographic dividend liability", "hard engineering", "lab capex"],
        "history": ["historian", "treaty", "precedent", "historical", "panchsheel", "1962", "1971", "1993", "cold war", "bretton woods", "bandung", "partition", "kargil", "balakot", "galwan", "pokhran", "sindoor", "sykes-picot", "1947", "1998", "1999", "somnath", "nalanda", "tarain", "chola", "srivijaya", "shivaji", "swarajya", "reversal", "millennial", "1000 year", "watson", "bernays", "mkultra", "mockingbird", "who code", "1920", "1928", "1953", "1981", "nilesh oak", "arundhati vasistha", "5561 bce", "3067 bce", "3102 bce", "bori critical edition", "sanauli chariot", "saraswati desiccation", "chronology arbitration", "historical timeline", "kahuta", "kanishka", "air india 182", "sriperumbudur", "ic 814", "kandahar hijack", "1993 mumbai blasts", "sinauli", "sanauli", "rakhigarhi", "copper hoard", "ocp", "pgw", "antennae sword", "chariot vs cart", "paleogenomics", "adna", "bsip"],
        "civilizational": ["civilisition", "civilisation", "civilizational", "religious", "religous", "areligious", "meaning", "inner meaning", "civilization", "sanatan", "history", "kautilya", "chanakya neeti", "chanakya optics", "mandala", "rajdharma", "dharmashastra", "smriti", "sadachara", "deshadharma", "kuladharma", "shankaracharya", "peetham", "matha", "parampara", "sampradaya", "dharma", "reversal", "symbolic date", "calendar", "temporal", "panchanga", "swarajya", "nalanda", "saptanga", "swami", "amatya", "janapada", "durga", "kosha", "danda", "upeksha", "indrajala", "mitrabheda", "seven limbs", "state sovereignty", "itihasa", "itihaasa", "mahabharata timeline", "ramayana timeline", "nilesh oak", "bori", "kali yuga epoch", "paradiplomacy", "sub-national paradiplomacy", "mizo-chin", "chin refugee", "yma", "soli", "sons of liberty", "faith-based contractor", "evangelical corridor", "sinauli", "sanauli", "rakhigarhi", "copper hoard", "ocp", "rigveda 10.18", "inhumation", "shmashana", "paleogenomics", "adna", "sattra", "srimanta sankardev", "batadrava", "gamusa"],
        "geo_economist": ["economist", "economists", "geo-economic", "geoeconomic", "trilemma", "mundell-fleming", "cips", "mbridge", "swift", "de-dollarization", "dedollarization", "dedollar", "vostro", "current account", "gold reserve", "central bank gold", "sovereign debt", "srva", "trapped rupee", "capital recycling", "vostro recycling", "g-sec reinvestment", "trade gap", "under-invoicing", "china deficit", "gdp discrepancy", "double deflation", "single deflation", "iebr", "fuel tax"],
        "geopolitical": ["politician", "politicians", "geopolitics", "geopolitical", "diplomacy", "diplomatic", "power", "alliance", "rivalry", "border", "lac", "loc", "military", "troops", "standoff", "hedging", "security", "aukus", "imec", "i2u2", "quad", "bri", "belt and road", "game theory", "red team", "counter-move", "escalation spiral", "wargame campaign", "persistent campaign", "wargame session", "siliguri", "chicken's neck", "chickens neck", "chumbi", "doklam", "suwalki", "wakhan", "teesta", "rangpur", "pincer", "chokepoint kinetic"],
        "kinesics": ["bodylanguage", "body language", "photoshoot", "photo", "handshake", "posture", "gaze", "facial", "gamusa", "gamosa", "sartorial", "semiotic", "sartorial dissonance", "theatrical optics", "touch feet", "touching feet", "bowing", "is it true", "deepfake", "morphed", "cropped"],
        "cash_flow": ["cash", "investment", "fdi", "capex", "mou", "currency", "settlement", "money", "vostro", "funding", "npa write-off", "bad loan", "bank recapitalization", "haircut ratio", "ibc resolution", "write-off", "hawala", "d-company", "drone drop", "illicit finance", "crime-terror nexus", "syndicate liquidity", "asset freeze"],
        "propaganda": ["optics", "narrative", "narrative warfare", "viral", "fact check", "fact-check", "message", "propaganda", "spin", "media", "watson", "bernays", "behavioral conditioning", "fear marketing", "anxiety capture", "torches of freedom", "mkultra", "mockingbird", "breast-milk substitutes", "teleological", "social engineering", "engineering of consent", "guilt marketing", "psychological warfare", "turn approver", "approver", "deshdrohi", "vote chori", "vote theft", "hisab chukta", "hisaab chukta", "hisab karega", "settle scores", "karega ki nahi", "antithetical priming", "oratorical priming", "grievance priming"],
        "petro_logistics": ["crude", "oil", "energy", "tanker", "chokepoint", "malacca", "hormuz"],
        "bureaucratic_inertia": ["bureaucracy", "bureaucratic", "press note 3", "veto", "ndrc", "rbi", "mea", "commerce", "regulatory delay", "inter-ministerial", "inertia", "putnam", "two-level game", "domestic backlash", "ugc rollback", "de-reservation", "draft guidelines", "policy rollback", "executive retreat", "clerical overreach", "bureaucratic disconnect"],
        "digital_sovereignty": ["digital sovereignty", "semiconductor", "lithography", "asml", "tsmc", "chip", "chips", "huawei", "5g", "6g", "telecom ban", "navic", "beidou", "gps", "data sovereignty"],
        "hybrid_covert": ["hybrid", "covert", "grey zone", "gray zone", "sabotage", "subversion", "intelligence", "proxy", "espionage", "psyop", "ramming", "shouldering", "bow crossing", "hunain", "pns", "naval standoff", "sub-kinetic", "technical error", "steering failure", "crew error", "inexperience", "diversion", "maskirovka", "competing hypotheses", "ach", "why did it happen", "asymmetric response", "sequential move", "tipping point", "unknown gunmen", "doval", "offensive-defense", "kahuta", "spg", "special protection group", "sriperumbudur", "ic 814", "kandahar", "d-company", "ripudaman", "malik", "nijjar", "sanctuary", "safe haven", "extraterritorial", "vandyke", "van dyke", "matthew vandyke", "soli", "sons of liberty", "camp victoria", "ukrainian drone", "mercenary trainer", "fpv proliferation", "chin national army", "cna", "sovereign compromise", "sovereign asymmetry", "diplomatic deportation", "quattrocchi", "warren anderson", "mercenary off-ramp", "hamid ansari", "tehran raw", "nusrat mirza", "counter-intel vetting", "diplomatic compromise", "diplomatic deep state", "station compromise", "raw network compromise"],
        "india_timeline": ["bangladesh", "hasina", "yunus", "netaji", "ram mandir", "ayodhya", "siliguri", "chicken neck", "teesta", "bimstec", "saarc", "neighborhood", "neighborhood first", "mizoram", "manipur", "chin state", "indo-myanmar", "zokhawthar", "champhai"],
        "demographic_infiltration": ["infiltrat", "migrant", "migration", "ceuta", "melilla", "refugee", "asylum", "demographic", "andalucia", "schengen", "human trafficking", "rangpur", "siliguri", "chicken's neck", "illegal infiltration", "border demographic", "rohingya", "cross-border infiltration", "demographic balance", "border census", "gorukhuti", "char land", "sonowal", "imdt", "external aggression", "batadrava", "diaspora under siege", "sb 403", "caste lawfare", "texas hanuman", "statue of union", "nativist backlash", "h-1b ban", "diaspora fragility", "diaspora backlash", "sugar land"],
        "critical_minerals": ["rare earth", "mineral", "lithium", "cobalt", "semiconductor", "gallium", "germanium", "supply chain", "refining monopoly", "ndfeb", "magnet", "processing monopoly", "rare earth processing", "midstream", "nickel", "graphite", "neodymium", "heavy rare earth", "clean energy minerals", "lithium refinery"],
        "institutional_lawfare": ["fatf", "lawfare", "icc", "icj", "sanctions", "ofac", "asset freeze", "jurisdiction", "blacklisting", "constitution", "constitutional", "article 44", "ucc", "uniform civil code", "waqf", "fcra", "sc/st", "reservation", "fundamental rights", "hrce", "temple control", "judicial activism", "1991 agreement", "colregs", "buffer distance", "maritime accord", "rpa", "representation of the people", "booth level agent", "bla", "special intensive revision", "sir", "electoral roll", "vote chori", "vote theft", "turn approver", "election commission", "election petition", "form 7", "form 8", "form 17c", "voter list", "voter deletion", "default bail", "section 167", "section 188", "foreigners act compounding", "piecemeal chargesheet", "statutory off-ramp", "managed off-ramp", "maritime zone", "act 80", "unclos", "eez", "exclusive economic zone", "contiguous zone", "innocent passage", "transit passage", "fonop", "maritime boundary", "coastal state", "anti-piracy", "sattra", "char land", "batadrava", "gorukhuti", "dhalpur", "waqf board", "section 40", "imdt", "section 8a", "sc st act", "section 18a", "kashinath mahajan", "subhash kashinath", "anticipatory bail denial", "hisab chukta", "ancestral sin", "general category", "caste faultline", "creamy layer", "due process erosion"],
        "food_security": ["food", "food security", "fertilizer", "urea", "dap", "mop", "grain", "wheat", "rice", "famine", "buffer stock", "pds", "agriculture", "export ban", "water security", "monsoon", "groundwater", "indus waters", "teesta", "brahmaputra", "potassium", "fertilizer import", "soil nutrient", "fertilizer dependency", "rice ban", "wheat ban", "onion duty", "price stabilization", "farmer income", "anti-farmer", "grain shortage", "fertilizer subsidy", "caloric intake", "food crisis"],
        "military_readiness": ["military readiness", "orbat", "order of battle", "wwr", "war wastage", "ammunition", "air defense", "s-400", "tejas", "nuclear triad", "deterrence", "escalation ladder", "mobilization", "cyber", "electronic warfare", "dca", "fifth domain", "naval", "warship", "pns", "hunain", "sea control", "sea denial", "ramming", "shouldering", "rudder failure", "hydrodynamic", "seamanship", "watchstander", "mechanical failure", "f-35", "f35", "odin", "alis", "su-57", "su57", "mrfa", "stealth fighter", "digital leash", "kill-switch", "kill switch", "luneburg", "rcs", "radar cross section", "tarang shakti", "jodhpur air base", "avionics sovereignty", "drone burnout", "cost-exchange ratio", "cost exchange", "interceptor exhaustion", "sm-2", "sm-6", "shahed drone", "houthi drone", "magazine depth", "asymmetric drone burnout"],
        "subsea_cables": ["subsea", "subsea cable", "underwater cable", "fiber optic", "submarine cable", "seabed", "seabed mining", "hydrophone", "eez", "polymetallic", "sea cable", "optic fiber", "landing station", "data traffic", "cable severed", "cable damage", "undersea data", "red sea cable", "mumbai landing", "chennai landing", "undersea internet", "subsea communications"],
        "astro_politics": ["space", "satellite", "orbital", "navic", "asat", "anti-satellite", "counter-space", "starlink", "isro", "leo constellation", "space situational awareness", "space program", "space weapon", "orbit", "orbital reconnaissance", "space debris", "project netra", "gsat", "space domain", "space defense", "satellite navigation"],
        "negative_space": ["synopsis", "omitted", "dropped", "communique", "declaration", "text", "agenda", "draft"],
    }

    @classmethod
    def parse(cls, prompt: str) -> StrategicQuery:
        """Parses an arbitrary query string into an actionable StrategicQuery."""
        if not prompt or not isinstance(prompt, str) or not prompt.strip():
            prompt = "Strategic Horizon Analysis"
        # Input envelope: truncate excessive prompt length to prevent ReDoS / memory exhaustion
        if len(prompt) > 5000:
            prompt = prompt[:5000]
        text_lower = prompt.lower()

        # Normalize glued punctuation typos ("areligious", "precident", "spritual") on regex search copy without altering prompt
        text_norm = re.sub(r"\bareligious\b", "religious", text_lower)
        text_norm = re.sub(r"\bprecident\b", "president", text_norm)
        text_norm = re.sub(r"\bspritual\b", "spiritual", text_norm)

        # 1. Extract Target Countries first to inform event titles
        matched_countries = []
        for pattern, country in cls.COUNTRY_PATTERNS.items():
            if re.search(pattern, text_norm):
                if country not in matched_countries:
                    matched_countries.append(country)
        if ("hindu" in text_norm and any(k in text_norm for k in ("spiritual", "guru", "swami", "ashram", "temple", "sanatan"))) and "India" not in matched_countries:
            matched_countries.append("India")

        # 2. Extract Year and Focal Date
        year_match = re.search(r"\b(20[2-3][0-9])\b", text_lower)
        year = int(year_match.group(1)) if year_match else 2026

        date_match = re.search(r"\b(\d{1,2}(?:st|nd|rd|th)?\s+(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?))\b", text_lower)
        if not date_match:
            date_match = re.search(r"\b((?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\s+\d{1,2}(?:st|nd|rd|th)?)\b", text_lower)
        focal_date = date_match.group(1).title() if date_match else None

        # 3. Detect Summit vs. Non-Summit Crisis Classification (collect ALL summits in multi-forum queries)
        matched_summits: List[str] = []
        for pattern, name in cls.SUMMIT_PATTERNS.items():
            if re.search(pattern, text_lower) and name not in matched_summits:
                matched_summits.append(name)
        summit_name = matched_summits[0] if matched_summits else None
        secondary_summits = matched_summits[1:] if len(matched_summits) > 1 else []

        # If user asks for "all member countries", merge full bloc-specific rosters across all matched summits
        if "all member" in text_lower or "all country" in text_lower or "one by one" in text_lower:
            if matched_summits:
                merged_countries: List[str] = []
                for s_name in matched_summits:
                    for c in cls.BLOC_DEFAULT_ROSTERS.get(s_name, []):
                        if c not in merged_countries:
                            merged_countries.append(c)
                if merged_countries:
                    matched_countries = merged_countries
            else:
                matched_countries = list(cls.BLOC_DEFAULT_ROSTERS["BRICS Summit"])

        if summit_name:
            event_type = "SUMMIT"
            if secondary_summits:
                all_tags = " + ".join(s.split()[0] for s in matched_summits)
                summit_full_name = f"{all_tags} {year} Joint Summit Analysis"
            else:
                summit_full_name = f"{summit_name.split()[0]} {year} Summit"
        elif any(cls.matches_keyword(text_lower, kw) for kw in cls.MILITARY_BORDER_KEYWORDS) or ("border" in text_lower and any(cls.matches_keyword(text_lower, kw) for kw in ["military", "troop", "troops", "army", "pla", "clash", "standoff", "patrolling", "patrol"])):
            event_type = "BORDER_MILITARY"
            c_names = " - ".join(matched_countries[:2]) if matched_countries else "Regional"
            summit_full_name = f"{c_names} Sovereign Border Military Standoff ({year})"
        elif any(cls.matches_keyword(text_lower, kw) for kw in cls.DEMOGRAPHIC_BORDER_KEYWORDS):
            event_type = "BORDER_SECURITY"
            c_name = matched_countries[0] if matched_countries else "Regional"
            summit_full_name = f"{c_name} Border Security & Infiltration Event ({year})"
        elif any(cls.matches_keyword(text_lower, kw) for kw in ["de-dollar", "dollar collapse", "vostro", "currency run", "gold bullion", "bank default"]):
            event_type = "GEO_ECONOMIC"
            summit_full_name = f"Geo-Economic Liquidity & Currency Crisis ({year})"
        elif any(cls.matches_keyword(text_lower, kw) for kw in ["feet", "touch feet", "spiritual", "shirk", "blasphemy", "civilizational crisis", "existential crisis", "famine", "food embargo"]):
            if any(re.search(pat, text_lower) for pat in (r"\bis it true\b", r"\bfact[\s-]?check\b", r"\bviral\b", r"\bhoax\b", r"\brumou?r\b", r"\bdeepfake\b", r"\bphoto\b", r"\bphotocall\b")):
                event_type = "STRATEGIC_EVENT"
                summit_full_name = f"Verification & Narrative Audit ({year})"
            else:
                event_type = "CIVILIZATIONAL_CRISIS"
                summit_full_name = f"Civilizational Protocol & Existential Crisis ({year})"
        elif any(cls.matches_keyword(text_lower, kw) for kw in ["fatf", "lawfare", "icc", "icj", "asset freeze"]):
            event_type = "HYBRID_WARFARE"
            summit_full_name = f"Institutional Lawfare & Sanctions Escalation ({year})"
        elif any(re.search(pat, text_lower) for pat in (
            r"\bis it true\b", r"\bis it (?:a|an)\s+[a-z\s]{2,25}(?:attack|strike|war|hoax|fake|real|true)\b",
            r"\bcollected works\b.*\bquote\b", r"\bwithout\s+(?:volume|page)?\s*citation\b", r"\bkathmulla\b"
        )):
            event_type = "STRATEGIC_EVENT"
            summit_full_name = f"Verification & Narrative Audit ({year})"
        else:
            event_type = "STRATEGIC_EVENT"
            summit_full_name = f"Strategic Event Analysis ({year})"

        # 4. Extract Target Leaders
        matched_leaders = []
        for pattern, leader in cls.LEADER_PATTERNS.items():
            if re.search(pattern, text_lower):
                if leader not in matched_leaders:
                    matched_leaders.append(leader)

        # 5. Extract Prioritized Lenses (including 'all aspect' & multi-perspective queries)
        active_lenses = []
        for lens_name, keywords in cls.LENS_KEYWORDS.items():
            colloquial = cls.COLLOQUIAL_ROUTING_MAP.get(lens_name, [])
            all_kw = keywords + colloquial
            if any(cls.matches_keyword(text_norm, kw) for kw in all_kw):
                active_lenses.append(lens_name)
        if any(p in text_norm for p in ("all aspect", "all aspects", "all 20 lens", "all angles", "multi-domain")):
            for major_lens in (
                "geopolitical", "geo_economist", "cash_flow", "civilizational", "history",
                "propaganda", "institutional_lawfare", "hybrid_covert", "kinesics",
                "negative_space", "deep_tech", "military_readiness",
            ):
                if major_lens not in active_lenses:
                    active_lenses.append(major_lens)
        if "geopolitical" not in active_lenses and any(
            cls.matches_keyword(text_norm, kw)
            for kw in ("hematite", "iron oxide", "red rain", "algal bloom", "turbidity plume", "sediment plume")
        ):
            active_lenses.insert(0, "geopolitical")

        # Boolean flags
        req_kinesics = "kinesics" in active_lenses or any(cls.matches_keyword(text_lower, kw) for kw in ["photo", "photoshoot", "bodylanguage", "body language", "touch feet", "touching feet", "is it true", "deepfake", "morphed", "cropped"])
        req_cash = "cash_flow" in active_lenses or any(cls.matches_keyword(text_lower, kw) for kw in ["cash", "investment", "achieve", "achive", "yield"])
        req_neg_space = "negative_space" in active_lenses or any(cls.matches_keyword(text_lower, kw) for kw in ["synopsis", "meeting", "communique", "declaration"])
        req_civilizational = "civilizational" in active_lenses or any(cls.matches_keyword(text_lower, kw) for kw in ["meaning", "deep", "civilization", "sanatan"])
        req_timeline = "india_timeline" in active_lenses or any(cls.matches_keyword(text_lower, kw) for kw in ["bangladesh", "hasina", "netaji", "ram mandir", "siliguri"])
        req_demographic = "demographic_infiltration" in active_lenses or event_type == "BORDER_SECURITY"
        req_minerals = "critical_minerals" in active_lenses
        req_lawfare = "institutional_lawfare" in active_lenses or event_type == "HYBRID_WARFARE"
        req_chronology = (
            any(cls.matches_keyword(text_lower, kw) for kw in [
                "chronology", "timeline dispute", "nilesh oak", "5561 bce", "3067 bce",
                "3102 bce", "arundhati vasistha", "mahabharata date", "ramayana date",
                "bori critical edition", "historical timeline"
            ]) or
            ("timeline" in text_lower and any(cls.matches_keyword(text_lower, w) for w in ["mahabharat", "ramayan", "ancient", "epic", "dating", "dispute", "verdict"]))
        )

        req_abyssal = any(cls.matches_keyword(text_lower, kw) for kw in ["abyssal", "polymetallic", "matsya", "samudrayaan", "seabed", "nodule", "deep submergence"])
        req_trophic = any(cls.matches_keyword(text_lower, kw) for kw in ["trophic", "diclofenac", "vulture", "rabies", "zoonotic", "biosecurity cascade", "scavenger"])
        req_cognitive = any(cls.matches_keyword(text_lower, kw) for kw in ["cognitive enclosure", "antahkarana", "synthetic empathy", "ai colonization", "foreign model", "proprietary ai"])
        req_bullion = any(cls.matches_keyword(text_lower, kw) for kw in ["bullion", "paper gold", "comex", "lbma", "gold repatriation", "tariff arbitrage", "rbi gold", "vault drain"])
        req_insurgency = any(cls.matches_keyword(text_lower, kw) for kw in ["sub-national", "insurgency incubation", "patel vs indira", "partisan blowback", "fringe militant"])
        req_quantum = any(cls.matches_keyword(text_lower, kw) for kw in ["quantum", "superposition", "shannon alignment", "pqc", "quantum statecraft", "qubit"])
        req_grayzone_micro = any(cls.matches_keyword(text_lower, kw) for kw in ["sacred calendar", "waqf", "hr&ce", "street veto", "corridor demographic", "communal friction", "due process asymmetry"])
        req_pnt = any(cls.matches_keyword(text_lower, kw) for kw in ["pnt", "navic", "irnss", "rubidium", "clock drift", "gps denial", "missile cep", "satellite navigation"])
        req_ai_gov = any(cls.matches_keyword(text_lower, kw) for kw in ["flop", "ai safety", "ai governance", "regulatory moat", "open-source suppression", "it margin", "frontier ai"])
        req_proxy = any(cls.matches_keyword(text_lower, kw) for kw in ["operation tupac", "proxy warfare", "narco-hawala", "sleeper cell", "asymmetric attrition"])
        req_textual = any(cls.matches_keyword(text_lower, kw) for kw in ["bori", "valmiki", "vyasa", "critical edition", "textual stratigraphy", "shruti", "smriti", "pop myth", "andhe ka putra"])
        req_media = any(cls.matches_keyword(text_lower, kw) for kw in ["elite media", "underworld capital", "dopamine decay", "short-form", "media capture", "cognitive capture"])
        req_hydro = any(cls.matches_keyword(text_lower, kw) for kw in ["medog", "upper siang", "water bomb", "upstream dam", "hydro weaponization", "dam buffer", "brahmaputra flood"])
        req_antiquity = any(cls.matches_keyword(text_lower, kw) for kw in ["antiquity", "murti", "repatriation", "unesco 1970", "stolen idol", "sacred heritage", "temple plunder", "museum cartel"])
        req_diaspora = any(cls.matches_keyword(text_lower, kw) for kw in ["diaspora sanctuary", "host tolerance", "free speech pretext", "consular reciprocity", "transnational extremist", "safe haven"])
        req_pm = any(cls.matches_keyword(text_lower, kw) for kw in ["bullion", "sge", "comex", "streedhan", "gold repatriation", "physical gold", "paper derivative"])
        req_hydro_choke = any(cls.matches_keyword(text_lower, kw) for kw in ["hormuz", "brent shock", "chokepoint interdiction", "spr cover", "chabahar bypass", "tanker interdiction"])
        req_cog_res = any(cls.matches_keyword(text_lower, kw) for kw in ["cortical resilience", "dharmic stoicism", "dhriti", "viveka", "outrage-bait", "amygdala panic", "cognitive resilience"])
        req_nuc = any(cls.matches_keyword(text_lower, kw) for kw in ["fast breeder", "pfbr", "thorium cycle", "nsg cartel", "nuclear autonomy", "smr captive", "closed fuel cycle"])
        req_bop = any(cls.matches_keyword(text_lower, kw) for kw in ["bop shield", "balance of payments", "greenspan-guidotti", "dii absorption", "fii flight", "forex import cover"])
        req_elec = any(cls.matches_keyword(text_lower, kw) for kw in ["electoral polarization", "labharthi", "maryada", "caste fragmentation", "election commission neutrality", "welfare saturation"])
        req_refinery_sab = any(cls.matches_keyword(text_lower, kw) for kw in ["refinery sabotage", "ruf pit", "vizag refinery", "ot sabotage", "scada anomaly", "crack spread", "dcs anomaly"])
        req_hnwi = any(cls.matches_keyword(text_lower, kw) for kw in ["hnwi", "capital flight", "gift city", "inheritance tax", "wealth tax", "confiscation rhetoric", "onshoring"])
        req_gold_repat = any(cls.matches_keyword(text_lower, kw) for kw in ["gold repatriation", "rbi gold", "domestic vault", "bullion immunity", "counterparty default", "g7 asset freeze"])
        req_multi_agent = any(cls.matches_keyword(text_lower, kw) for kw in ["multi-agent", "agent consensus", "group chat", "agent swarm", "circular loop", "credential isolation"])
        req_paleo = any(cls.matches_keyword(text_lower, kw) for kw in ["rakhigarhi", "ancient dna", "adna", "indus periphery", "aasi", "aryan migration", "steppe pastoralist", "endogamy"])
        req_triang = any(cls.matches_keyword(text_lower, kw) for kw in ["epistemic triangulation", "archaeozoology", "harappa centenary", "faunal evidence", "zebu", "osteometry"])
        req_soil = any(cls.matches_keyword(text_lower, kw) for kw in ["soil resilience", "save soil", "soil organic carbon", "soc", "topsoil", "agroforestry", "desertification"])
        req_dharmic_sov = any(cls.matches_keyword(text_lower, kw) for kw in ["dharmic soft power", "free tn temples", "temple autonomy", "hr&ce", "cultural decolonization", "spiritual diplomacy"])
        req_sec_rot = any(cls.matches_keyword(text_lower, kw) for kw in ["sectoral rotation", "grid saturation", "data center grid", "ai capex", "index illusion", "hyperscaler capex", "sensex 2000"])
        req_island_sec = any(cls.matches_keyword(text_lower, kw) for kw in ["island net security", "eez surveillance", "agalega", "maritime bastion", "hydrographic vessel", "plan incursion", "sagar"])
        req_cbdc_surv = any(cls.matches_keyword(text_lower, kw) for kw in ["cbdc surveillance", "programmable cbdc", "monetary autonomy", "digital enclosure", "programmable money", "cash retention"])
        req_interagency = any(cls.matches_keyword(text_lower, kw) for kw in ["inter-agency synergy", "counter subversion", "nia cbi ed", "fiu-ind", "hawala crackdown", "gangster-terror", "fcra subversion"])
        req_bank_crar = any(cls.matches_keyword(text_lower, kw) for kw in ["bank crar", "asset quality", "crar ratio", "banking fortress", "net npa", "provision coverage", "treasury mtm"])
        req_bur_fric = any(cls.matches_keyword(text_lower, kw) for kw in ["bureaucratic friction", "administrative velocity", "file looping", "pil lawfare", "sub-national inertia", "statutory de-registration"])
        req_gan_radar = any(cls.matches_keyword(text_lower, kw) for kw in ["gan radar", "gallium nitride", "aesa radar", "trm density", "radar sovereignty", "indigenous aesa", "wide bandgap"])
        req_high_airlift = any(cls.matches_keyword(text_lower, kw) for kw in ["nyoma alg", "high altitude airlift", "thrust derating", "daulat beg oldi", "winter lac logistics", "heavy airlift"])
        req_algo_sov = any(cls.matches_keyword(text_lower, kw) for kw in ["algorithmic sovereignty", "big tech sovereignty", "shadow banning", "algorithmic nudging", "dpdp enforcement", "meta fir", "section 69a"])
        req_sacred_econ = any(cls.matches_keyword(text_lower, kw) for kw in ["sacred economy", "pilgrimage tourism", "ayodhya economy", "kashi corridor", "religious tourism multiplier", "temple msme"])
        req_outward_odi = any(cls.matches_keyword(text_lower, kw) for kw in ["outward direct investment", "odi asset capture", "western asset acquisition", "ip repatriation", "distressed asset capture", "corporate odi"])
        req_archaeo_astro = any(cls.matches_keyword(text_lower, kw) for kw in ["archaeo-astronomy", "planetary conjunction", "epigraphic dating", "ved veer arya", "vedic astronomy", "equinox retro-calculation", "sediment stratigraphy"])
        req_black_proj = any(cls.matches_keyword(text_lower, kw) for kw in ["black project", "special access program", "c4isr early warning", "deep state black", "nuclear alert cushion", "annie jacobsen"])
        req_trans_hydro = any(cls.matches_keyword(text_lower, kw) for kw in ["yarlung tsangpo", "upper siang", "medog dam", "trans-himalayan hydrology", "hydrological warfare", "buffer reservoir", "brahmaputra dam"])
        req_pred_dumping = any(cls.matches_keyword(text_lower, kw) for kw in ["canton fair", "predatory dumping", "overcapacity dumping", "qco enforcement", "diaper dumping", "toy dumping", "anti-dumping duty"])
        req_apaurusheya = any(cls.matches_keyword(text_lower, kw) for kw in ["apaurusheya", "apaurusheyatva", "shastric ontology", "vedic epistemology", "colonial philology", "ramnath jha", "sabda pramana"])
        req_heritage_encroach = any(cls.matches_keyword(text_lower, kw) for kw in ["heritage encroachment", "shivaji forts", "vishalgad", "lohagad", "mazar encroachment", "hilltop fort", "asi enforcement"])
        req_narr_inversion = any(cls.matches_keyword(text_lower, kw) for kw in ["narrative inversion", "ravanayana", "villain glamorization", "moral taxonomy inversion", "consumer boycott", "cinema subversion"])
        req_malacca = any(cls.matches_keyword(text_lower, kw) for kw in ["malacca strait", "great nicobar bastion", "anc strike", "malacca deterrence", "chokepoint veto", "chinese sloc"])
        req_ritual_eco = any(cls.matches_keyword(text_lower, kw) for kw in ["ritual ecological", "diwali firecrackers", "selective prohibition", "festival ban", "shastric ritual", "environmental lawfare", "firecracker ban"])
        req_dharmic_const = any(cls.matches_keyword(text_lower, kw) for kw in ["dharmic constitutionalism", "rajdharma", "decolonial jurisprudence", "borrowed constitutional dogma", "civilizational sanskriti", "decolonial law"])
        req_part_demyst = any(cls.matches_keyword(text_lower, kw) for kw in ["partition demystification", "historical sandarshan", "khilafat appeasement", "moplah atrocities", "mahatma-ism", "demystify partition", "partition causality"])
        req_epic_fidelity = any(cls.matches_keyword(text_lower, kw) for kw in ["canonical epic fidelity", "valmiki ramayana", "cinematic subversion", "adipurush", "marxist pop revisionism", "epic fidelity", "canonical fidelity"])
        req_theol_apostasy = any(cls.matches_keyword(text_lower, kw) for kw in ["theological incompatibility", "ex-muslim", "apostasy velocity", "irtidad", "surah 3:85", "sanatani muslim myth", "scriptural exclusivity"])
        req_aurobindo_integ = any(cls.matches_keyword(text_lower, kw) for kw in ["aurobindonian integration", "sri aurobindo", "spiritual integration", "shakta tantric harmony", "decentralized sanatan", "regional bastions", "integral nationalism"])
        req_shastric_diet = any(cls.matches_keyword(text_lower, kw) for kw in ["shastric dietary plurality", "dietary plurality", "shakta offering", "kamakhya dietary", "vaishnava vegetarianism", "culinary pluralism", "tantric offering"])
        req_archival_source = any(cls.matches_keyword(text_lower, kw) for kw in ["archival primary source", "primary epigraphy", "copper plate inscription", "inam register", "archival fidelity", "archival evidence"])
        req_academic_gate = any(cls.matches_keyword(text_lower, kw) for kw in ["academic gatekeeping", "literary festival gatekeeping", "foreign donor alignment", "narrative colonization", "think tank gatekeeping"])
        req_succ_cont = any(cls.matches_keyword(text_lower, kw) for kw in ["succession continuity", "leadership succession", "modi to yogi", "political transition risk", "capex statutory durability", "cadre alignment"])
        req_ling_sprach = any(cls.matches_keyword(text_lower, kw) for kw in ["linguistic sprachbund", "sprachbund convergence", "sanskrit and tamil", "proto-dravidian", "munda loanwords", "linguistic balkanization", "retroflex phonology"])
        req_indig_stem = any(cls.matches_keyword(text_lower, kw) for kw in ["indigenous stem", "wootz steel", "zawar zinc", "ancient indian metallurgy", "stem authenticity", "mathematical manuscript", "sulba sutras"])
        req_subalt_mem = any(cls.matches_keyword(text_lower, kw) for kw in ["subaltern memory", "hero stones", "viragals", "oral folk resistance", "village memorial", "subaltern history"])
        req_ind_attr = any(cls.matches_keyword(text_lower, kw) for kw in ["industrial attrition", "ammunition burn rate", "shell production surge", "drone fabrication capacity", "propellant precursor", "180-day attrition"])
        req_imp_debt = any(cls.matches_keyword(text_lower, kw) for kw in ["imperial debt overreach", "debt-to-gdp military", "basing retrenchment", "fiscal crowding out defense", "imperial overstretch"])
        req_col_drain = any(cls.matches_keyword(text_lower, kw) for kw in ["colonial drain extraction", "council bills drain", "45 trillion drain", "deindustrialization tariff", "colonial wealth drain"])
        req_basel_gold = any(cls.matches_keyword(text_lower, kw) for kw in ["basel gold", "basel iii gold", "allocated bullion", "physical bullion tier 1", "paper gold derivative", "unbacked comex gold"])
        req_mnemonic_fid = any(cls.matches_keyword(text_lower, kw) for kw in ["apaurusheya mnemonic", "ashta vikriti", "ghana patha", "jata patha", "oral mnemonic fidelity", "vedic checksum depth"])
        req_mitrokhin_ds = any(cls.matches_keyword(text_lower, kw) for kw in ["mitrokhin archive", "deep state penetration", "national advisory council", "shadow cabinet subversion", "extra constitutional power"])
        req_puranic_bound = any(cls.matches_keyword(text_lower, kw) for kw in ["puranic metaphysical boundary", "metaphysical mythos", "unverifiable metaphysical", "subjective mythos gating"])
        req_polemics_ratio = any(cls.matches_keyword(text_lower, kw) for kw in ["polemics vs empirical", "polemical ridicule", "ad hominem density", "bad faith deflection", "polemical deflection"])
        req_kishkindha_geo = any(cls.matches_keyword(text_lower, kw) for kw in ["kishkindha global geography", "sugriva atlas", "kishkindha kanda geography", "archaeo geographic exploration"])
        req_vedic_decolon = any(cls.matches_keyword(text_lower, kw) for kw in ["vedic etymological decolonization", "paninian root", "yaska nirukta", "aghnya etymology", "medha etymology", "colonial lexical distortion"])
        req_quantum_st = any(cls.matches_keyword(text_lower, kw) for kw in ["quantum entangled spacetime", "quantum decision theory", "non commutative decision", "cognitive interference term", "quantum decision dynamics"])
        req_semi_antitrust = any(cls.matches_keyword(text_lower, kw) for kw in ["semiconductor antitrust", "gpu hardware monopoly", "cuda software lockin", "open silicon diversification", "silicon monopoly"])
        req_fcra_eccles = any(cls.matches_keyword(text_lower, kw) for kw in ["transnational fcra ecclesiastical", "ecclesiastical inflow", "conversion velocity", "fcra audit enforcement", "fcra subversion"])
        req_cinematic_sac = any(cls.matches_keyword(text_lower, kw) for kw in ["cinematic iconography sacrality", "desacralization index", "western fantasy trope divergence", "sacred iconography dilution", "canonical fidelity cinematic"])
        req_infra_capex_mult = any(cls.matches_keyword(text_lower, kw) for kw in ["infrastructure capex multiplier", "public capex allocated", "capex to gdp ratio", "domestic procurement capex", "freight corridor capex"])
        req_classical_bullion = any(cls.matches_keyword(text_lower, kw) for kw in ["classical bullion inflow", "bullion trade surplus", "vikramaditya gold drain", "roman gold drain", "export surplus bullion settlement"])
        req_asym_lawfare = any(cls.matches_keyword(text_lower, kw) for kw in ["asymmetric statutory lawfare", "section 498a extortion", "matrimonial lawfare", "settlement extortion intensity", "statutory arrest asymmetry"])
        req_crypto_decent = any(cls.matches_keyword(text_lower, kw) for kw in ["cryptographic decentralization", "permissionless mathematical scarcity", "bitcoin 21m cap", "decentralized censorship resistance", "fiat debasement hedge"])
        req_hormuz_escal = any(cls.matches_keyword(text_lower, kw) for kw in ["hormuz energy escalation", "strait of hormuz interdiction", "chokepoint interdiction risk", "spr reserve buffer days", "hormuz vulnerability"])
        req_eurodollar_drain = any(cls.matches_keyword(text_lower, kw) for kw in ["eurodollar shadow liquidity", "offshore dollar collateral squeeze", "cross currency basis spread", "eurodollar liquidity drain"])
        req_black_swan = any(cls.matches_keyword(text_lower, kw) for kw in ["black swan disruption", "extreme value theory shock", "shock tail risk index", "infrastructure coupling density", "systemic black swan cascade"])
        req_sovereign_gold_vel = any(cls.matches_keyword(text_lower, kw) for kw in ["sovereign gold repatriation velocity", "bullion repatriation velocity", "repatriated bullion metric", "bank of england gold repatriation", "vault repatriation velocity"])
        req_speech_forensics = any(cls.matches_keyword(text_lower, kw) for kw in ["geopolitical speech forensics", "speech signal divergence", "lexical divergence index", "deliberate omission density", "between the lines speech"])
        req_sov_pub_int = any(cls.matches_keyword(text_lower, kw) for kw in ["sovereign public interest", "yogakshema public welfare", "casualty threat index", "toxic ecological dumping", "whistleblower public interest"])
        req_adv_timing = any(cls.matches_keyword(text_lower, kw) for kw in ["adversary timing correlation", "summit timing correlation", "coordinated timing leak", "orchestrated timing leak", "summit sensitivity timing"])
        req_doc_prov = any(cls.matches_keyword(text_lower, kw) for kw in ["documentary provenance authenticity", "bsa 2023 section 63", "bsa section 63", "electronic record certificate", "typographical anomaly ratio"])
        req_bear_raid = any(cls.matches_keyword(text_lower, kw) for kw in ["bear raid derivative", "p-notes short concentration", "put volume spike leak", "predatory short seller coordination", "bear raid options"])
        req_debt_cov = any(cls.matches_keyword(text_lower, kw) for kw in ["offshore debt covenant contagion", "eurodollar syndicated loan default", "bank letter of credit freeze", "cross default clause leak", "debt covenant squeeze"])
        req_exfil_sanc = any(cls.matches_keyword(text_lower, kw) for kw in ["exfiltration and foreign sanctuary", "asylum pipeline", "embassy sanctuary proximity", "foreign intelligence exfiltration", "visa pre-clearance leak"])
        req_retal_threat = any(cls.matches_keyword(text_lower, kw) for kw in ["retaliation threat and opsec", "whistleblower physical intimidation", "asymmetric slapp lawsuit", "witness protection mandate", "retaliation threat score"])
        req_vigil_rem = any(cls.matches_keyword(text_lower, kw) for kw in ["vigilance statutory remedy", "cvc whistleblower", "lokpal statutory remedy", "sfio corporate investigation", "sebi informant reward"])
        req_kinesic_chrom = any(cls.matches_keyword(text_lower, kw) for kw in ["speech kinesic and chromatic", "facs deception marker", "vocal pitch jitter", "chromatic incongruence", "dress color semiotics"])
        req_speech_omit = any(cls.matches_keyword(text_lower, kw) for kw in ["speech omission and negative space", "deliberate omission density", "taboo topic suppression", "negative space omission", "what was refused to say"])
        req_tbml = any(cls.matches_keyword(text_lower, kw) for kw in ["trade based money laundering", "icegate customs remittance discrepancy", "gst eway divergence", "invoice round tripping", "tbml capital flight"])
        req_scada_tamp = any(cls.matches_keyword(text_lower, kw) for kw in ["defense scada and firmware tamper", "microcode backdoor", "scada plc tampering", "firmware hash deviation", "trojan hardware firmware"])
        req_cult_sac = any(cls.matches_keyword(text_lower, kw) for kw in ["cultural heritage and sacrality breach", "temple asset misappropriation", "antiquities illicit auction", "sacral space encroachment", "temple land waqf"])
        req_perj_liab = any(cls.matches_keyword(text_lower, kw) for kw in ["perjury risk and retributive liability", "bns section 229 230", "bns section 229", "malicious slander liability", "retributive perjury penalty"])
        req_qdt_whistle = any(cls.matches_keyword(text_lower, kw) for kw in ["qdt whistleblower cognitive state", "quantum decision disclosure", "duty fear interference", "constructive duty interference", "whistleblower cognitive state"])
        req_capex_imp = any(cls.matches_keyword(text_lower, kw) for kw in ["sovereign strategic capex impact", "curative receivership", "satyam model receivership", "capex multiplier freeze", "receivership remedy viability"])
        req_bis_fx = any(cls.matches_keyword(text_lower, kw) for kw in ["bis hidden fx", "hidden fx swap", "cross currency basis spread", "shadow dollar debt", "dollar funding stress", "ois sofr spread"])
        req_ubo_shell = any(cls.matches_keyword(text_lower, kw) for kw in ["offshore ubo", "beneficial ownership shell", "pnote concentration", "category i fpi", "tax haven layering", "short syndicate de-anonymizer"])
        req_speech_balsheet = any(cls.matches_keyword(text_lower, kw) for kw in ["speech to balance sheet divergence", "rhetoric vs balance sheet", "cbam tariff barrier", "verbal harmony divergence", "hypocrisy divergence"])
        req_kinesic_baseline = any(cls.matches_keyword(text_lower, kw) for kw in ["kinesic contextual baseline", "baseline drift", "summit pressure elevation", "cultural expressiveness norm", "micro expression drift"])
        req_chanakya_upadha = any(cls.matches_keyword(text_lower, kw) for kw in ["chanakya neeti", "chanakya optics", "chanakya neeti upadha", "upadha pariksha", "mantra gupti", "dharmopadha", "arthopadha", "bhayopadha", "kamopadha", "kamopadha integrity", "upeksha", "indrajala", "mitrabheda"])
        req_kautilya_saptanga = any(cls.matches_keyword(text_lower, kw) for kw in ["kautilya mandala shadgunya", "saptanga 7-limb", "saptanga health", "shadgunya foreign policy", "sandhi vigraha", "raja mandala action"])
        req_krishna_rajadharma = any(cls.matches_keyword(text_lower, kw) for kw in ["krishna rajadharma exhaustion", "udyoga parva peace exhaustion", "peace initiatives exhausted", "dharma yuddha retaliation", "svadharma resolve", "moha hesitation"])
        req_cloud_monopoly = any(cls.matches_keyword(text_lower, kw) for kw in ["cloud monopoly fragility", "hyperscaler concentration", "sovereign compute exit", "cloud outage contagion", "hyperscaler exit barrier", "cloud dependency risk"])
        req_cognitive_deception = any(cls.matches_keyword(text_lower, kw) for kw in ["cognitive deception misdirection", "stratagem misdirection", "perception distraction", "feint narrative", "information warfare decoy", "adversarial deception channel"])
        req_ci_honeytrap = any(cls.matches_keyword(text_lower, kw) for kw in ["counter intelligence honeytrap", "kompromat recruitment", "honeytrap operational leverage", "blackmail coercion channel", "covert compromise vulnerability"])
        req_maritime_net_sec = any(cls.matches_keyword(text_lower, kw) for kw in ["maritime net security primacy", "indian ocean sea lane primacy", "naval choke control", "ior supremacy index", "anti submarine warfare perimeter"])
        req_false_flag_narrative = any(cls.matches_keyword(text_lower, kw) for kw in ["false flag narrative deception", "synthetic atrocity staging", "provocation fabrication", "casus belli manipulation", "false flag operation index"])
        req_sov_cyber_extort = any(cls.matches_keyword(text_lower, kw) for kw in ["sovereign cyber extortion", "critical infrastructure ransomware", "state backed extortion", "grid hostage exploit", "cyber extortion ransom leverage"])
        req_port_dual_use = any(cls.matches_keyword(text_lower, kw) for kw in ["maritime port dual use", "commercial port naval conversion", "dual use maritime berthing", "string of pearls port surveillance", "naval facility dual use"])
        req_revealed_pref_div = any(cls.matches_keyword(text_lower, kw) for kw in ["revealed preference divergence", "sanctions rhetoric vs trade", "diplomatic posture vs trade balance", "hypocritical trade flow", "stated policy divergence"])
        req_debt_syndicate = any(cls.matches_keyword(text_lower, kw) for kw in ["sovereign debt syndicate leverage", "paris club conditional squeeze", "predatory syndicated sovereign loan", "sovereign debt trap restructuring", "imf structural adjustment leverage"])
        req_asym_weapon_leak = any(cls.matches_keyword(text_lower, kw) for kw in ["asymmetric weapon proliferation leakage", "manpads black market leakage", "drone tech transfer to proxies", "clandestine missile proliferation", "illicit small arms diversion"])
        req_legacy_infra_obs = any(cls.matches_keyword(text_lower, kw) for kw in ["legacy infrastructure obsolescence", "scada technical debt", "grid component obsolescence", "legacy rail avionics failure", "infrastructure decay rate"])
        req_spec_capex_overhang = any(cls.matches_keyword(text_lower, kw) for kw in ["speculative capex overhang", "stranded ai compute capex", "unprofitable datacenter overbuild", "overhyped capex debt burden", "speculative asset impairment"])
        req_subnat_frag_lawfare = any(cls.matches_keyword(text_lower, kw) for kw in ["subnational fragmentation lawfare", "balkanization legal warfare", "regionalist secessionist lawfare", "provincial sovereignty weaponization", "subnational charter sabotage"])
        req_civ_epistemic_int = any(cls.matches_keyword(text_lower, kw) for kw in ["civilizational epistemic integrity", "indigenous historiography defense", "colonial historiographical distortion", "textual lineage preservation", "epistemic decolonization metric"])
        req_algo_cog_subversion = any(cls.matches_keyword(text_lower, kw) for kw in ["algorithmic cognitive subversion", "feed manipulation radicalization", "foreign recommendation algorithm bias", "cognitive echo chamber amplification", "algorithmic societal polarization"])
        req_scada_hw_backdoor = any(cls.matches_keyword(text_lower, kw) for kw in ["critical scada hardware backdoor", "silicon level kill switch", "power grid transformer backdoor", "substation plc trojan", "embedded industrial hardware backdoor"])
        req_circ_venture_val = any(cls.matches_keyword(text_lower, kw) for kw in ["circular venture valuation bubble", "round tripping ai venture capital", "synthetic unicorns mark up", "unbacked venture capital multiplier", "self dealing valuation pump"])
        req_monopoly_patent_supp = any(cls.matches_keyword(text_lower, kw) for kw in ["monopoly patent suppression", "evergreening pharmaceutical blockade", "patent thicket stifling indigenous innovation", "anti competitive patent hoarding", "compulsory licensing deterrence"])
        req_sub_replace_demog = any(cls.matches_keyword(text_lower, kw) for kw in ["sub replacement demographic extinction", "total fertility collapse rate", "demographic pyramid inversion", "societal depopulation spiral", "sub replacement tfr crisis"])
        req_phys_capex_mult = any(cls.matches_keyword(text_lower, kw) for kw in ["physical capex tangible multiplier", "hard infrastructure tangible output", "steel cement port physical capex", "productive asset capex return", "physical capital formation velocity"])
        req_open_sys_infil = any(cls.matches_keyword(text_lower, kw) for kw in ["open system asymmetric infiltration", "democratic vulnerability exploitation", "asymmetric institutional penetration", "open academic legal infiltration", "unreciprocated openness exploitation"])
        req_dynastic_shadow_cab = any(cls.matches_keyword(text_lower, kw) for kw in ["dynastic extra constitutional shadow cabinet", "unaccountable coterie governance", "extra constitutional kitchen cabinet", "nac style shadow government", "dynastic bureaucratic capture"])
        req_naval_coercion = any(cls.matches_keyword(text_lower, kw) for kw in ["superpower naval coercion brinkmanship", "gunboat diplomacy intimidation", "carrier strike group brinkmanship", "freedom of navigation coercive transit", "unilateral naval blockade posturing"])
        req_semi_kompromat = any(cls.matches_keyword(text_lower, kw) for kw in ["semiconductor smuggling", "executive kompromat", "megaspeed", "transnational semiconductor", "gpu smuggling", "chip smuggling", "semiconductor kompromat", "gpu transshipment", "silicon smuggling"])
        req_media_leak_timing = any(cls.matches_keyword(text_lower, kw) for kw in ["media intelligence leak timing", "guided missile leak", "media leak put options", "options oi spike leak", "regulatory subpoena leak", "put option spike", "put option spikes", "media intelligence leak", "leak timing correlation"])
        req_gen_media_hegemony = any(cls.matches_keyword(text_lower, kw) for kw in ["generative media compute hegemony", "generative media hegemony", "cultural compute hegemony", "bollywood render farm", "china to bollywood", "generative compute hegemony", "render farm hegemony"])
        req_silicon_microcode_killswitch = any(cls.matches_keyword(text_lower, kw) for kw in ["silicon microcode kill switch", "remote firmware kill switch", "cloud license heartbeat", "openbmc airgap", "gpu killswitch", "microcode kill switch", "firmware kill switch", "remote silicon kill switch"])
        req_gpu_debt_contagion = any(cls.matches_keyword(text_lower, kw) for kw in ["gpu collateralized private debt", "gpu debt contagion", "ai private credit contagion", "gpu asset backed loans", "gpu debt covenant breach", "private credit debt contagion", "gpu collateral debt"])

        # Phases 396-415: Sovereign Asymmetric War, Balance-Sheet Realism & Civilizational Sovereignty Matrix
        req_informal_divergence = any(cls.matches_keyword(text_lower, kw) for kw in ["informal sector divergence", "unorganized sector gdp", "arun kumar informal", "dual economy divergence", "unorganized wage compression", "household savings collapse", "informal economy accounting"])
        req_pboc_liquidity = any(cls.matches_keyword(text_lower, kw) for kw in ["pboc lgfv", "municipal debt deflation", "lgfv debt trap", "negative net new loans", "china balance sheet recession", "municipal land sale collapse", "pboc liquidity trap"])
        req_air_defense_cer = any(cls.matches_keyword(text_lower, kw) for kw in ["air defense cost exchange", "asymmetric drone cost exchange", "patriot shahed cost exchange", "cer interceptor exhaustion", "magazine depletion swarm", "air defense budget exhaustion", "asymmetric air defense"])
        req_hypersonic_glide = any(cls.matches_keyword(text_lower, kw) for kw in ["hypersonic non-keplerian", "hypersonic glide trajectory", "scramjet skip glide", "drdo hgv", "mach 7 glide", "abm radar invalidation", "hypersonic glide penetration", "non keplerian glide"])
        req_platform_defiance = any(cls.matches_keyword(text_lower, kw) for kw in ["platform regulatory defiance", "section 69a defiance", "safe harbor forfeiture", "big tech algorithmic resistance", "takedown directive defiance", "sovereign platform defiance", "intermediary safe harbor"])
        req_cartel_cross_holding = any(cls.matches_keyword(text_lower, kw) for kw in ["institutional monopoly cartel", "cross shareholding sieve", "aladdin capital flight", "common ownership index", "blackrock vanguard state street", "institutional cartel", "aladdin risk"])
        req_msme_asphyxiation = any(cls.matches_keyword(text_lower, kw) for kw in ["msme formalization", "working capital asphyxiation", "gst formalization mortality", "msme solvency stress", "treds invoice discounting", "promoter decoupling", "msme working capital"])
        req_nuclear_latency = any(cls.matches_keyword(text_lower, kw) for kw in ["nuclear launch under attack", "launch on warning latency", "72 minute escalation", "hypersonic flight time decision", "nuclear command latency", "nuclear decapitation vulnerability", "annie jacobsen"])
        req_border_narco = any(cls.matches_keyword(text_lower, kw) for kw in ["border state narco fiscal", "narco fiscal subversion", "drone narco trafficking", "border debt gsdp", "punjab narco drone", "populist freebie border debt", "border subversion index"])
        req_condominium_exclusion = any(cls.matches_keyword(text_lower, kw) for kw in ["superpower condominium", "yalta 2.0", "trilateral condominium", "g2 carve up", "superpower condominium exclusion", "imec instc transit autonomy", "shatter condominium"])
        req_quantum_hndl = any(cls.matches_keyword(text_lower, kw) for kw in ["harvest now decrypt later", "quantum hndl", "q-day vulnerability", "post-quantum cryptography", "pqc migration", "lattice cryptography", "quantum key distribution", "quantum exposure score"])
        req_diplomatic_optics = any(cls.matches_keyword(text_lower, kw) for kw in ["diplomatic non verbal optics", "attire forensics", "summit seating distance", "gamusa civilizational attire", "handshake latency", "non-verbal statecraft", "diplomatic attire forensics"])
        req_grayzone_lawfare = any(cls.matches_keyword(text_lower, kw) for kw in ["cultural religious grayzone", "waqf lawfare", "section 40 waqf", "defense buffer contestation", "siliguri corridor grayzone", "non-judicial statutory property claim", "grayzone lawfare"])
        req_mineral_weaponization = any(cls.matches_keyword(text_lower, kw) for kw in ["critical mineral weaponization", "gallium germanium export ban", "rare earth chokepoint", "neodymium magnet weaponization", "mineral supply chain decapitation", "lithium refining chokepoint", "critical mineral supply chain"])
        req_food_weaponization = any(cls.matches_keyword(text_lower, kw) for kw in ["agrochemical fertilizer weaponization", "fertilizer feedstock cartel", "potash phosphate embargo", "calorie inflation food security", "strategic grain reserve buffer", "food security weaponization", "food sovereignty stress"])
        req_aviation_cartel = any(cls.matches_keyword(text_lower, kw) for kw in ["aviation transit slot cartel", "sixth freedom cartel", "gulf airline sixth freedom", "bilateral seat imbalance", "airport slot war", "mumbai airport slot", "aviation capital leakage"])
        req_airborne_command = any(cls.matches_keyword(text_lower, kw) for kw in ["airborne command decapitation", "air india one survivability", "laircm missile defense", "flying nuclear command bunker", "type-1 satcom airborne", "airborne command survivability"])
        req_honeytrap_espionage = any(cls.matches_keyword(text_lower, kw) for kw in ["sub tactical honeytrap", "kamopadha espionage", "defense blueprint leak", "brahmos technician honeytrap", "unscreened smartphone classified", "social media honeytrap", "personnel espionage"])
        req_naval_ew = any(cls.matches_keyword(text_lower, kw) for kw in ["naval electronic warfare suppression", "non kinetic naval disablement", "rf jamming warship", "acoustic spoofing naval", "pns hunain electronic warfare", "ins kolkata ew", "standoff jamming power"])
        req_historiography_decolonial = any(cls.matches_keyword(text_lower, kw) for kw in ["civilizational epistemic historiography", "historiography decolonization", "primary epigraphic citations", "inscriptional provenance", "sanskrit grammar provenance", "colonial textbook distortion", "meenakshi jain ami ganatra"])

        # Phases 416-433: Sovereign Forensic Sieves & Council Titans Keyword Triggers
        req_scada_blackout = any(cls.matches_keyword(text_lower, kw) for kw in ["scada blackout", "polymorphic malware", "grid blackout", "ot firmware", "power grid cyber", "industroyer", "cyber blackout"])
        req_media_cartel = any(cls.matches_keyword(text_lower, kw) for kw in ["synchronized media", "media cartel", "distraction network", "coordinated press", "narrative sync", "cartel network"])
        req_banking_lawfare = any(cls.matches_keyword(text_lower, kw) for kw in ["deep state banking", "rating squeeze", "short seller lawfare", "clearing litigation", "bbb- rating", "banking lawfare"])
        req_dew_weapon = any(cls.matches_keyword(text_lower, kw) for kw in ["directed energy", "dew", "high energy laser", "thermal blooming", "counter-swarm laser", "microwave weapon", "power transmission"])
        req_alliance_autonomy = any(cls.matches_keyword(text_lower, kw) for kw in ["multilateral alliance", "hegemonic pressure", "secondary sanctions resistance", "veto posture", "autonomy retention"])
        req_offshore_repatriation = any(cls.matches_keyword(text_lower, kw) for kw in ["offshore banking", "asset repatriation", "numbered trust", "aeoi tax", "trade misinvoicing", "capital recovery"])
        req_foreign_intel_pen = any(cls.matches_keyword(text_lower, kw) for kw in ["foreign intelligence penetration", "mitrokhin archive", "dynastic foundation foreign grant", "kgb penetration", "cia think tank"])
        req_cognitive_atrophy = any(cls.matches_keyword(text_lower, kw) for kw in ["cognitive atrophy", "service displacement", "algorithmic dopamine", "it labor automation", "attention span deficit", "reading deficit"])
        req_demographic_fort = any(cls.matches_keyword(text_lower, kw) for kw in ["demographic sovereignty", "border fortification", "anti-migration quota", "border interdiction", "poland 1683", "vienna model"])
        req_faceless_procurement = any(cls.matches_keyword(text_lower, kw) for kw in ["faceless procurement", "smart contract escrow", "procurement transparency", "gem portal", "discretionary bypass"])
        req_investigative_forensics = any(cls.matches_keyword(text_lower, kw) for kw in ["investigative forensics", "negative space engine", "kinesic micro-tremor", "sartorial semiotics", "dress color optics", "acoustic tremor", "read between the lines"])
        req_sovereign_debt_rollover = any(cls.matches_keyword(text_lower, kw) for kw in ["sovereign debt maturity", "debt rollover wall", "ankit shah", "fractional reserve panic", "htm paper losses", "5-year debt wall"])
        req_doval_subversion = any(cls.matches_keyword(text_lower, kw) for kw in ["asymmetric subversion", "counter penetration", "ajit doval", "doval doctrine", "offensive-defense", "fcra shadow funding"])
        req_modi_capex = any(cls.matches_keyword(text_lower, kw) for kw in ["sovereign capex moat", "escape velocity", "narendra modi", "modi capex", "viksit bharat", "semiconductor fab sovereignty", "faceless governance"])
        req_jaishankar_hedging = any(cls.matches_keyword(text_lower, kw) for kw in ["multipolar hedging", "strategic chokepoint tensor", "jaishankar", "s jaishankar", "reciprocal leverage", "sloc command", "trade chokepoint"])
        req_sanyal_rating = any(cls.matches_keyword(text_lower, kw) for kw in ["credit rating cartel", "sanjeev sanyal", "rating bias", "logistics cost compression", "wgi bias", "fast frequency data"])
        req_deepak_jurisprudence = any(cls.matches_keyword(text_lower, kw) for kw in ["civilizational jurisprudence", "decolonial lawfare", "j sai deepak", "sai deepak", "temple property autonomy", "decolonial legal"])
        req_ranga_falsification = any(cls.matches_keyword(text_lower, kw) for kw in ["empirical falsification", "cryptographic verification", "anand ranganathan", "ranganathan", "zero sycophancy", "karl popper standard"])
        # Phases 434-440: Semiotic Iconography, Global Polycrisis Cascades & Sovereign Resilient Sieves
        req_semiotic_deconstruct = any(cls.matches_keyword(text_lower, kw) for kw in ["semiotic deconstruction", "predictive iconography", "cover art decode", "cleon peterson", "economist cover"])
        req_polycrisis_cascade = any(cls.matches_keyword(text_lower, kw) for kw in ["polycrisis", "systemic cascade", "cross-domain collision", "debt wall chokepoint", "compound crisis"])
        req_grayzone_subversion = any(cls.matches_keyword(text_lower, kw) for kw in ["cultural religious grayzone subversion", "waqf act", "statutory exemption abuse", "demographic corridor density", "grayzone subversion"])
        req_glp1_metabolic = any(cls.matches_keyword(text_lower, kw) for kw in ["glp-1", "ozempic", "wegovy", "consumer metabolic shift", "caloric demand drop", "appetite suppression"])
        req_leo_orbital = any(cls.matches_keyword(text_lower, kw) for kw in ["low earth orbit congestion", "leo weaponization", "asat debris", "kessler syndrome", "orbital congestion"])
        req_taiwan_choke = any(cls.matches_keyword(text_lower, kw) for kw in ["taiwan strait quarantine", "davidson window", "pla centenary 2027", "tsmc sub-5nm choke", "semiconductor quarantine"])
        req_electoral_lawfare = any(cls.matches_keyword(text_lower, kw) for kw in ["electoral lawfare", "judicial disqualification", "le pen disqualification", "afd ban", "post-democratic"])
        # Phases 441-447: Sovereign Forensic Sieves & Multilateral Autonomy Tensors
        req_tripolar_condominium = any(cls.matches_keyword(text_lower, kw) for kw in ["tripolar condominium", "g2 entente", "superpower carveout", "exclusion risk", "multipolar hedging capacity"])
        req_ai_labor_displacement = any(cls.matches_keyword(text_lower, kw) for kw in ["ai labor displacement", "services export displacement", "code synthesis rate", "bpo wage arbitrage decay", "voice agent displacement"])
        req_diaspora_subversion = any(cls.matches_keyword(text_lower, kw) for kw in ["transnational diaspora subversion", "diaspora lawfare", "think tank echo", "constitutional narrative export", "wedge issue amplification"])
        req_gpu_export_chokepoint = any(cls.matches_keyword(text_lower, kw) for kw in ["gpu export control", "semiconductor chokepoint", "h100 ban", "b200 export", "lithography denial", "advanced packaging chokepoint"])
        req_reer_appreciation = any(cls.matches_keyword(text_lower, kw) for kw in ["currency appreciation friction", "reer overvaluation", "it margin compression", "msme competitiveness loss", "rupee appreciation"])
        req_supranational_deep_state = any(cls.matches_keyword(text_lower, kw) for kw in ["supranational deep state", "wef pushback", "davos mandate", "oligarchical regulatory pressure", "rating cartel bias"])
        req_bullion_cyber_sovereignty = any(cls.matches_keyword(text_lower, kw) for kw in ["bullion pricing power", "gift city bullion", "scada cyber sovereignty", "physical gold settlement", "paper gold discount spread"])
        # Phases 448-449: Horizon Polycrisis & Multilateral Defense Interoperability
        req_economist_polycrisis = any(cls.matches_keyword(text_lower, kw) for kw in ["economist 2027", "polycrisis horizon", "fiscal bond squeeze", "tech compute bottleneck", "multipolar equilibrium score", "the world ahead 2027"])
        req_defense_interoperability = any(cls.matches_keyword(text_lower, kw) for kw in ["defense interoperability", "cognitive security", "live-fire pact", "fcra lawfare severance", "curriculum decolonization", "aerospace capex", "cognitive immunity"])
        # Phase 450: Subcontinental Proxy Risk & Silicon Venture Oligarchies
        req_subcontinental_proxy_risk = any(cls.matches_keyword(text_lower, kw) for kw in ["subcontinental proxy", "siliguri corridor", "chittagong", "isi forward logistics", "cholistan", "agniveer", "palantir", "starlink", "paypal mafia", "quantum information", "pqc shield", "silicon oligarchy"])
        # Phase 454: Sovereign Cognitive Subterranean & Kinetic Interoperability
        req_sovereign_hyper_resilience = any(cls.matches_keyword(text_lower, kw) for kw in ["tunnel boring machine", "tbm embargo", "temple wearable", "brainflow", "subaltern electoral", "panna pramukh", "saturation air defense", "navic encryption", "himalayan tunnel", "sovereign hyper resilience"])
        # Phases 455-460 Capstones: Epistemic Validation & Sovereign Industrial Propulsion
        req_epistemic_validation = any(cls.matches_keyword(text_lower, kw) for kw in ["i-soon", "commercial hacking", "geo-spoof", "sakshi", "interleaved retrieval", "unit conversion", "textual stratigraphy", "dpdp 2027", "dpdp", "section 301", "critical edition", "epistemic taxonomy", "epistemic validation"])
        req_industrial_propulsion = any(cls.matches_keyword(text_lower, kw) for kw in ["single-crystal", "kaveri engine", "kaveri", "rhenium", "pfbr", "liquid sodium", "pooled gold", "pgi collateral", "dicgc", "stop switch", "rfp turnover", "industrial capital", "industrial propulsion", "propulsion autonomy"])
        # Phases 461-464: Bullion/Marine/Brand, Impossible Trinity/OPSEC, Constitutional/Grayzone, Mother-Machine/Sonar/Hydrocide
        req_bullion_marine_brand_sovereignty = any(cls.matches_keyword(text_lower, kw) for kw in ["lloyds war risk", "marine p&i", "gift marine insurance", "brand india gi", "monument provenance", "physical gold vault", "rehypothecation pgi"])
        req_impossible_trinity_tbml_opsec = any(cls.matches_keyword(text_lower, kw) for kw in ["impossible trinity", "net short forward", "fema realization", "cbs lou bypass", "duty drawback tbml", "cantonment perimeter", "zero-pattern ci", "route entropy"])
        req_constitutional_grayzone_proxy = any(cls.matches_keyword(text_lower, kw) for kw in ["unprorogued session", "article 108 joint sitting", "delimitation 850", "hrce board shield", "thirupparankundram", "art 144 receivership", "juvenile street veto", "ugc equity reg"])
        req_mother_machine_sonar_hydrocide = any(cls.matches_keyword(text_lower, kw) for kw in ["5-axis cnc", "2b001", "mother machine", "halocline sonar", "cox's bazar submarine", "vrr liquidity", "spot fx drain", "river hydrocide", "dissolved oxygen", "fecal sludge management"])
        # Phase 465: Corporate R&D/IPR Leakage, Bank RWA Concentration & Brain-Gain
        req_corporate_rnd_ipr_contagion = any(cls.matches_keyword(text_lower, kw) for kw in ["gcc ipr", "foreign gcc", "private r&d", "aitiga", "rwa misstatement", "cgml", "cre concentration", "united fidelity", "brain gain", "reverse migration", "ons outflow"])
        # Phase 466: Extraterritorial Allied-OEM Choke & Maritime Precursor Contraband
        req_extraterritorial_oem_precursor_choke = any(cls.matches_keyword(text_lower, kw) for kw in ["herrenknecht", "allied oem", "mofcom rare earth", "sodium perchlorate", "mv star line", "unregistered sim", "karachi chittagong", "lianyungang mongla", "cable repair fleet", "onshore hosting parity"])
        # Phase 467: Checkpointed Creator Channel Ingestion & Stylometry Audit
        req_creator_channel_audit = any(cls.matches_keyword(text_lower, kw) for kw in ["ab drift", "a/b title", "unlisted playlist", "b2b sponsor", "sponsor self-censorship", "dual register", "sacred secular arbitrage", "in-group self-critique", "youtube data api"])


        if (req_cloud_monopoly or req_legacy_infra_obs or req_platform_defiance) and "digital_sovereignty" not in active_lenses:
            active_lenses.append("digital_sovereignty")
        if (req_cognitive_deception or req_ci_honeytrap or req_false_flag_narrative or req_open_sys_infil or req_semi_kompromat or req_border_narco or req_honeytrap_espionage) and "hybrid_covert" not in active_lenses:
            active_lenses.append("hybrid_covert")
        if (req_maritime_net_sec or req_asym_weapon_leak or req_naval_coercion or req_air_defense_cer or req_hypersonic_glide or req_nuclear_latency or req_airborne_command or req_naval_ew) and "military_readiness" not in active_lenses:
            active_lenses.append("military_readiness")
        if (req_sov_cyber_extort or req_scada_hw_backdoor or req_silicon_microcode_killswitch or req_quantum_hndl) and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if (req_port_dual_use or req_phys_capex_mult or req_aviation_cartel) and "geo_economist" not in active_lenses:
            active_lenses.append("geo_economist")
        if (req_revealed_pref_div or req_algo_cog_subversion or req_media_leak_timing) and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if (req_debt_syndicate or req_spec_capex_overhang or req_circ_venture_val or req_gpu_debt_contagion or req_informal_divergence or req_pboc_liquidity or req_cartel_cross_holding or req_msme_asphyxiation) and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if (req_subnat_frag_lawfare or req_sub_replace_demog or req_gen_media_hegemony or req_historiography_decolonial) and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if (req_civ_epistemic_int or req_monopoly_patent_supp) and "history" not in active_lenses:
            active_lenses.append("history")
        if req_dynastic_shadow_cab and "bureaucratic_inertia" not in active_lenses:
            active_lenses.append("bureaucratic_inertia")
        if req_condominium_exclusion and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_diplomatic_optics and "kinesics" not in active_lenses:
            active_lenses.append("kinesics")
        if req_grayzone_lawfare and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_mineral_weaponization and "critical_minerals" not in active_lenses:
            active_lenses.append("critical_minerals")
        if req_food_weaponization and "food_security" not in active_lenses:
            active_lenses.append("food_security")

        if (req_bis_fx or req_ubo_shell) and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_speech_balsheet and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_kinesic_baseline and "kinesics" not in active_lenses:
            active_lenses.append("kinesics")
        if (req_chanakya_upadha or req_krishna_rajadharma) and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_kautilya_saptanga and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")

        if req_pnt and "military_readiness" not in active_lenses:
            active_lenses.append("military_readiness")
        if req_ai_gov and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_proxy and "hybrid_covert" not in active_lenses:
            active_lenses.append("hybrid_covert")
        if req_textual and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_media and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_hydro and "food_security" not in active_lenses:
            active_lenses.append("food_security")
        if req_antiquity and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_diaspora and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_pm and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_hydro_choke and "petro_logistics" not in active_lenses:
            active_lenses.append("petro_logistics")
        if req_cog_res and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_nuc and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_bop and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_elec and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_refinery_sab and "petro_logistics" not in active_lenses:
            active_lenses.append("petro_logistics")
        if req_hnwi and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_gold_repat and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_multi_agent and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_paleo and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_triang and "history" not in active_lenses:
            active_lenses.append("history")
        if req_soil and "food_security" not in active_lenses:
            active_lenses.append("food_security")
        if req_dharmic_sov and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_sec_rot and "geo_economist" not in active_lenses:
            active_lenses.append("geo_economist")
        if req_island_sec and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_cbdc_surv and "digital_sovereignty" not in active_lenses:
            active_lenses.append("digital_sovereignty")
        if req_interagency and "hybrid_covert" not in active_lenses:
            active_lenses.append("hybrid_covert")
        if req_bank_crar and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_bur_fric and "bureaucratic_inertia" not in active_lenses:
            active_lenses.append("bureaucratic_inertia")
        if req_gan_radar and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_high_airlift and "military_readiness" not in active_lenses:
            active_lenses.append("military_readiness")
        if req_algo_sov and "digital_sovereignty" not in active_lenses:
            active_lenses.append("digital_sovereignty")
        if req_sacred_econ and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_outward_odi and "geo_economist" not in active_lenses:
            active_lenses.append("geo_economist")
        if req_archaeo_astro and "history" not in active_lenses:
            active_lenses.append("history")
        if req_black_proj and "hybrid_covert" not in active_lenses:
            active_lenses.append("hybrid_covert")
        if req_trans_hydro and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_pred_dumping and "geo_economist" not in active_lenses:
            active_lenses.append("geo_economist")
        if req_apaurusheya and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_heritage_encroach and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_narr_inversion and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_malacca and "military_readiness" not in active_lenses:
            active_lenses.append("military_readiness")
        if req_ritual_eco and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_dharmic_const and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_part_demyst and "history" not in active_lenses:
            active_lenses.append("history")
        if req_epic_fidelity and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_theol_apostasy and "demographic_infiltration" not in active_lenses:
            active_lenses.append("demographic_infiltration")
        if req_aurobindo_integ and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_shastric_diet and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_archival_source and "history" not in active_lenses:
            active_lenses.append("history")
        if req_academic_gate and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_succ_cont and "geo_economist" not in active_lenses:
            active_lenses.append("geo_economist")
        if req_ling_sprach and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_indig_stem and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_subalt_mem and "history" not in active_lenses:
            active_lenses.append("history")
        if req_ind_attr and "military_readiness" not in active_lenses:
            active_lenses.append("military_readiness")
        if req_imp_debt and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_col_drain and "history" not in active_lenses:
            active_lenses.append("history")

        # Phases 416-433: Route active lenses for Council Titans & Sieves
        if req_scada_blackout and "digital_sovereignty" not in active_lenses:
            active_lenses.append("digital_sovereignty")
        if req_media_cartel and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_banking_lawfare and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_dew_weapon and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_alliance_autonomy and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_offshore_repatriation and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_foreign_intel_pen and "hybrid_covert" not in active_lenses:
            active_lenses.append("hybrid_covert")
        if req_cognitive_atrophy and "civilizational" not in active_lenses:
            active_lenses.append("civilizational")
        if req_demographic_fort and "military_readiness" not in active_lenses:
            active_lenses.append("military_readiness")
        if req_faceless_procurement and "bureaucratic_inertia" not in active_lenses:
            active_lenses.append("bureaucratic_inertia")
        if req_investigative_forensics:
            if "propaganda" not in active_lenses: active_lenses.append("propaganda")
            if "kinesics" not in active_lenses: active_lenses.append("kinesics")
        if req_sovereign_debt_rollover and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_doval_subversion and "hybrid_covert" not in active_lenses:
            active_lenses.append("hybrid_covert")
        if req_modi_capex and "bureaucratic_inertia" not in active_lenses:
            active_lenses.append("bureaucratic_inertia")
        if req_jaishankar_hedging and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_sanyal_rating and "geo_economist" not in active_lenses:
            active_lenses.append("geo_economist")
        if req_deepak_jurisprudence and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_ranga_falsification and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        # Phases 434-440: Semiotic Iconography, Global Polycrisis Cascades & Sovereign Resilient Sieves
        if req_semiotic_deconstruct and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")
        if req_polycrisis_cascade and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_grayzone_subversion and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_glp1_metabolic and "food_security" not in active_lenses:
            active_lenses.append("food_security")
        if req_leo_orbital and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_taiwan_choke and "critical_minerals" not in active_lenses:
            active_lenses.append("critical_minerals")
        if req_electoral_lawfare and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        # Phases 441-447: Route active lenses for Sovereign Forensic Sieves
        if req_tripolar_condominium and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_ai_labor_displacement and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        if req_diaspora_subversion and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_gpu_export_chokepoint and "critical_minerals" not in active_lenses:
            active_lenses.append("critical_minerals")
        if req_reer_appreciation and "geo_economist" not in active_lenses:
            active_lenses.append("geo_economist")
        if req_supranational_deep_state and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_bullion_cyber_sovereignty and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        # Phases 448-449: Route active lenses
        if req_economist_polycrisis and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        if req_defense_interoperability and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        # Phase 450: Route active lenses
        if req_subcontinental_proxy_risk and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        # Phase 454: Route active lenses
        if req_sovereign_hyper_resilience and "geopolitical" not in active_lenses:
            active_lenses.append("geopolitical")
        # Phases 461-464: Route active lenses
        if req_bullion_marine_brand_sovereignty and "cash_flow" not in active_lenses:
            active_lenses.append("cash_flow")
        if req_impossible_trinity_tbml_opsec and "hybrid_covert" not in active_lenses:
            active_lenses.append("hybrid_covert")
        if req_constitutional_grayzone_proxy and "institutional_lawfare" not in active_lenses:
            active_lenses.append("institutional_lawfare")
        if req_mother_machine_sonar_hydrocide and "deep_tech" not in active_lenses:
            active_lenses.append("deep_tech")
        # Phase 465: Route active lenses
        if req_corporate_rnd_ipr_contagion:
            for lname in ("geo_economist", "cash_flow", "deep_tech", "demographic_infiltration"):
                if lname not in active_lenses:
                    active_lenses.append(lname)
        # Phase 466: Route active lenses
        if req_extraterritorial_oem_precursor_choke:
            for lname in ("critical_minerals", "hybrid_covert", "subsea_cables"):
                if lname not in active_lenses:
                    active_lenses.append(lname)
        # Phase 467: Route creator stylometry / narrative audit
        if req_creator_channel_audit and "propaganda" not in active_lenses:
            active_lenses.append("propaganda")

        # Post-routing synchronization of forensic boolean summary flags with finalized active_lenses
        req_kinesics = req_kinesics or ("kinesics" in active_lenses)
        req_cash = req_cash or ("cash_flow" in active_lenses)
        req_minerals = req_minerals or ("critical_minerals" in active_lenses)
        req_lawfare = req_lawfare or ("institutional_lawfare" in active_lenses)
        req_civilizational = req_civilizational or ("civilizational" in active_lenses)
        req_timeline = req_timeline or ("india_timeline" in active_lenses)

        # Resolve speaker profiles
        from .speaker_profiler import EpistemicSpeakerProfiler
        resolved_profiles = []
        seen_profile_ids = set()
        for leader in matched_leaders:
            prof = EpistemicSpeakerProfiler.get_profile(leader)
            if prof and prof.canonical_id not in seen_profile_ids:
                resolved_profiles.append(prof.to_dict())
                seen_profile_ids.add(prof.canonical_id)
        for prof in EpistemicSpeakerProfiler.resolve_from_text(prompt):
            if prof.canonical_id not in seen_profile_ids:
                resolved_profiles.append(prof.to_dict())
                seen_profile_ids.add(prof.canonical_id)

        return StrategicQuery(
            raw_prompt=prompt,
            target_summit=summit_full_name,
            target_event=summit_full_name,
            event_type=event_type,
            focal_date=focal_date,
            year=year,
            target_countries=matched_countries,
            target_leaders=matched_leaders,
            prioritized_lenses=active_lenses,
            requires_kinesics=req_kinesics,
            requires_cash_audit=req_cash,
            requires_negative_space=req_neg_space,
            requires_civilizational_depth=req_civilizational,
            requires_india_timeline=req_timeline,
            requires_demographic_audit=req_demographic,
            requires_minerals_audit=req_minerals,
            requires_lawfare_audit=req_lawfare,
            requires_chronology_arbitration=req_chronology,
            requires_abyssal_sovereignty=req_abyssal,
            requires_trophic_biosecurity=req_trophic,
            requires_cognitive_sovereignty=req_cognitive,
            requires_bullion_audit=req_bullion,
            requires_insurgency_audit=req_insurgency,
            requires_quantum_statecraft=req_quantum,
            requires_grayzone_micro_signal=req_grayzone_micro,
            requires_pnt_autonomy=req_pnt,
            requires_ai_governance=req_ai_gov,
            requires_proxy_warfare=req_proxy,
            requires_textual_triangulation=req_textual,
            requires_media_capture=req_media,
            requires_hydro_weaponization=req_hydro,
            requires_antiquity_restitution=req_antiquity,
            requires_diaspora_sanctuary=req_diaspora,
            requires_precious_metals=req_pm,
            requires_hydrocarbon_chokepoints=req_hydro_choke,
            requires_cognitive_resilience=req_cog_res,
            requires_nuclear_autonomy=req_nuc,
            requires_bop_shield=req_bop,
            requires_electoral_polarization=req_elec,
            requires_refinery_sabotage=req_refinery_sab,
            requires_hnwi_capital=req_hnwi,
            requires_gold_repatriation=req_gold_repat,
            requires_multi_agent_consensus=req_multi_agent,
            requires_paleogenomics=req_paleo,
            requires_epistemic_triangulation=req_triang,
            requires_soil_resilience=req_soil,
            requires_dharmic_sovereignty=req_dharmic_sov,
            requires_sectoral_rotation=req_sec_rot,
            requires_island_net_security=req_island_sec,
            requires_cbdc_surveillance=req_cbdc_surv,
            requires_interagency_synergy=req_interagency,
            requires_bank_crar=req_bank_crar,
            requires_bureaucratic_friction=req_bur_fric,
            requires_gan_radar=req_gan_radar,
            requires_high_altitude_airlift=req_high_airlift,
            requires_bigtech_algorithmic_sovereignty=req_algo_sov,
            requires_sacred_economy=req_sacred_econ,
            requires_outward_asset_capture=req_outward_odi,
            requires_archaeo_astronomy=req_archaeo_astro,
            requires_black_projects=req_black_proj,
            requires_trans_himalayan_hydrology=req_trans_hydro,
            requires_predatory_dumping=req_pred_dumping,
            requires_apaurusheya_epistemic=req_apaurusheya,
            requires_sacred_heritage_encroachment=req_heritage_encroach,
            requires_narrative_inversion=req_narr_inversion,
            requires_malacca_chokepoint=req_malacca,
            requires_ritual_ecological_sovereignty=req_ritual_eco,
            requires_dharmic_constitutionalism=req_dharmic_const,
            requires_partition_demystification=req_part_demyst,
            requires_canonical_epic_fidelity=req_epic_fidelity,
            requires_theological_apostasy_velocity=req_theol_apostasy,
            requires_aurobindonian_integration=req_aurobindo_integ,
            requires_shastric_dietary_plurality=req_shastric_diet,
            requires_archival_primary_source=req_archival_source,
            requires_academic_gatekeeping=req_academic_gate,
            requires_succession_continuity=req_succ_cont,
            requires_linguistic_sprachbund=req_ling_sprach,
            requires_indigenous_stem=req_indig_stem,
            requires_subaltern_memory=req_subalt_mem,
            requires_industrial_attrition=req_ind_attr,
            requires_imperial_debt_overreach=req_imp_debt,
            requires_colonial_drain_extraction=req_col_drain,
            requires_basel_gold=req_basel_gold,
            requires_mnemonic_fidelity=req_mnemonic_fid,
            requires_mitrokhin_deep_state=req_mitrokhin_ds,
            requires_puranic_boundary=req_puranic_bound,
            requires_polemics_ratio=req_polemics_ratio,
            requires_kishkindha_geography=req_kishkindha_geo,
            requires_vedic_decolonization=req_vedic_decolon,
            requires_quantum_spacetime=req_quantum_st,
            requires_semiconductor_antitrust=req_semi_antitrust,
            requires_fcra_ecclesiastical=req_fcra_eccles,
            requires_cinematic_sacrality=req_cinematic_sac,
            requires_infrastructure_capex_multiplier=req_infra_capex_mult,
            requires_classical_bullion_trade=req_classical_bullion,
            requires_asymmetric_statutory_lawfare=req_asym_lawfare,
            requires_cryptographic_decentralization=req_crypto_decent,
            requires_hormuz_escalation=req_hormuz_escal,
            requires_eurodollar_shadow_liquidity=req_eurodollar_drain,
            requires_black_swan_disruption=req_black_swan,
            requires_sovereign_gold_velocity=req_sovereign_gold_vel,
            requires_geopolitical_speech_forensics=req_speech_forensics,
            requires_sovereign_public_interest=req_sov_pub_int,
            requires_adversary_timing_correlation=req_adv_timing,
            requires_documentary_provenance=req_doc_prov,
            requires_bear_raid_derivative=req_bear_raid,
            requires_offshore_debt_covenant=req_debt_cov,
            requires_exfiltration_sanctuary=req_exfil_sanc,
            requires_retaliation_threat=req_retal_threat,
            requires_vigilance_remedy=req_vigil_rem,
            requires_speech_kinesic_chromatic=req_kinesic_chrom,
            requires_speech_omission=req_speech_omit,
            requires_tbml_customs=req_tbml,
            requires_defense_scada_tamper=req_scada_tamp,
            requires_cultural_sacrality_breach=req_cult_sac,
            requires_perjury_retributive_liability=req_perj_liab,
            requires_qdt_whistleblower=req_qdt_whistle,
            requires_sovereign_capex_impact=req_capex_imp,
            requires_bis_hidden_fx_swap=req_bis_fx,
            requires_offshore_ubo_shell=req_ubo_shell,
            requires_speech_to_balance_sheet_divergence=req_speech_balsheet,
            requires_kinesic_contextual_baseline=req_kinesic_baseline,
            requires_chanakya_neeti_upadha=req_chanakya_upadha,
            requires_kautilya_mandala_shadgunya=req_kautilya_saptanga,
            requires_krishna_rajadharma_exhaustion=req_krishna_rajadharma,
            requires_cloud_monopoly_fragility=req_cloud_monopoly,
            requires_cognitive_deception_misdirection=req_cognitive_deception,
            requires_counter_intel_honeytrap=req_ci_honeytrap,
            requires_maritime_net_security=req_maritime_net_sec,
            requires_false_flag_narrative=req_false_flag_narrative,
            requires_sovereign_cyber_extortion=req_sov_cyber_extort,
            requires_maritime_port_dual_use=req_port_dual_use,
            requires_revealed_preference_divergence=req_revealed_pref_div,
            requires_sovereign_debt_syndicate=req_debt_syndicate,
            requires_asymmetric_weapon_proliferation=req_asym_weapon_leak,
            requires_legacy_infra_obsolescence=req_legacy_infra_obs,
            requires_speculative_capex_overhang=req_spec_capex_overhang,
            requires_subnational_fragmentation_lawfare=req_subnat_frag_lawfare,
            requires_civilizational_epistemic_integrity=req_civ_epistemic_int,
            requires_algorithmic_cognitive_subversion=req_algo_cog_subversion,
            requires_critical_scada_hardware_backdoor=req_scada_hw_backdoor,
            requires_circular_venture_valuation=req_circ_venture_val,
            requires_monopoly_patent_suppression=req_monopoly_patent_supp,
            requires_sub_replacement_demographic_extinction=req_sub_replace_demog,
            requires_physical_capex_multiplier=req_phys_capex_mult,
            requires_open_system_asymmetric_infiltration=req_open_sys_infil,
            requires_dynastic_shadow_cabinet=req_dynastic_shadow_cab,
            requires_superpower_naval_coercion=req_naval_coercion,
            requires_semiconductor_executive_kompromat=req_semi_kompromat,
            requires_media_intelligence_leak_timing=req_media_leak_timing,
            requires_generative_media_hegemony=req_gen_media_hegemony,
            requires_silicon_microcode_killswitch=req_silicon_microcode_killswitch,
            requires_gpu_debt_contagion=req_gpu_debt_contagion,
            # Phases 396-415: Sovereign Asymmetric War, Balance-Sheet Realism & Civilizational Sovereignty Matrix
            requires_informal_sector_divergence=req_informal_divergence,
            requires_pboc_lgfv_liquidity_trap=req_pboc_liquidity,
            requires_asymmetric_air_defense_cost_exchange=req_air_defense_cer,
            requires_hypersonic_glide_penetration=req_hypersonic_glide,
            requires_sovereign_platform_regulatory_defiance=req_platform_defiance,
            requires_institutional_cartel_cross_shareholding=req_cartel_cross_holding,
            requires_msme_solvency_asphyxiation=req_msme_asphyxiation,
            requires_nuclear_launch_under_attack_latency=req_nuclear_latency,
            requires_border_state_narco_fiscal_subversion=req_border_narco,
            requires_trilateral_superpower_condominium_exclusion=req_condominium_exclusion,
            requires_quantum_hndl_vulnerability=req_quantum_hndl,
            requires_diplomatic_nonverbal_optics=req_diplomatic_optics,
            requires_cultural_religious_grayzone_lawfare=req_grayzone_lawfare,
            requires_critical_mineral_weaponization=req_mineral_weaponization,
            requires_agrochemical_food_weaponization=req_food_weaponization,
            requires_aviation_transit_slot_cartel=req_aviation_cartel,
            requires_airborne_command_survivability=req_airborne_command,
            requires_sub_tactical_honeytrap_espionage=req_honeytrap_espionage,
            requires_naval_electronic_warfare_suppression=req_naval_ew,
            requires_civilizational_epistemic_historiography=req_historiography_decolonial,
            # Phases 416-433: Sovereign Forensic Sieves & Strategic Council Titans
            requires_asymmetric_scada_blackout=req_scada_blackout,
            requires_synchronized_media_cartel=req_media_cartel,
            requires_deep_state_banking_lawfare=req_banking_lawfare,
            requires_directed_energy_weapon=req_dew_weapon,
            requires_multilateral_alliance_autonomy=req_alliance_autonomy,
            requires_offshore_banking_repatriation=req_offshore_repatriation,
            requires_foreign_intel_penetration=req_foreign_intel_pen,
            requires_cognitive_atrophy_displacement=req_cognitive_atrophy,
            requires_demographic_border_fortification=req_demographic_fort,
            requires_algorithmic_faceless_procurement=req_faceless_procurement,
            requires_investigative_forensics_negative_space=req_investigative_forensics,
            requires_sovereign_debt_rollover_risk=req_sovereign_debt_rollover,
            requires_asymmetric_subversion_counter_penetration=req_doval_subversion,
            requires_sovereign_capex_escape_velocity=req_modi_capex,
            requires_multipolar_hedging_reciprocal_leverage=req_jaishankar_hedging,
            requires_credit_rating_cartel_bias=req_sanyal_rating,
            requires_civilizational_jurisprudence_decolonial=req_deepak_jurisprudence,
            requires_empirical_falsification_cryptographic=req_ranga_falsification,
            # Phases 434-440: Semiotic Iconography, Global Polycrisis Cascades & Sovereign Resilient Sieves
            requires_semiotic_deconstruction=req_semiotic_deconstruct,
            requires_polycrisis_cascade=req_polycrisis_cascade,
            requires_cultural_religious_grayzone_subversion=req_grayzone_subversion,
            requires_glp1_metabolic_shift=req_glp1_metabolic,
            requires_leo_orbital_weaponization=req_leo_orbital,
            requires_taiwan_semiconductor_choke=req_taiwan_choke,
            requires_electoral_lawfare_polarization=req_electoral_lawfare,
            # Phases 441-447: Sovereign Forensic Sieves & Multilateral Autonomy Tensors
            requires_tripolar_condominium=req_tripolar_condominium,
            requires_ai_labor_displacement=req_ai_labor_displacement,
            requires_diaspora_subversion=req_diaspora_subversion,
            requires_gpu_export_chokepoint=req_gpu_export_chokepoint,
            requires_reer_appreciation_friction=req_reer_appreciation,
            requires_supranational_deep_state=req_supranational_deep_state,
            requires_bullion_cyber_sovereignty=req_bullion_cyber_sovereignty,
            # Phases 448-449: Horizon Polycrisis & Multilateral Defense Interoperability
            requires_economist_polycrisis=req_economist_polycrisis,
            requires_defense_interoperability=req_defense_interoperability,
            # Phase 450: Subcontinental Proxy Risk & Silicon Venture Oligarchies
            requires_subcontinental_proxy_risk=req_subcontinental_proxy_risk,
            # Phase 454: Sovereign Cognitive Subterranean & Kinetic Interoperability
            requires_sovereign_hyper_resilience=req_sovereign_hyper_resilience,
            # Phases 455-460 Capstones: Epistemic Validation & Sovereign Industrial Propulsion
            requires_epistemic_validation=req_epistemic_validation,
            requires_industrial_propulsion=req_industrial_propulsion,
            # Phases 461-464: Bullion/Marine/Brand, Impossible Trinity/OPSEC, Constitutional/Grayzone, Mother-Machine/Sonar/Hydrocide
            requires_bullion_marine_brand_sovereignty=req_bullion_marine_brand_sovereignty,
            requires_impossible_trinity_tbml_opsec=req_impossible_trinity_tbml_opsec,
            requires_constitutional_grayzone_proxy=req_constitutional_grayzone_proxy,
            requires_mother_machine_sonar_hydrocide=req_mother_machine_sonar_hydrocide,
            # Phase 465: Corporate R&D/IPR Leakage, Bank RWA Concentration & Brain-Gain
            requires_corporate_rnd_ipr_contagion=req_corporate_rnd_ipr_contagion,
            # Phase 466: Extraterritorial Allied-OEM Choke & Maritime Precursor Contraband
            requires_extraterritorial_oem_precursor_choke=req_extraterritorial_oem_precursor_choke,
            # Phase 467: Checkpointed Creator Channel Ingestion & Stylometry Audit
            requires_creator_channel_audit=req_creator_channel_audit,
            secondary_summits=secondary_summits,
            speaker_profiles=resolved_profiles,
            confidence_threshold=0.80
        )


