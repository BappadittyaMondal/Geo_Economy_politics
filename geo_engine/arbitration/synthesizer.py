"""
5-Tier Response Protocol Synthesizer.
Reconciles all 20 analytical lenses, executes epistemic truth arbitration,
and outputs a complete, de-sanitized multilateral summit intelligence report.
"""

import math
import inspect
import logging
import re

logger = logging.getLogger(__name__)
from typing import Any, Dict, List, Optional, Tuple, Union
from ..core.models import (
    EpistemicTier,
    FinancialFlow,
    KinesicObservation,
    LensEvaluation,
    MemberCountryAudit,
    SummitAnalysisReport,
    SummitEvent,
    TemporalMode,
)
from ..core.epistemic_hierarchy import EpistemicArbitrator, TruthClaim
from ..core.temporal_guardrail import TemporalGuardrail
from .negative_space import NegativeSpaceDiffEngine
from ..lenses import (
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
    FoodSecurityLens,
    MilitaryReadinessLens,
    SubseaCablesLens,
    AstroPoliticsLens,
)


class SummitSynthesizer:
    """The master synthesis engine running the 5-Tier Response Protocol."""

    COUNTRY_AUDIT_TEMPLATES: Dict[str, MemberCountryAudit] = {
        "India": MemberCountryAudit(
            country_name="India (Bharat)",
            public_domestic_narrative="Projected domestically as the unchallenged 'Vishwa-Bandhu' (universal friend) and legitimate leader of the Global South, securing national energy interests without compromising global stature.",
            geopolitical_yield="Maintained strict strategic autonomy; ensured the bloc did not adopt an anti-Western or anti-US security posture; blocked Chinese institutional hegemony from within while preserving ties with Quad partners.",
            hard_cash_yield_usd=28_500_000_000.0,
            concessions_or_vulnerabilities="Bilateral trade deficit with China remains unaddressed and massive ($100B+); ongoing military mobilization expenditures along the Line of Actual Control (LAC).",
            strategic_autonomy_score=0.92,
            key_bilateral_postures={
                "Russia": "Deep strategic energy and defense supply continuity; non-predatory cooperation.",
                "China": "Managed non-kinetic stabilization along borders; persistent systemic rivalry.",
                "West/Quad": "Active institutional hedging; defense co-production with France and USA."
            }
        ),
        "China": MemberCountryAudit(
            country_name="China",
            public_domestic_narrative="Sells the summit domestically as historic confirmation of China's rise to the leadership of the non-Western world, cementing the irreversible decline of American hegemony.",
            geopolitical_yield="Expanded international footprint of CIPS and Yuan clearing across participating central banks; opened captive markets for its industrial overcapacity in EVs, solar cells, and batteries.",
            hard_cash_yield_usd=32_000_000_000.0,
            concessions_or_vulnerabilities="Failed to convert BRICS into an overt anti-NATO military-political bloc due to Indian and Brazilian resistance; growing wariness among members regarding sovereign debt traps.",
            strategic_autonomy_score=0.88,
            key_bilateral_postures={
                "Russia": "Asymmetric economic integration; locking in discounted Russian hydrocarbons.",
                "India": "Tactical de-escalation on borders while continuing economic and diplomatic encirclement."
            }
        ),
        "Russia": MemberCountryAudit(
            country_name="Russia",
            public_domestic_narrative="Framed as the definitive collapse of Western isolation policies and the triumph of the multipolar Eurasian resistance against Atlantic imperialism.",
            geopolitical_yield="Secured multi-year sovereign off-take guarantees for crude oil, natural gas, and fertilizer exports; validated domestic wartime economy and consolidated the INSTC transport corridor.",
            hard_cash_yield_usd=36_000_000_000.0,
            concessions_or_vulnerabilities="Deepening structural economic and financial dependency on Beijing; holding tens of billions in non-convertible foreign local currency balances (INR/AED) in foreign accounts.",
            strategic_autonomy_score=0.74,
            key_bilateral_postures={
                "China": "Vital economic lifeline at the cost of gradual junior-partner subordination.",
                "India": "Crucial diplomatic counter-weight to avoid total dependence on Beijing."
            }
        ),
        "Brazil": MemberCountryAudit(
            country_name="Brazil",
            public_domestic_narrative="Positioned as the progressive democratic bridge uniting the Global South with Western multilateral climate and environmental institutions.",
            geopolitical_yield="Enhanced multilateral leverage in agricultural trade negotiations; secured climate finance pledges through the New Development Bank (NDB) without IMF-style austerity conditionalities.",
            hard_cash_yield_usd=9_500_000_000.0,
            concessions_or_vulnerabilities="Exposed to diplomatic backlash from the US and EU whenever the bloc issues polarizing communiques; strained balance between agricultural exports and environmental standards.",
            strategic_autonomy_score=0.80,
            key_bilateral_postures={
                "China": "Primary market for soy, beef, and iron ore.",
                "USA": "Essential partner for democratic and constitutional institutional stability."
            }
        ),
        "South Africa": MemberCountryAudit(
            country_name="South Africa",
            public_domestic_narrative="Celebrated as the diplomatic gateway to the African continent and the primary champion of African industrial development and debt relief.",
            geopolitical_yield="Elevated national international standing despite severe domestic economic stagnation; secured preferential infrastructure funding commitments from the NDB.",
            hard_cash_yield_usd=4_200_000_000.0,
            concessions_or_vulnerabilities="Severe domestic energy, port, and logistics crises fundamentally impede its ability to absorb large-scale manufacturing foreign direct investment.",
            strategic_autonomy_score=0.70,
            key_bilateral_postures={
                "China": "Major infrastructure financier and bilateral mining consumer.",
                "India": "Historical solidarity and maritime cooperation in the Indian Ocean."
            }
        ),
        "Iran": MemberCountryAudit(
            country_name="Iran",
            public_domestic_narrative="Hailed domestically as proof of the Islamic Republic's revolutionary durability and permanent institutional integration into the world's premier emerging powers.",
            geopolitical_yield="Significant sanctions mitigation; formal integration into the International North-South Transport Corridor (INSTC); enhanced military deterrence through diplomatic legitimacy.",
            hard_cash_yield_usd=7_800_000_000.0,
            concessions_or_vulnerabilities="Secondary OFAC sanctions continue to paralyze private corporate investment from fellow BRICS states; high inflation and currency depreciation remain uncurbed.",
            strategic_autonomy_score=0.72,
            key_bilateral_postures={
                "Russia": "Critical security and military-technical co-production partner.",
                "Saudi Arabia": "Fragile Beijing-brokered cold peace; cautious diplomatic détente."
            }
        ),
        "Saudi Arabia & UAE": MemberCountryAudit(
            country_name="Saudi Arabia & UAE",
            public_domestic_narrative="Depicted as the sovereign masters of 21st-century multi-alignment, effortlessly bridging Eastern energy markets with Western financial capitals.",
            geopolitical_yield="Maximized pricing power in global energy markets; diversified sovereign wealth fund portfolios; established themselves as the premier clearing hubs for non-dollar commodity trade.",
            hard_cash_yield_usd=18_000_000_000.0,
            concessions_or_vulnerabilities="Under intense American security scrutiny; strictly refuse to dismantle US dollar currency pegs or risk core US defense umbrella agreements.",
            strategic_autonomy_score=0.85,
            key_bilateral_postures={
                "USA": "Non-negotiable primary security and defense guarantor.",
                "India & China": "Primary long-term hydrocarbon consumers and massive tech/infrastructure investment destinations."
            }
        ),
        "Egypt & Ethiopia": MemberCountryAudit(
            country_name="Egypt & Ethiopia",
            public_domestic_narrative="Projected as triumphant entry into the premier emerging-market economic bloc, securing debt relief and foreign currency swap lines.",
            geopolitical_yield="Access to alternative liquidity pools through the NDB; diversification away from sole reliance on Western and Bretton Woods institutions.",
            hard_cash_yield_usd=5_100_000_000.0,
            concessions_or_vulnerabilities="Acute bilateral friction over the Grand Ethiopian Renaissance Dam (GERD) imported directly into the bloc, paralyzing joint diplomatic security initiatives.",
            strategic_autonomy_score=0.62,
            key_bilateral_postures={
                "Gulf States": "Essential financial patrons and bailout providers.",
                "China": "Dominant sovereign creditor and infrastructure builder."
            }
        ),
        "Spain": MemberCountryAudit(
            country_name="Spain",
            public_domestic_narrative="Domestically framed as upholding Schengen border integrity and southern European coastal security while maintaining progressive human rights standards.",
            geopolitical_yield="Secured EU Frontex border surveillance deployments and European solidarity funding for Mediterranean maritime patrol infrastructure.",
            hard_cash_yield_usd=1_200_000_000.0,
            concessions_or_vulnerabilities="High logistical friction along Andalucian coastal facilities and autonomous enclaves (Ceuta/Melilla); bilateral friction with Morocco over migration flow leverage.",
            strategic_autonomy_score=0.68,
            key_bilateral_postures={
                "Morocco": "Critical transit control partner; ongoing diplomatic friction over migration leverage.",
                "EU/Brussels": "Primary institutional and fiscal lifeline for border enforcement."
            }
        ),
        "Morocco": MemberCountryAudit(
            country_name="Morocco",
            public_domestic_narrative="Sovereign leverage asserted over transit corridors and bilateral diplomatic concessions regarding Western Sahara recognition.",
            geopolitical_yield="Maximized diplomatic leverage over Madrid and Brussels; extraction of development aid and security equipment grants in exchange for transit interdiction.",
            hard_cash_yield_usd=800_000_000.0,
            concessions_or_vulnerabilities="Reputational exposure in international human rights forums; domestic socio-economic strain in northern transit zones.",
            strategic_autonomy_score=0.75,
            key_bilateral_postures={
                "Spain": "Leveraged neighbor in bilateral transit negotiations.",
                "USA": "Security patron and diplomatic guarantor on Western Sahara."
            }
        ),
        "USA": MemberCountryAudit(
            country_name="USA",
            public_domestic_narrative="Framed as the essential defense guarantor of rules-based international order and freedom of maritime navigation.",
            geopolitical_yield="Maintained global dollar reserve centrality, secondary sanctions deterrence, and bilateral security alliance umbrellas.",
            hard_cash_yield_usd=50_000_000_000.0,
            concessions_or_vulnerabilities="Fiscal deficit expansion; diplomatic fatigue across Global South regarding extraterritorial sanctions overreach.",
            strategic_autonomy_score=0.95,
            key_bilateral_postures={
                "China": "Systemic strategic and technological rivalry.",
                "Europe/Quad": "Core alliance network for collective deterrence."
            }
        ),
        "Taiwan": MemberCountryAudit(
            country_name="Taiwan",
            public_domestic_narrative="Framed domestically as democratic resiliency and technological indispensability to global semiconductor supply chains.",
            geopolitical_yield="Strengthened bilateral security commitments and diversified supply chain fabrication corridors with US and democratic allies.",
            hard_cash_yield_usd=15_000_000_000.0,
            concessions_or_vulnerabilities="Extreme geographic proximity to PLA coastal saturation and naval blockade vulnerability.",
            strategic_autonomy_score=0.65,
            key_bilateral_postures={
                "USA": "Indispensable military hardware and security guarantor.",
                "China": "Existential coercive threat and airspace pressure."
            }
        ),
        "Ukraine": MemberCountryAudit(
            country_name="Ukraine",
            public_domestic_narrative="Framed as the frontline bastion defending European democratic sovereignty and territorial integrity against imperial aggression.",
            geopolitical_yield="Secured ongoing Western defense materiel, financial budgetary support, and accelerated EU integration roadmap.",
            hard_cash_yield_usd=25_000_000_000.0,
            concessions_or_vulnerabilities="Severe industrial and demographic devastation; total reliance on external foreign funding and ammunition supply.",
            strategic_autonomy_score=0.45,
            key_bilateral_postures={
                "NATO/US": "Vital military and financial lifeline.",
                "Russia": "Active existential kinetic war."
            }
        ),
        "Saudi Arabia": MemberCountryAudit(
            country_name="Saudi Arabia",
            public_domestic_narrative="Vision 2030 sovereign diversification bridging traditional hydrocarbon leverage with non-Western liquidity corridors.",
            geopolitical_yield="Strategic pricing autonomy inside OPEC+ and multi-vector G20/BRICS bargaining optionality.",
            hard_cash_yield_usd=18_000_000_000.0,
            concessions_or_vulnerabilities="US security umbrella dependence vs Gulf maritime chokepoint risk.",
            strategic_autonomy_score=0.80,
            key_bilateral_postures={"India": "Strategic refinery & IMEC corridor partner.", "USA": "Security & petrodollar rebalancing."}
        ),
        "UAE": MemberCountryAudit(
            country_name="UAE",
            public_domestic_narrative="Positions Abu Dhabi/Dubai as neutral sovereign logistics, AI CapEx, and CEPA trade hub linking Asia, Africa, and Europe.",
            geopolitical_yield="Expanded AED-INR non-oil trade settlement and multilateral port infrastructure footprint.",
            hard_cash_yield_usd=15_000_000_000.0,
            concessions_or_vulnerabilities="Exposure to secondary sanctions compliance audits on re-export hubs.",
            strategic_autonomy_score=0.83,
            key_bilateral_postures={"India": "Tier-1 CEPA & fintech corridor.", "USA": "Defense procurement & AI export controls."}
        ),
        "Egypt": MemberCountryAudit(
            country_name="Egypt",
            public_domestic_narrative="Leverages Suez Canal transit centrality and BRICS/multilateral development credit to stabilize IMF macro-fiscal pressures.",
            geopolitical_yield="Hard-currency liquidity lifelines from Gulf SWFs, EU guarantees, and multilateral lenders.",
            hard_cash_yield_usd=8_500_000_000.0,
            concessions_or_vulnerabilities="Red Sea/Suez toll revenue shock and external sovereign debt servicing burden.",
            strategic_autonomy_score=0.62,
            key_bilateral_postures={"Saudi/UAE": "Anchor Gulf sovereign depositors.", "India": "Suez industrial zone investment."}
        ),
        "Ethiopia": MemberCountryAudit(
            country_name="Ethiopia",
            public_domestic_narrative="Emphasizes Nile basin developmental sovereignty and BRICS+ African gateway status.",
            geopolitical_yield="Diversified industrial infrastructure financing and Red Sea maritime access diplomacy.",
            hard_cash_yield_usd=2_500_000_000.0,
            concessions_or_vulnerabilities="Landlocked maritime vulnerability and domestic FX reserve scarcity.",
            strategic_autonomy_score=0.66,
            key_bilateral_postures={"China": "Legacy infrastructure creditor.", "AU": "Host & continental diplomatic anchor."}
        ),
        "Germany": MemberCountryAudit(
            country_name="Germany",
            public_domestic_narrative="Frames G20 engagement around industrial competitiveness, rules-based green transition, and de-risking critical supply chains.",
            geopolitical_yield="Sustained export market access across Indo-Pacific and European fiscal governance leadership.",
            hard_cash_yield_usd=12_000_000_000.0,
            concessions_or_vulnerabilities="Post-Russian gas energy cost inflation and heavy manufacturing exposure to China tariffs/dumping.",
            strategic_autonomy_score=0.72,
            key_bilateral_postures={"USA": "NATO security anchor vs IRA industrial subsidy friction.", "China": "De-risking without full decoupling."}
        ),
        "Japan": MemberCountryAudit(
            country_name="Japan",
            public_domestic_narrative="Champions Free and Open Indo-Pacific resilience, trusted digital connectivity, and semiconductor friend-shoring.",
            geopolitical_yield="Expanded ODA infrastructure diplomacy across ASEAN/India and allied mineral supply agreements.",
            hard_cash_yield_usd=16_000_000_000.0,
            concessions_or_vulnerabilities="Demographic shrinkage, sovereign JGB yield pressure, and Malacca maritime energy exposure.",
            strategic_autonomy_score=0.76,
            key_bilateral_postures={"USA": "Treaty alliance centerpiece.", "India": "Quad industrial & high-speed rail partnership."}
        ),
        "United Kingdom": MemberCountryAudit(
            country_name="United Kingdom",
            public_domestic_narrative="Projects Global Britain City-of-London green finance, fintech clearing, and Indo-Pacific security engagement.",
            geopolitical_yield="Financial services standardization and bilateral FTA negotiations.",
            hard_cash_yield_usd=9_500_000_000.0,
            concessions_or_vulnerabilities="Post-Brexit fiscal tightrope and declining domestic industrial base.",
            strategic_autonomy_score=0.71,
            key_bilateral_postures={"USA": "AUKUS intelligence & security convergence.", "India": "Tech Security Initiative & trade pact."}
        ),
        "France": MemberCountryAudit(
            country_name="France",
            public_domestic_narrative="Advocates European strategic autonomy, sovereign defense-industrial export diplomacy, and debt-relief pacts for Global South.",
            geopolitical_yield="Long-cycle defense/nuclear export contracts across India, Middle East, and Indo-Pacific territories.",
            hard_cash_yield_usd=14_000_000_000.0,
            concessions_or_vulnerabilities="Eroding Sahel sphere of influence and domestic pension/fiscal deficit friction.",
            strategic_autonomy_score=0.78,
            key_bilateral_postures={"India": "Co-development defense & space partner.", "EU": "Franco-German fiscal engine."}
        ),
        "Italy": MemberCountryAudit(
            country_name="Italy",
            public_domestic_narrative="Centers Mattei Plan Mediterranean energy-hub diplomacy and IMEC Trieste corridor connectivity.",
            geopolitical_yield="North-South Mediterranean gas/cable gateway positioning after BRI exit.",
            hard_cash_yield_usd=6_500_000_000.0,
            concessions_or_vulnerabilities="High public debt-to-GDP ratio constraining unilateral fiscal stimulus.",
            strategic_autonomy_score=0.69,
            key_bilateral_postures={"USA": "Transatlantic alignment post-BRI withdrawal.", "India": "Mediterranean-Indo-Pacific maritime corridor."}
        ),
        "Canada": MemberCountryAudit(
            country_name="Canada",
            public_domestic_narrative="Positions critical minerals, LNG exports, and USMCA supply integration as G20 North American pillars.",
            geopolitical_yield="Allied critical-mineral processing off-take commitments.",
            hard_cash_yield_usd=7_500_000_000.0,
            concessions_or_vulnerabilities="Over-reliance on US trade corridor (>75% exports) and domestic diaspora/political polarization.",
            strategic_autonomy_score=0.68,
            key_bilateral_postures={"USA": "Deep North American trade integration.", "India": "Strained political ties vs mineral complementarity."}
        ),
        "Australia": MemberCountryAudit(
            country_name="Australia",
            public_domestic_narrative="Balances resource-export cash flows with AUKUS/Quad deterrence and lithium/rare-earth refining autonomy.",
            geopolitical_yield="Long-term LNG and critical mineral supply contracts to Northeast Asia and Quad allies.",
            hard_cash_yield_usd=11_000_000_000.0,
            concessions_or_vulnerabilities="Chinese commodity demand concentration vs naval deterrence buildup costs.",
            strategic_autonomy_score=0.77,
            key_bilateral_postures={"USA": "AUKUS nuclear submarine & defense shield.", "India": "ECTA resource & Quad maritime alignment."}
        ),
        "South Korea": MemberCountryAudit(
            country_name="South Korea",
            public_domestic_narrative="Leverages K-Defense hardware exports, memory semiconductor dominance, and shipbuilding parity across G20.",
            geopolitical_yield="Tier-1 high-tech manufacturing CapEx wins and defense export orderbooks.",
            hard_cash_yield_usd=13_500_000_000.0,
            concessions_or_vulnerabilities="Caught between US semiconductor export controls and Chinese intermediate-goods dependence.",
            strategic_autonomy_score=0.73,
            key_bilateral_postures={"USA": "Extended nuclear deterrence umbrella.", "China": "Sensitive supply-chain exposure."}
        ),
        "Indonesia": MemberCountryAudit(
            country_name="Indonesia",
            public_domestic_narrative="Executes bebas-aktif (independent-active) nickel down-streaming industrial policy across G20 and ASEAN.",
            geopolitical_yield="Direct domestic EV battery smelting CapEx captured via raw ore export bans.",
            hard_cash_yield_usd=10_500_000_000.0,
            concessions_or_vulnerabilities="Chinese smelter capital concentration vs Western IRA mineral traceability rules.",
            strategic_autonomy_score=0.81,
            key_bilateral_postures={"China": "Nickel processing CapEx inflows.", "USA": "Limited FTA critical-mineral push."}
        ),
        "Mexico": MemberCountryAudit(
            country_name="Mexico",
            public_domestic_narrative="Monetizes North American near-shoring manufacturing boom under USMCA while hedging sovereign energy rules.",
            geopolitical_yield="Sustained FDI inflows into northern automotive/electronics corridors.",
            hard_cash_yield_usd=14_500_000_000.0,
            concessions_or_vulnerabilities="US tariff/rules-of-origin renegotiation leverage and cartels/grid capacity bottlenecks.",
            strategic_autonomy_score=0.67,
            key_bilateral_postures={"USA": "Paramount near-shoring trade dependence.", "China": "Transit tariff scrutiny."}
        ),
        "Argentina": MemberCountryAudit(
            country_name="Argentina",
            public_domestic_narrative="Promotes radical fiscal stabilization, RIGI lithium/shale deregulation, and Western-anchored capital re-entry.",
            geopolitical_yield="Committed mining and Vaca Muerta energy export liberalization frameworks.",
            hard_cash_yield_usd=5_000_000_000.0,
            concessions_or_vulnerabilities="IMF debt overhang, FX reserve fragility, and PBOC currency swap rollover pressure.",
            strategic_autonomy_score=0.61,
            key_bilateral_postures={"USA": "Strategic Western pivot & IMF support.", "China": "Pragmatic swap line retention."}
        ),
        "Turkey": MemberCountryAudit(
            country_name="Turkey",
            public_domestic_narrative="Operates transactional Black Sea-Middle East corridor brokerage balancing NATO defense ties with Eurasian trade.",
            geopolitical_yield="Defense drone exports, energy transit hub fees, and diplomatic mediation leverage.",
            hard_cash_yield_usd=7_000_000_000.0,
            concessions_or_vulnerabilities="Chronic inflation, lira fragility, and US F-35/sanction friction.",
            strategic_autonomy_score=0.79,
            key_bilateral_postures={"NATO/US": "Transactional alliance bargaining.", "Russia": "Energy/grain transit arbitrage."}
        ),
        "European Union": MemberCountryAudit(
            country_name="European Union",
            public_domestic_narrative="Advocates Carbon Border Adjustment (CBAM), regulatory AI/DMA standards, and de-risked green trade pacts.",
            geopolitical_yield="Regulatory Brussels-effect leverage over market access and development banking pledges.",
            hard_cash_yield_usd=19_000_000_000.0,
            concessions_or_vulnerabilities="Energy cost competitiveness gap vs US/China and internal fiscal/defense fragmentation.",
            strategic_autonomy_score=0.74,
            key_bilateral_postures={"USA": "Trade subsidy friction vs Ukraine security unity.", "India": "Trade, CBAM & DPI standards negotiation."}
        ),
        "African Union": MemberCountryAudit(
            country_name="African Union",
            public_domestic_narrative="Uses permanent G20 seat to demand concessional MDB reform, critical-mineral value retention, and debt-service suspension.",
            geopolitical_yield="Institutional agenda-setting parity at G20 sovereign debt and climate finance tables.",
            hard_cash_yield_usd=8_000_000_000.0,
            concessions_or_vulnerabilities="Acute Eurobond rollover stress and infrastructure dependency on Chinese/Gulf creditors.",
            strategic_autonomy_score=0.73,
            key_bilateral_postures={"India": "G20 inclusion champion & Voice of Global South.", "China": "FOCAC infrastructure creditor parity."}
        )
    }

    @classmethod
    def generate_country_ledgers(
        cls,
        target_countries: Optional[List[str]] = None,
        summit_name: str = "",
        fixture_mode: bool = True,
        claims: Optional[List[Any]] = None,
        financial_flows: Optional[List[Any]] = None,
        is_verification_query: bool = False,
        event_type: str = "SUMMIT",
    ) -> List[MemberCountryAudit]:
        """Generates 4-dimensional country audits, isolating verification rumors from BRICS summit baselines."""
        verified_flow_actors = set()
        for ff in (financial_flows or []):
            for attr in ("source_country", "target_country", "donor_country", "recipient_country", "country"):
                val = str(getattr(ff, attr, "") if not isinstance(ff, dict) else ff.get(attr, "")).strip().lower()
                if val:
                    verified_flow_actors.add(val)

        def _has_verified_cash(country: str, rel_claims: List[str]) -> bool:
            c_low = country.lower()
            if c_low in verified_flow_actors or any(c_low in va for va in verified_flow_actors):
                return True
            return any(bool(re.search(r"(?:\$\s*\d|\bbillion\b|\bescrow\b|\btranche\b)", rc, re.I)) for rc in rel_claims)

        def _dynamic_augment(base: MemberCountryAudit, country: str) -> MemberCountryAudit:
            if fixture_mode and not claims:
                return base
            event_label = summit_name or "Active Strategic Event"
            c_low = country.lower()
            rel_claims = [
                str(getattr(c, "asserted_fact", getattr(c, "assertion", ""))).strip()
                for c in (claims or [])
                if c_low in str(getattr(c, "asserted_fact", getattr(c, "assertion", ""))).lower()
            ]
            context_snippet = rel_claims[0][:160] if rel_claims else f"Evaluated dynamically under {event_label}."
            if fixture_mode:
                return base
            is_non_summit_ctx = (
                is_verification_query
                or "verification" in event_label.lower()
                or str(event_type).upper() in ("STRATEGIC_EVENT", "CIVILIZATIONAL_CRISIS", "HYBRID_WARFARE")
            ) and not any(k in event_label.lower() for k in ("brics", "g20", "g-20", "sco", "quad", "summit"))
            cash_ok = _has_verified_cash(country, rel_claims)
            if is_non_summit_ctx:
                return MemberCountryAudit(
                    country_name=base.country_name,
                    public_domestic_narrative=(
                        f"[{event_label}] {context_snippet} | Bilateral / Institutional Audit Posture: "
                        f"{country} narrative awaits primary documentary & audiovisual provenance verification."
                    ),
                    geopolitical_yield=(
                        f"Bilateral perception and soft-power optics audit for {country} under provisional verification gate."
                        if not cash_ok
                        else base.geopolitical_yield
                    ),
                    hard_cash_yield_usd=base.hard_cash_yield_usd if cash_ok else 0.0,
                    concessions_or_vulnerabilities=f"Domestic & bilateral optical sensitivity around uncorroborated '{event_label}' claims.",
                    strategic_autonomy_score=base.strategic_autonomy_score,
                    key_bilateral_postures={"Verification Scope": f"Primary source authentication required for {country} attribution."},
                )
            cash_yield = base.hard_cash_yield_usd if cash_ok else 0.0
            geo_yield = (
                base.geopolitical_yield
                if cash_ok
                else f"[INFERRED_BEHAVIORAL] {base.geopolitical_yield} (Zero verified binding CapEx escrow in prompt)"
            )
            return MemberCountryAudit(
                country_name=base.country_name,
                public_domestic_narrative=f"[{event_label}] {context_snippet} | Baseline Posture: {base.public_domestic_narrative}",
                geopolitical_yield=geo_yield,
                hard_cash_yield_usd=cash_yield,
                concessions_or_vulnerabilities=base.concessions_or_vulnerabilities,
                strategic_autonomy_score=base.strategic_autonomy_score,
                key_bilateral_postures=dict(base.key_bilateral_postures),
            )

        if target_countries:
            ledgers = []
            for country in target_countries:
                c_norm = country.strip().lower()
                matched = None
                # Exact key match first so 'Saudi Arabia' / 'UAE' never collide with merged templates
                for key, template in cls.COUNTRY_AUDIT_TEMPLATES.items():
                    if key.lower() == c_norm:
                        matched = _dynamic_augment(template, country)
                        break
                if matched is None:
                    for key, template in cls.COUNTRY_AUDIT_TEMPLATES.items():
                        k_lower = key.lower()
                        if k_lower.startswith(c_norm) or c_norm in k_lower:
                            matched = _dynamic_augment(template, country)
                            break
                if matched and all(l.country_name != matched.country_name for l in ledgers):
                    ledgers.append(matched)
                elif not matched:
                    rel_c = [
                        str(getattr(c, "asserted_fact", getattr(c, "assertion", ""))).strip()
                        for c in (claims or [])
                        if c_norm in str(getattr(c, "asserted_fact", getattr(c, "assertion", ""))).lower()
                    ]
                    unlisted_cash_ok = fixture_mode or _has_verified_cash(country, rel_c)
                    ledgers.append(MemberCountryAudit(
                        country_name=country,
                        public_domestic_narrative=f"[{summit_name or 'Strategic Audit'}] Domestic state media in {country} frames event through national sovereignty, economic security, and regional stability lenses.",
                        geopolitical_yield=(
                            f"Bilateral strategic leverage and diplomatic posture consolidation for {country}."
                            if unlisted_cash_ok
                            else f"[INFERRED_BEHAVIORAL] Bilateral strategic leverage and diplomatic posture for {country} (Zero verified CapEx escrow in prompt)."
                        ),
                        hard_cash_yield_usd=1_000_000_000.0 if unlisted_cash_ok else 0.0,
                        concessions_or_vulnerabilities="Exposure to regional friction, supply chain disruption, and external trade/sanctions pressures.",
                        strategic_autonomy_score=0.70,
                        key_bilateral_postures={"Multilateral": "Pragmatic sovereign hedging."}
                    ))
            if ledgers:
                return ledgers

        if "g20" in (summit_name or "").lower() or "g-20" in (summit_name or "").lower():
            return [
                _dynamic_augment(cls.COUNTRY_AUDIT_TEMPLATES[k], k)
                for k in (
                    "India", "USA", "China", "Germany", "Japan", "United Kingdom",
                    "France", "Italy", "Canada", "Russia", "Brazil", "Australia",
                    "South Korea", "South Africa", "Saudi Arabia", "Indonesia",
                    "Mexico", "Argentina", "Turkey", "European Union", "African Union"
                )
            ]

        # Default 8 core BRICS member country audits
        return [
            _dynamic_augment(cls.COUNTRY_AUDIT_TEMPLATES[k], k)
            for k in ("India", "China", "Russia", "Brazil", "South Africa", "Iran", "Saudi Arabia & UAE", "Egypt & Ethiopia")
        ]

    @classmethod
    def apply_inter_lens_coupling(
        cls,
        lens_evals: List[LensEvaluation],
        hard_money_audit: Dict[str, Any],
        arbitration_log: List[str]
    ) -> Tuple[List[LensEvaluation], float]:
        """
        Executes dynamic inter-lens cross-clamping and contradiction variance analysis:
        1. Financial Reality Clamp: When CapEx haircut >= 80%, clamps forward-looking
           commercial/diplomatic cooperation alignment (L01, L04, L05, L11) to <= 0.45.
        2. Kinetic Reality Clamp: When military/chokepoint friction is high, clamps
           propaganda rhetoric (L08) and kinesic warmth (L06).
        3. Contradiction Variance Penalty: Penalizes overall confidence when lower tiers
           rhetorically contradict verified physical/financial ground realities.
        """
        coupled_evals = []
        haircut_pct = hard_money_audit.get("aggregate_haircut_pct", 0.0)
        contradiction_penalty = 0.0

        for le in lens_evals:
            lname = le.lens_name.lower()
            new_align = le.alignment_score
            new_conf = le.confidence

            # Rule 1: Financial Reality Clamp on Forward Cooperation
            if haircut_pct >= 80.0:
                if any(k in lname for k in ["deep-tech", "geo-economic", "geopolitical balance", "digital sovereignty"]):
                    if new_align > 0.45:
                        new_align = 0.45
                        arbitration_log.append(
                            f"[INTER_LENS_CLAMP_FINANCIAL] CapEx haircut of {haircut_pct:.1f}% clamped '{le.lens_name}' alignment ceiling to 0.45."
                        )

            # Rule 2: Contradiction Detection between Rhetoric (Tier 5) and Hard Money (Tier 2)
            if "propaganda" in lname or le.primary_epistemic_tier == EpistemicTier.TIER_5_COMMUNIQUE_PR:
                if haircut_pct >= 80.0 and new_align > 0.60:
                    contradiction_penalty += 0.05
                    new_conf = min(new_conf, 0.40)
                    arbitration_log.append(
                        f"[INTER_LENS_CONTRADICTION] Tier 5 PR rhetoric ({new_align:.2f}) contradicted by Tier 2 CapEx haircut ({haircut_pct:.1f}%). PR confidence capped at 0.40."
                    )

            # Rule 3: Sparse Dynamical Matrix Coupling A: Petro-Logistics -> Macro-Economic Shock
            def _parse_val(v):
                if isinstance(v, (int, float)):
                    return float(v)
                if isinstance(v, str):
                    import re
                    m = re.search(r"([\d\.]+)\s*([mMkK]?)", v.replace(",", "").strip())
                    if m:
                        n = float(m.group(1))
                        u = m.group(2).upper()
                        return n * 1_000_000 if u == "M" else (n * 1_000 if u == "K" else n)
                return 0.0

            crude_rerouted = _parse_val(hard_money_audit.get("physical_crude_re_routed_bpd", 0.0))
            shadow_tankers = _parse_val(hard_money_audit.get("shadow_tanker_fleet_pct", 0.0))

            if crude_rerouted >= 1_500_000 or shadow_tankers >= 35.0:
                if any(k in lname for k in ["geo-econom", "geoeconom", "cash flow", "cashflow"]):
                    # Chokepoint risk increases freight and insurance spreads, dampening alignment
                    new_align = max(-0.80, round(new_align - 0.08, 2))
                    arbitration_log.append(
                        f"[CROSS_LENS_COUPLING_MATRIX] PetroLogistics shock (rerouted={crude_rerouted/1e6:.1f}M bpd, shadow_tankers={shadow_tankers:.1f}%) "
                        f"coupled into '{le.lens_name}' alignment ({new_align:+.2f})."
                    )

            # Rule 4: Dynamic Adversary Retaliatory Reaction Elasticity Matrix (Phase 71D)
            # High import dependence in critical mineral supply chains or strategic technology
            # triggers adversary retaliatory embargo elasticity, dampening deep-tech alignment.
            minerals_chokepoint = _parse_val(hard_money_audit.get("critical_minerals_import_dependency_pct", 0.0))
            if minerals_chokepoint >= 70.0:
                if any(k in lname for k in ["deep-tech", "deeptech", "critical mineral", "mineral"]):
                    retaliatory_risk = round(min(1.0, minerals_chokepoint / 100.0), 2)
                    new_align = max(-0.85, round(new_align - 0.05, 2))
                    arbitration_log.append(
                        f"[ADVERSARY_REACTION_ELASTICITY] Critical minerals import dependency ({minerals_chokepoint:.1f}%) "
                        f"elevates adversary retaliatory embargo risk (E={retaliatory_risk}). Applied counter-move dampening on '{le.lens_name}'."
                    )

            coupled_evals.append(LensEvaluation(
                lens_name=le.lens_name,
                alignment_score=new_align,
                confidence=new_conf,
                primary_epistemic_tier=le.primary_epistemic_tier,
                key_findings=le.key_findings,
                hard_metrics=le.hard_metrics,
                evidence_status=le.evidence_status
            ))

        return coupled_evals, min(0.20, contradiction_penalty)

    @classmethod
    def synthesize_report(
        cls,
        summit: SummitEvent,
        kinesic_observations: Optional[List[KinesicObservation]] = None,
        financial_flows: Optional[List[FinancialFlow]] = None,
        claims: Optional[List[Any]] = None,
        evidence_items: Optional[List[Any]] = None,
        fixture_mode: bool = True,
        prioritized_lenses: Optional[List[str]] = None,
        verify_claims: bool = True,
        learn_from_session: bool = False,
        persist_encounter: bool = True,
    ) -> SummitAnalysisReport:
        """
        Executes the end-to-end synthesis pipeline across all 5 tiers.
        """
        # Validate temporal guardrail
        mode, guidance = TemporalGuardrail.evaluate_event_mode(summit)
        summit.temporal_mode = mode

        # Stage B: Pre-Synthesis Fact Verification Gate (non-blocking)
        verification_notes: List[str] = []
        verification_penalty: float = 0.0
        fv_false = False
        fv_misleading = False
        fv_unverifiable = False
        fv_verified = False
        unverifiable_cnt = 0
        is_verification_claim_query = False
        if verify_claims:
            try:
                from ..verification.engine import FactVerificationEngine
                from ..verification.models import VerificationVerdict
                _fv = FactVerificationEngine()
                texts_to_verify: List[str] = []
                meta_dict = getattr(summit, "metadata", None) or {}
                for _cand in (
                    meta_dict.get("raw_prompt") if isinstance(meta_dict, dict) else None,
                    getattr(summit, "communique_text", None),
                    meta_dict.get("communique_text") if isinstance(meta_dict, dict) else None,
                    getattr(summit, "description", None),
                    getattr(summit, "title", None),
                    getattr(summit, "summit_name", None),
                ):
                    _s_txt = str(_cand or "").strip()
                    if len(_s_txt) >= 12 and _s_txt not in texts_to_verify:
                        texts_to_verify.append(_s_txt)
                for _c in (claims or []):
                    _c_txt = str(getattr(_c, "asserted_fact", getattr(_c, "assertion", "")) or "").strip()
                    if len(_c_txt) >= 12 and _c_txt not in texts_to_verify:
                        texts_to_verify.append(_c_txt)
                joined_v_text = " ".join(texts_to_verify[:12])
                q_v_low = joined_v_text.lower()
                is_verification_claim_query = any(
                    re.search(pat, q_v_low)
                    for pat in (
                        r"\bis it true\b", r"\bis it (?:a|an)\s+[a-z\s]{2,25}(?:attack|strike|war|hoax|fake|real|true)\b",
                        r"\bfact[\s-]?check\b", r"\bverify\s+(?:if|whether)\b",
                        r"\bviral\b", r"\bhoax\b", r"\brumou?r\b", r"\bdeepfake\b",
                        r"\bfake news\b", r"\balleged(?:ly)?\b", r"\btouch(?:ed|ing)?\b.*?\b(?:feet|foot)\b",
                        r"\bphotocall\b", r"\bspiritual leader\b",
                        r"\bdid\b.*\breally\b", r"\bwithout\s+(?:volume|page)?\s*citation\b",
                        r"\bcollected works\b.*\bquote\b"
                    )
                )
                if texts_to_verify:
                    fv_rep = _fv.verify_text(joined_v_text)
                    false_cnt = int(getattr(fv_rep, "false_claims_count", 0))
                    misleading_cnt = int(getattr(fv_rep, "misleading_claims_count", 0))
                    unverifiable_cnt = int(getattr(fv_rep, "unverifiable_claims_count", 0))
                    verified_cnt = int(getattr(fv_rep, "verified_claims_count", 0))
                    flagged_cnt = false_cnt + misleading_cnt
                    total_analyzed = int(getattr(fv_rep, "total_claims_analyzed", len(getattr(fv_rep, "claim_results", []))))
                    verdict_str = getattr(getattr(fv_rep, "overall_verdict", None), "value", "UNKNOWN")
                    verification_notes.append(
                        f"[VERIFICATION_GATE] Audited {total_analyzed} atomic claim(s); "
                        f"verdict={verdict_str}; flagged {flagged_cnt} anomaly/contradiction(s); "
                        f"unverifiable={unverifiable_cnt}."
                    )
                    if false_cnt > 0:
                        fv_false = True
                        verification_penalty = min(0.75, 0.45 + 0.15 * false_cnt)
                    elif misleading_cnt > 0:
                        fv_misleading = True
                        verification_penalty = min(0.55, 0.30 + 0.10 * misleading_cnt)
                    elif unverifiable_cnt > 0 and verified_cnt == 0 and is_verification_claim_query:
                        fv_unverifiable = True
                        verification_penalty = 0.45
                    elif flagged_cnt == 0 and (verified_cnt > 0 or verdict_str in ("VERIFIED", "MOSTLY_ACCURATE")):
                        fv_verified = True
            except Exception as exc:
                logger.warning("Pre-synthesis verification gate error (non-blocking): %s", exc)

        # Run all registered lenses with evidence claims if supported
        # When live/non-fixture prompt text is provided without explicit claims/evidence, synthesize unified ClaimItem(s)
        # (target_lenses=[] so every analytical lens evaluates the live topic rather than empty baselines).
        if not fixture_mode and claims is None and evidence_items is None:
            _raw_prompt_txt = str(
                getattr(summit, "communique_text", "")
                or getattr(summit, "description", "")
                or ((getattr(summit, "metadata", None) or {}).get("raw_prompt", ""))
            ).strip()
            if len(_raw_prompt_txt) >= 12:
                try:
                    from ..ingestion.models import EvidenceItem, ClaimType
                    from ..ingestion.normalizer import IngestionNormalizer
                    _ev_auto = EvidenceItem(
                        evidence_id=f"PROMPT-{getattr(summit, 'summit_id', getattr(summit, 'event_id', 'AUTO'))}",
                        source_name="Primary User Prompt",
                        source_type="PRIMARY_USER_PROMPT",
                        timestamp=f"{getattr(summit, 'year', 2026)}-01-01",
                        raw_text=_raw_prompt_txt,
                        reliability_weight=0.80,
                        claim_type=ClaimType.GENERAL_INTEL,
                    )
                    _norm_claims = IngestionNormalizer.normalize_evidence_batch([_ev_auto])
                    for _nc in _norm_claims:
                        _nc.target_lenses = []
                    if _norm_claims:
                        claims = _norm_claims
                except Exception as exc:
                    logger.warning("Prompt claim normalization skipped: %s", exc)

        import inspect
        lens_evals = []
        all_lens_evals = []
        p_keys = (
            [p.lower().replace("lens", "").replace("_", "") for p in prioritized_lenses]
            if prioritized_lenses
            else []
        )
        for l in LENS_REGISTRY:
            l_name = l.__name__
            sig = inspect.signature(l.evaluate)
            call_kwargs = {}

            # Filter claims for this specific lens if target_lenses is populated
            if claims:
                targeted = [
                    c for c in claims
                    if hasattr(c, "target_lenses") and c.target_lenses and l_name in c.target_lenses
                ]
                claim_subset = targeted if targeted else claims
            else:
                claim_subset = None

            if "claims" in sig.parameters:
                call_kwargs["claims"] = claim_subset
            elif "evidence" in sig.parameters:
                call_kwargs["evidence"] = evidence_items or claim_subset

            if "flows" in sig.parameters and financial_flows:
                call_kwargs["flows"] = financial_flows
            if "observations" in sig.parameters and kinesic_observations:
                call_kwargs["observations"] = kinesic_observations
            if "fixture_mode" in sig.parameters:
                call_kwargs["fixture_mode"] = fixture_mode

            ev_res = l.evaluate(summit, **call_kwargs)
            all_lens_evals.append(ev_res)

            # Execution Gating: if prioritized_lenses specified, include only matching lenses in lens_evals
            if prioritized_lenses:
                l_key = l_name.lower().replace("lens", "").replace("_", "")
                if l_key not in p_keys and l_name not in prioritized_lenses:
                    continue
            lens_evals.append(ev_res)

        # Tier 1: Negative Space Diff (isolated from multilateral BRICS boilerplate during claim verification)
        if is_verification_claim_query and getattr(summit, "event_type", "SUMMIT") != "SUMMIT":
            negative_space_synopsis = [
                "Original Uncropped Visual Source & EXIF/Timestamp Metadata Omitted from Viral Claim",
                "Independent Multi-Angle & Official State Protocol Transcript Absent",
                "Causal Context Separation Required Before Assigning Bilateral Diplomatic Intent",
            ]
        else:
            _, _, negative_space_synopsis = NegativeSpaceDiffEngine.analyze_diff()
        if mode == TemporalMode.PROSPECTIVE_SCENARIO:
            negative_space_synopsis = [
                TemporalGuardrail.enforce_prospective_tagging(item, mode)
                for item in negative_space_synopsis
            ]

        # Tier 2: Country-by-Country Ledger
        target_countries = getattr(summit, "target_countries", getattr(summit, "member_countries", None))
        country_ledgers = cls.generate_country_ledgers(
            target_countries=target_countries,
            summit_name=getattr(summit, "summit_name", getattr(summit, "title", "")),
            fixture_mode=bool(fixture_mode and not is_verification_claim_query),
            claims=claims,
            financial_flows=financial_flows,
            is_verification_query=is_verification_claim_query,
            event_type=str(getattr(summit, "event_type", "SUMMIT")),
        )

        # Tier 3: Kinesics Forensics (never inject hardcoded Modi-Xi/Russia corridor fixtures on verification audits)
        kinesic_eval: Optional[Any] = None
        if kinesic_observations is None:
            if fixture_mode and not is_verification_claim_query:
                kinesic_eval = KinesicsLens.evaluate(summit)
                kinesic_observations = [
                    KinesicObservation(
                        actor_primary="India (PM)",
                        actor_secondary="China (President)",
                        setting="formal_photocall",
                        protocol_mandated=True,
                        handshake_torque_vector="neutral_vertical",
                        torso_angle_degrees=25.0,
                        residual_tension_score=0.65,
                        micro_expression_flag="neutral_resting",
                        notes="Firm protocol handshake. Controlled eye contact; absence of spontaneous shoulder lean or side-whispering."
                    ),
                    KinesicObservation(
                        actor_primary="India (PM)",
                        actor_secondary="Russia (President)",
                        setting="unscripted_corridor",
                        protocol_mandated=False,
                        handshake_torque_vector="proactive_forward",
                        torso_angle_degrees=5.0,
                        residual_tension_score=0.20,
                        micro_expression_flag="duchenne_smile",
                        notes="Warm bilateral physical rapport; unprompted embrace, synchronized walking pace, unprompted arm grasp."
                    )
                ]
            else:
                kinesic_observations = []

        # Tier 4: Hard Money & Petro-Logistics Audit
        cash_eval = CashFlowLens.evaluate(summit, flows=financial_flows, fixture_mode=fixture_mode)
        petro_eval = PetroLogisticsLens.evaluate(summit)
        geo_economist_eval = GeoEconomistLens.evaluate(summit, claims=claims)
        minerals_eval_entry = next((e for e in lens_evals if "critical mineral" in e.lens_name.lower()), None)
        minerals_dep = (
            minerals_eval_entry.hard_metrics.get("heavy_rare_earth_processing_dependency", 0.90) * 100.0
            if minerals_eval_entry
            else 85.0
        )
        hard_money_audit = {
            "total_nominal_announced_usd": cash_eval.hard_metrics.get("total_nominal_announced_usd", 0.0),
            "total_effective_capex_usd": cash_eval.hard_metrics.get("total_effective_capex_usd", 0.0),
            "aggregate_haircut_pct": cash_eval.hard_metrics.get("aggregate_haircut_percentage", 0.0),
            "bilateral_local_currency_clearing_share_pct": (
                38.5 if fixture_mode else round(float(cash_eval.hard_metrics.get("bilateral_local_currency_clearing_share_pct", 0.0) or 0.0), 2)
            ),
            "common_reserve_currency_status": "STRUCTURALLY IMPOSSIBLE (Mundell-Fleming Trilemma)",
            "physical_crude_re_routed_bpd": petro_eval.hard_metrics.get("physical_crude_diversion_bpd", 0.0),
            "shadow_tanker_fleet_pct": petro_eval.hard_metrics.get("shadow_tanker_dependence_pct", 0.0),
            "western_pi_maritime_insurance_chokepoint_pct": petro_eval.hard_metrics.get("western_pi_insurance_choke_pct", 0.0),
            "vostro_balance_trapped_usd_b": geo_economist_eval.hard_metrics.get("vostro_balance_trapped_usd_b", 42.0),
            "vostro_capital_recycling_velocity": geo_economist_eval.hard_metrics.get("vostro_capital_recycling_velocity", 0.38),
            "sovereign_debt_reinvestment_ratio": geo_economist_eval.hard_metrics.get("sovereign_debt_reinvestment_ratio", 0.65),
            "critical_minerals_import_dependency_pct": minerals_dep
        }

        # Tier 5: Civilizational & Geopolitical Synthesis
        event_type_val = str(getattr(summit, "event_type", "SUMMIT")).upper()
        geo_disambiguated = any(
            bool((getattr(l, "hard_metrics", None) or {}).get("geological_non_conflict_disambiguated"))
            for l in lens_evals
        )
        if geo_disambiguated:
            verification_notes.append(
                "[NATURAL_HAZARD_DISAMBIGUATION] GeopoliticalLens suppressed conflict attribution after detecting "
                "non-kinetic geological/biological phenomena (hematite/iron-oxide runoff or algal bloom)."
            )

        # Execute Analysis of Competing Hypotheses (ACH) before declaring strategic inner meaning
        from .competing_hypotheses import IncidentReasoningEngine
        incident_title = getattr(summit, "title", getattr(summit, "summit_name", "Strategic Event"))
        ach_report = IncidentReasoningEngine.evaluate_incident(
            incident_title=incident_title,
            claims=claims,
            context={
                "event_type": event_type_val,
                "verification_false": fv_false,
                "verification_misleading": fv_misleading,
                "verification_unverifiable": fv_unverifiable,
                "is_verification_claim_query": is_verification_claim_query,
                "geological_disambiguated": geo_disambiguated,
            }
        )
        if "BORDER_MILITARY" in event_type_val:
            civilizational_inner_meaning = {
                "civilizational_core": (
                    "The high-altitude Himalayan frontier represents the existential boundary interface between "
                    "two ancient civilization-states: Bharat and the Sinosphere. Sovereign territorial defense "
                    "(Kshtra Dharma) along strategic chokepoints defines the balance of power across Eurasia."
                ),
                "sanatan_dharmic_statecraft": (
                    "Operationalizes Kautilya's Raja Mandala where contiguous neighboring powers occupy a structural "
                    "adversarial posture (Ari Bhava). Sustainable peace demands internal military consolidation, "
                    "infrastructure saturation, and dynamic multi-alignment (Mitra Mandala) to deter asymmetric encirclement."
                ),
                "strategic_endgame": (
                    "Asian polycentric equilibrium cannot exist under unilateral tributary hegemony (Tianxia). "
                    "Mutual respect for sovereign frontiers and verified operational disengagement are non-negotiable "
                    "prerequisites for stable multi-polarity."
                )
            }
        elif "BORDER_SECURITY" in event_type_val:
            civilizational_inner_meaning = {
                "civilizational_core": (
                    "Maritime and terrestrial frontier corridors represent historical thresholds between distinct "
                    "demographic, cultural, and sovereign spaces. Sovereign border integrity and legal demography are "
                    "existential prerequisites for civilizational continuity and internal security."
                ),
                "sanatan_dharmic_statecraft": (
                    "In classical Arthashastra statecraft (Janapada Samrakshana), the preservation of the realm's "
                    "borders and demographic balance is the sovereign's paramount Rajdharma. Uncontrolled infiltration "
                    "weaponized as asymmetric hybrid warfare dissolves social cohesion and statutory legal authority."
                ),
                "strategic_endgame": (
                    "Modern sovereignty is measured by border enforcement depth, technological surveillance parity, "
                    "and the unyielding rejection of moral blackmail in territorial security management."
                )
            }
        elif "GEO_ECONOMIC" in event_type_val:
            civilizational_inner_meaning = {
                "civilizational_core": (
                    "Monetary architecture and balance-of-payments resilience constitute the definitive battleground "
                    "of 21st-century civilizational autonomy. Reliance on foreign fiat clearing mechanisms creates "
                    "existential vulnerability to unilateral extraterritorial financial coercion."
                ),
                "sanatan_dharmic_statecraft": (
                    "Artha (economic sovereignty) is the essential pillar sustaining Dharma and national security. "
                    "Constructing non-Western trade corridors, bilateral Vostro clearing, and sovereign physical gold "
                    "reserves operationalizes the state's fundamental duty of public welfare (Yogakshema)."
                ),
                "strategic_endgame": (
                    "The transition toward a polycentric financial architecture terminates unipolar currency weaponization, "
                    "permitting civilization-states to settle commerce in their own sovereign currencies."
                )
            }
        elif "HYBRID_WARFARE" in event_type_val:
            civilizational_inner_meaning = {
                "civilizational_core": (
                    "Modern conflict has evolved beyond conventional battlefields into asymmetric institutional domains: "
                    "multilateral regulatory lawfare (FATF), extraterritorial asset seizures, and narrative warfare aimed "
                    "at undermining sovereign legitimacy."
                ),
                "sanatan_dharmic_statecraft": (
                    "Kautilya's doctrine of Kuta Yuddha (asymmetric warfare) mandates that institutional traps must be countered "
                    "with multi-layered statutory defenses, alternative jurisdictional clearing houses, and reciprocal counter-measures."
                ),
                "strategic_endgame": (
                    "Civilization-states that build indigenous institutional resilience and technological self-reliance "
                    "(Atmanirbharta) secure permanent insulation against external judicial and regulatory coercion."
                )
            }
        elif "CIVILIZATIONAL_CRISIS" in event_type_val or "CRISIS" in event_type_val:
            civilizational_inner_meaning = {
                "civilizational_core": (
                    "Civilizational crisis threatens the foundational survival imperatives of the realm: "
                    "caloric supply continuity (Annaraksha), territorial defense depth (Kshtra Dharma), and sovereign spiritual/cultural "
                    "integrity. In existential confrontations, ceremonial protocol, multilateral declarations, and diplomatic decorum "
                    "dissolve before raw physical force, food security, and military endurance."
                ),
                "sanatan_dharmic_statecraft": (
                    "In classical Rajdharma (Apaddharma and Yogakshema), crisis statecraft demands uncompromising realism: "
                    "unfaltering protection of food reserves (Dhanya Kosha), strategic ammunition stockpiles (Ayudhadhyaksha / WWR), "
                    "and total deterrence posture against coercive encirclement. The sovereign's supreme duty is the preservation "
                    "of the civilizational realm and its people, superseding external appeasement or paper treaties."
                ),
                "strategic_endgame": (
                    "Enduring civilizational sovereignty is secured through physical ground-truth self-reliance: complete agricultural "
                    "and fertilizer security, indigenous defense industrial manufacturing (Atmanirbharta), and an unbreachable kinetic "
                    "and nuclear deterrence escalation ladder."
                )
            }
        else:
            _title_low = str(incident_title or "").lower()
            if fv_false or fv_unverifiable or fv_misleading:
                civilizational_inner_meaning = {
                    "civilizational_core": (
                        f"[EPISTEMIC VERIFICATION AUDIT — {incident_title}] Primary evidentiary triangulation classified "
                        "the queried assertion as uncorroborated or contradicted by Tier-1 records. Epistemic discipline "
                        "prohibits projecting grand geopolitical or civilizational doctrine onto unverified viral claims."
                    ),
                    "sanatan_dharmic_statecraft": (
                        "Pramana-Vijnana (Nyaya / Kautilya Sabda-Pramana) mandates verified Pratyaksha (direct empirical "
                        "record) and Apta-Vakya (authentic primary provenance) before statecraft action or attribution."
                    ),
                    "strategic_endgame": (
                        "Quarantine uncorroborated viral narratives pending authenticated primary-source video hashes, "
                        "official diplomatic protocol logs, and independent archival corroboration."
                    ),
                }
            elif "g20" in _title_low or "g-20" in _title_low:
                civilizational_inner_meaning = {
                    "civilizational_core": (
                        "The G20 is the premier systemic clearinghouse linking G7 capital-standard setters with BRICS+/Global "
                        "South demographic and industrial growth engines. Consensus reflects structured bargaining over MDB "
                        "reform, DPI rails, critical-mineral corridors (IMEC), and sovereign debt workouts."
                    ),
                    "sanatan_dharmic_statecraft": (
                        "For Bharat, G20 presidency continuity institutionalizes 'Vishwa-Bandhu' (bridge-power) statecraft: "
                        "anchoring the Global South (African Union inclusion, DPI public goods) while maintaining strategic "
                        "industrial and security interoperability with G7/Quad economies."
                    ),
                    "strategic_endgame": (
                        "G20 durability hinges not on lofty communique adjectives, but on bankable debt restructuring, "
                        "resilient cross-border payment rails, and diversified critical-mineral supply chains."
                    ),
                }
            elif any(b in _title_low for b in ("quad", "g7", "g-7", "sco", "asean", "bimstec")):
                civilizational_inner_meaning = {
                    "civilizational_core": (
                        f"[{incident_title}] Represents targeted minilateral coordination where convergent members trade "
                        "specialized security, maritime, or technology guarantees without ceding full sovereign policy autonomy."
                    ),
                    "sanatan_dharmic_statecraft": (
                        "Operationalizes Kautilya's Mitra-Mandala equilibrium: selective issue-based coalitions aligned to "
                        "preserve strategic room-for-maneuver (Swatantrata) across competing Eurasian and Indo-Pacific poles."
                    ),
                    "strategic_endgame": (
                        "Issue-specific minilaterals outlast broad ideological blocs wherever binding technological co-development "
                        "and maritime deterrence standards align member incentives."
                    ),
                }
            else:
                civilizational_inner_meaning = {
                    "civilizational_core": (
                        "BRICS is not an integrated alliance like NATO or a trade union like the EU; it is an "
                        "Anti-Cartel Sovereign Alignment. Its member civilization-states (Bharat, China, Russia, "
                        "Persia, Arab world) share no common domestic political ideology. They are united solely "
                        "by an existential determination to dismantle unilateral Western extraterritorial coercion."
                    ),
                    "sanatan_dharmic_statecraft": (
                        "For Bharat (India), participation is the master operationalization of Kautilya's Raja Mandala "
                        "and Rajdharma. By anchoring BRICS from within, India prevents China from establishing a "
                        "hegemonic 'Tianxia' tributary sphere across Eurasia, while simultaneously ensuring affordable energy "
                        "and food security (Yogakshema) for 1.4 billion citizens without entering into hostile confrontation with the West."
                    ),
                    "strategic_endgame": (
                        "The 21st century will not be American, nor will it be Chinese. It will be polycentric. "
                        "BRICS provides the diplomatic and transaction scaffolding for that polycentric transition, "
                        "even as its members fiercely compete within the architecture itself."
                    ),
                }

        # Epistemic Truth Guard: Condition Tier 5 Civilizational Synthesis on ACH Outcome
        if ach_report and ach_report.epistemic_warning:
            civilizational_inner_meaning["civilizational_core"] = (
                f"{ach_report.epistemic_warning}\n\n" + civilizational_inner_meaning.get("civilizational_core", "")
            )

        # Phase 362: Dharmik Statecraft Tri-Pillar Integration
        try:
            from .dharmik_statecraft import DharmikStatecraftPipeline, DharmikStatecraftDossier
            _d_pipe = DharmikStatecraftPipeline()
            _target_ent = target_countries[0] if (target_countries and len(target_countries) > 0) else "Multilateral Adversary / Dollar Hegemon"
            _d_meta = getattr(summit, "metadata", {}) or {}
            _nar_ctx = getattr(summit, "communique_text", getattr(summit, "description", ""))
            _nar_low = f"{incident_title} {_nar_ctx}".lower()
            _is_kinetic_context = (
                not geo_disambiguated
                and not is_verification_claim_query
                and (
                    "BORDER_MILITARY" in event_type_val
                    or "CRISIS" in event_type_val
                    or "WAR" in event_type_val
                    or any(k in _nar_low for k in ("war", "invasion", "missile", "strike", "kinetic", "hostile siege", "armed clash", "retaliat"))
                )
            )
            _suppressed_escalation = fv_unverifiable or fv_false or fv_misleading or (geo_disambiguated and not _is_kinetic_context)
            _default_exhausted = 0.05 if _suppressed_escalation else (0.85 if _is_kinetic_context else 0.15)
            _default_hostility = 0.05 if _suppressed_escalation else (0.80 if _is_kinetic_context else 0.15)
            _default_resolve = 0.20 if _suppressed_escalation else (0.85 if _is_kinetic_context else 0.45)
            _default_moha = 0.45 if _suppressed_escalation else (0.15 if _is_kinetic_context else 0.40)
            _d_dossier = DharmikStatecraftDossier(
                dossier_id=f"dh_{getattr(summit, 'summit_id', getattr(summit, 'event_id', 'event_001'))}",
                title=getattr(summit, "title", getattr(summit, "name", "Multilateral Summit")),
                target_nation_or_entity=_target_ent,
                narrative_context=_nar_ctx or "",
                swami_leadership_clarity=_d_meta.get("swami_leadership_clarity", 0.88),
                kosha_treasury_depth=_d_meta.get("kosha_treasury_depth", 0.85),
                danda_military_deterrence=_d_meta.get("danda_military_deterrence", 0.85),
                peace_initiatives_exhausted_ratio=_d_meta.get("peace_initiatives_exhausted_ratio", _default_exhausted),
                adversary_existential_hostility=_d_meta.get("adversary_existential_hostility", _default_hostility),
                dharmic_svadharma_resolve=_d_meta.get("dharmic_svadharma_resolve", _default_resolve),
                sentimental_hesitation_moha=_d_meta.get("sentimental_hesitation_moha", _default_moha),
            )
            _d_eval = _d_pipe.evaluate_scenario(_d_dossier)
            civilizational_inner_meaning["dharmik_operational_directive"] = _d_eval.operational_directive
            civilizational_inner_meaning["rajadharma_authorization_tier"] = _d_eval.rajadharma_authorization_tier
            civilizational_inner_meaning["optimal_sadgunya_policy"] = _d_eval.optimal_sadgunya_policy
        except Exception as exc:
            logger.warning("Dharmik Statecraft tri-pillar integration skipped: %s", exc)

        # Epistemic Arbitration Log
        arbitration_log = [
            f"[TEMPORAL_VALIDATION] Mode set to {mode.value.upper()}. {guidance}",
        ]
        if verification_notes:
            arbitration_log.extend(verification_notes)
        if learn_from_session or (getattr(summit, "metadata", {}) or {}).get("enable_autonomous_learning", False):
            try:
                from ..verification.learner import AutonomousLearner
                _lrn = AutonomousLearner()
                _learn_res = _lrn.learn_from_event(summit, auto_promote=False)
                _chat_msg = (getattr(summit, "metadata", None) or {}).get("chat_distill_text")
                if _chat_msg and isinstance(_chat_msg, str):
                    _lrn.learn_from_chat(_chat_msg, auto_promote=False)
                arbitration_log.append(
                    f"[AUTONOMOUS_LEARNER] Quarantined {_learn_res.get('quarantined_count', 0)} candidate claim(s) safely."
                )
            except Exception as exc:
                logger.warning("Autonomous learner quarantine hook skipped: %s", exc)
        if ach_report:
            arbitration_log.append(
                f"[ACH_ARBITRATION] Causal hypothesis '{ach_report.dominant_hypothesis_label}' selected with {ach_report.dominant_probability:.1%} probability."
            )
            if ach_report.is_epistemically_contested:
                arbitration_log.append("[ACH_CONTESTED] High epistemic ambiguity detected; alternative non-hostile causes probable.")

        if (fixture_mode or petro_eval.hard_metrics.get("grounded_energy_claims_verified")) and petro_eval.hard_metrics.get("physical_crude_diversion_bpd"):
            arbitration_log.append(f"[ARBITRATION_T1_OVER_T5] Petro-logistics physical tanker data (Tier 1) verified {petro_eval.hard_metrics.get('physical_crude_diversion_bpd')}; superseded communique rhetoric (Tier 5).")

        if cash_eval.primary_epistemic_tier == EpistemicTier.TIER_0_INSUFFICIENT_EVIDENCE:
            arbitration_log.append("[EVIDENCE_DEGRADED] Zero empirical financial flows verified. Tier 2 CapEx audit suppressed to TIER_0_INSUFFICIENT_EVIDENCE.")
        else:
            arbitration_log.append(f"[ARBITRATION_T2_OVER_T5] Cash Flow Haircut applied: Nominal ${hard_money_audit['total_nominal_announced_usd']/1e9:.1f}B discounted by {hard_money_audit['aggregate_haircut_pct']}% to ${hard_money_audit['total_effective_capex_usd']/1e9:.1f}B effective CapEx.")

        if kinesic_observations:
            if is_verification_claim_query:
                arbitration_log.append("[ARBITRATION_T3_OVER_T4] Primary physical/archival telemetry (Tiers 1-3) supersedes unverified viral visual framing (Tier 4).")
            else:
                arbitration_log.append("[ARBITRATION_T3_OVER_T4] India-China border military deployment (Tier 3) overrides staged photocall smiles (Tier 4): Categorized as 'TACTICAL_DE_ESCALATION_PERFORMANCE'.")
        else:
            arbitration_log.append("[EVIDENCE_DEGRADED] Zero empirical kinesic telemetry available. Tier 4 forensics suppressed to TIER_0_INSUFFICIENT_EVIDENCE.")

        lens_eval_map = {l.lens_name: l for l in all_lens_evals}
        food_eval = lens_eval_map.get(FoodSecurityLens.LENS_NAME) or lens_eval_map.get("Food Security, Fertilizer Geopolitics & Caloric Sovereignty")
        military_eval = lens_eval_map.get(MilitaryReadinessLens.LENS_NAME) or lens_eval_map.get("Military Readiness, ORBAT & Escalation Dominance")
        minerals_eval = lens_eval_map.get(CriticalMineralsLens.LENS_NAME) or lens_eval_map.get("Critical Minerals & Refining Monopolies")
        demo_eval = lens_eval_map.get(DemographicInfiltrationLens.LENS_NAME) or lens_eval_map.get("Demographic Infiltration & Migration Corridors")
        lawfare_eval = lens_eval_map.get(InstitutionalLawfareLens.LENS_NAME) or lens_eval_map.get("Institutional Lawfare & Multilateral Traps")
        timeline_eval = lens_eval_map.get(IndiaTimelineLens.LENS_NAME) or lens_eval_map.get("India's Strategic Timelines & Post-1947 Boundary Trajectories")
        subsea_eval = lens_eval_map.get(SubseaCablesLens.LENS_NAME) or lens_eval_map.get("Subsea Cables & Hydro-Spatial Sovereignty")
        astro_eval = lens_eval_map.get(AstroPoliticsLens.LENS_NAME) or lens_eval_map.get("Astro-Politics, Orbital Sovereignty & Space Defense")
        deep_tech_eval = lens_eval_map.get(DeepTechLens.LENS_NAME) or lens_eval_map.get("Deep-Tech & Quantitative Modeling")
        civ_eval = lens_eval_map.get(CivilizationalLens.LENS_NAME) or lens_eval_map.get("Civilizational Statecraft (Sanatan / Comparative)")
        history_eval = lens_eval_map.get(HistoryLens.LENS_NAME) or lens_eval_map.get("World & Indian Diplomatic History")
        digital_eval = lens_eval_map.get(DigitalSovereigntyLens.LENS_NAME) or lens_eval_map.get("Digital Sovereignty & Compute Infrastructure") or lens_eval_map.get("Digital Sovereignty, Compute & Telecommunications Stack Lens")
        propaganda_eval = lens_eval_map.get(PropagandaLens.LENS_NAME) or lens_eval_map.get("State Propaganda & Disinformation Forensics") or lens_eval_map.get("State Propaganda & Strategic Narrative Deconstruction")
        geo_eval = lens_eval_map.get(GeopoliticalLens.LENS_NAME) or lens_eval_map.get("Geopolitical & Chokepoint Forensics") or lens_eval_map.get("Geopolitical Balance & Strategic Hedging")
        hybrid_eval = lens_eval_map.get(HybridCovertLens.LENS_NAME) or lens_eval_map.get("Hybrid & Covert Warfare Operations") or lens_eval_map.get("Hybrid Warfare & Asymmetric Leverage")
        bureaucratic_eval = lens_eval_map.get(BureaucraticInertiaLens.LENS_NAME) or lens_eval_map.get("Deep-State & Bureaucratic Continuity")
        geo_economist_eval = lens_eval_map.get(GeoEconomistLens.LENS_NAME) or lens_eval_map.get("Geo-Economic Realism & Monetary Architecture") or lens_eval_map.get("Geo-Economic Leverage & Industrial Moats")
        kinesic_eval = (
            kinesic_eval or
            lens_eval_map.get(KinesicsLens.LENS_NAME) or
            lens_eval_map.get("Diplomatic Kinesics & Proxemic Forensics") or
            lens_eval_map.get("Kinesics & Diplomatic Body Language Forensics") or
            lens_eval_map.get("Kinesics, Posture & Non-Verbal Strategic Signaling")
        )

        # Phase 434: Dynamic Predictive Iconography & Semiotic Deconstruction Score
        from .semiotics import PredictiveIconographyAndSemioticDeconstructionEngine
        _sem_prop_inf = float(propaganda_eval.hard_metrics.get("propaganda_score", 0.25)) if propaganda_eval else 0.25
        _sem_omiss = float(propaganda_eval.hard_metrics.get("speech_omission_and_negative_space_score", 0.50)) if propaganda_eval else 0.50
        _sem_chrom = float(kinesic_eval.hard_metrics.get("sartorial_congruence_score", 0.77)) if kinesic_eval else 0.65
        _sem_choke = float(petro_eval.hard_metrics.get("hormuz_energy_escalation_score", 0.50)) if petro_eval else 0.50
        _sem_res = PredictiveIconographyAndSemioticDeconstructionEngine().evaluate_semiotics(
            spatial_hierarchy=min(1.0, max(0.0, 0.75)),
            chromatic_dominance=min(1.0, max(0.0, _sem_chrom)),
            iconic_density=0.70,
            negative_space_omission=min(1.0, max(0.0, _sem_omiss)),
            propaganda_inflation=min(2.0, max(0.0, _sem_prop_inf * 0.20)),
            chokepoint_interdiction=min(1.0, max(0.0, _sem_choke)),
        )
        _predictive_semiotic_score = _sem_res["predictive_semiotic_deconstruction_score"]

        strategic_resilience_matrix = {
            "food_caloric_sovereignty_index": food_eval.hard_metrics.get("caloric_sovereignty_index", 0.81) if food_eval else 0.81,
            "strategic_grain_buffer_ratio": food_eval.hard_metrics.get("strategic_grain_buffer_ratio", 1.82) if food_eval else 1.82,
            "potash_mop_dependency_pct": food_eval.hard_metrics.get("mop_potash_import_dependency_pct", 100.0) if food_eval else 100.0,
            "two_front_deterrence_posture": military_eval.hard_metrics.get("two_front_deterrence_posture_score", 0.78) if military_eval else 0.78,
            "wwr_ammunition_reserve_days": military_eval.hard_metrics.get("wwr_ammunition_reserve_days", 21.5) if military_eval else 21.5,
            "iads_air_defense_coverage": military_eval.hard_metrics.get("iads_air_defense_coverage_index", 0.84) if military_eval else 0.84,
            "hree_refining_monopoly_pct": minerals_eval.hard_metrics.get("hree_refining_concentration_pct", 82.5) if minerals_eval else 82.5,
            "critical_minerals_sovereignty_index": minerals_eval.hard_metrics.get("material_sovereignty_index", 0.48) if minerals_eval else 0.48,
            "demographic_border_vulnerability": demo_eval.hard_metrics.get("border_transit_vulnerability_score", 0.72) if demo_eval else 0.72,
            "institutional_lawfare_ofac_risk": lawfare_eval.hard_metrics.get("ofac_secondary_sanctions_risk_score", 0.65) if lawfare_eval else 0.65,
            "strategic_frontier_timeline_score": timeline_eval.alignment_score if timeline_eval else 0.60,
            "subsea_bandwidth_dependency_pct": subsea_eval.hard_metrics.get("subsea_bandwidth_dependency_pct", 98.5) if subsea_eval else 98.5,
            "hydro_spatial_sovereignty_score": subsea_eval.hard_metrics.get("hydro_spatial_sovereignty_score", 0.68) if subsea_eval else 0.68,
            "satcom_sovereignty_coverage_pct": astro_eval.hard_metrics.get("satcom_sovereignty_coverage_pct", 84.0) if astro_eval else 84.0,
            "orbital_sovereignty_index": astro_eval.hard_metrics.get("orbital_sovereignty_index", 0.79) if astro_eval else 0.79,
            "sugarcane_water_inequality_ratio": food_eval.hard_metrics.get("sugarcane_water_inequality_ratio") if food_eval and "sugarcane_water_inequality_ratio" in food_eval.hard_metrics else (food_eval.hard_metrics.get("soil_nutrient_chokepoint_vulnerability", 0.0) if food_eval else 0.0),
            "manufactured_drought_vulnerability_score": food_eval.hard_metrics.get("manufactured_drought_vulnerability_score") if food_eval and "manufactured_drought_vulnerability_score" in food_eval.hard_metrics else (food_eval.hard_metrics.get("hydro_weaponization_resilience", 0.0) if food_eval else 0.0),
            "community_watershed_multiplier": food_eval.hard_metrics.get("community_watershed_multiplier") if food_eval and "community_watershed_multiplier" in food_eval.hard_metrics else (food_eval.hard_metrics.get("riparian_resilience_score", 0.0) if food_eval else 0.0),
            "cultural_grayzone_vulnerability_index": civ_eval.hard_metrics.get("cultural_grayzone_vulnerability_index", 0.15) if civ_eval else 0.15,
            "quantum_superposition_status": deep_tech_eval.hard_metrics.get("quantum_superposition_status") if deep_tech_eval and "quantum_superposition_status" in deep_tech_eval.hard_metrics else (deep_tech_eval.hard_metrics.get("quantum_entangled_spacetime_score", 0.0) if deep_tech_eval else 0.0),
            "pqc_vulnerability_score": deep_tech_eval.hard_metrics.get("pqc_vulnerability_score") if deep_tech_eval and "pqc_vulnerability_score" in deep_tech_eval.hard_metrics else (deep_tech_eval.hard_metrics.get("defense_scada_and_firmware_tamper_score", 0.0) if deep_tech_eval else 0.0),
            "judicial_subversion_score": lawfare_eval.hard_metrics.get("judicial_subversion_score") if lawfare_eval and "judicial_subversion_score" in lawfare_eval.hard_metrics else None,
            "tech_sovereignty_score": digital_eval.hard_metrics.get("tech_sovereignty_score") if digital_eval and "tech_sovereignty_score" in digital_eval.hard_metrics else None,
            "urban_insurrection_risk_score": civ_eval.hard_metrics.get("urban_insurrection_risk_score") if civ_eval and "urban_insurrection_risk_score" in civ_eval.hard_metrics else None,
            "telecom_pipes_risk_score": digital_eval.hard_metrics.get("telecom_pipes_risk_score") if digital_eval and "telecom_pipes_risk_score" in digital_eval.hard_metrics else None,
            "protocol_layer_sovereignty_score": digital_eval.hard_metrics.get("protocol_layer_sovereignty_score") if digital_eval and "protocol_layer_sovereignty_score" in digital_eval.hard_metrics else None,
            "coercion_premium_score": lawfare_eval.hard_metrics.get("coercion_premium_score") if lawfare_eval and "coercion_premium_score" in lawfare_eval.hard_metrics else None,
            "daily_economic_friction_inr_cr": lawfare_eval.hard_metrics.get("daily_economic_friction_inr_cr") if lawfare_eval and "daily_economic_friction_inr_cr" in lawfare_eval.hard_metrics else None,
            "crowd_cascade_probability": lawfare_eval.hard_metrics.get("crowd_cascade_probability") if lawfare_eval and "crowd_cascade_probability" in lawfare_eval.hard_metrics else None,
            "state_inaction_score": lawfare_eval.hard_metrics.get("state_inaction_score") if lawfare_eval and "state_inaction_score" in lawfare_eval.hard_metrics else None,
            "astroturfing_probability": digital_eval.hard_metrics.get("astroturfing_probability") if digital_eval and "astroturfing_probability" in digital_eval.hard_metrics else None,
            "basing_interdiction_index": military_eval.hard_metrics.get("basing_interdiction_index") if military_eval and "basing_interdiction_index" in military_eval.hard_metrics else (military_eval.hard_metrics.get("military_chinese_hydrographic_threat_index", 0.0) if military_eval else 0.0),
            "civilizational_vulnerability_index": civ_eval.hard_metrics.get("civilizational_vulnerability_index") if civ_eval and "civilizational_vulnerability_index" in civ_eval.hard_metrics else None,
            "oligarch_subordination_factor": lawfare_eval.hard_metrics.get("oligarch_subordination_factor") if lawfare_eval and "oligarch_subordination_factor" in lawfare_eval.hard_metrics else None,
            "sanctions_firewall_score": geo_economist_eval.hard_metrics.get("sanctions_firewall_score") if geo_economist_eval and "sanctions_firewall_score" in geo_economist_eval.hard_metrics else None,
            # Phase 206–209: New Sieve Indicators
            "cable_vulnerability_index": subsea_eval.hard_metrics.get("cable_vulnerability_index") if subsea_eval and "cable_vulnerability_index" in subsea_eval.hard_metrics else None,
            "refining_concentration_risk": minerals_eval.hard_metrics.get("refining_concentration_risk") if minerals_eval and "refining_concentration_risk" in minerals_eval.hard_metrics else None,
            "strategic_equilibrium_ratio": geo_economist_eval.hard_metrics.get("strategic_equilibrium_ratio") if geo_economist_eval and "strategic_equilibrium_ratio" in geo_economist_eval.hard_metrics else None,
            "cultural_grayzone_hijack_probability": civ_eval.hard_metrics.get("cultural_grayzone_hijack_probability") if civ_eval and "cultural_grayzone_hijack_probability" in civ_eval.hard_metrics else None,
            # Phase 221–224: Dynamic Supply Chain, Media Lawfare, FUD Deflation & Tech Moat Sieves
            "supply_chain_capture_potential": geo_economist_eval.hard_metrics.get("supply_chain_capture_potential") if geo_economist_eval and "supply_chain_capture_potential" in geo_economist_eval.hard_metrics else None,
            "captured_order_value_usd_b": geo_economist_eval.hard_metrics.get("captured_order_value_usd_b") if geo_economist_eval and "captured_order_value_usd_b" in geo_economist_eval.hard_metrics else None,
            "media_lawfare_vulnerability": lawfare_eval.hard_metrics.get("media_lawfare_vulnerability") if lawfare_eval and "media_lawfare_vulnerability" in lawfare_eval.hard_metrics else None,
            "commercial_fud_probability": propaganda_eval.hard_metrics.get("commercial_fud_probability") if propaganda_eval and "commercial_fud_probability" in propaganda_eval.hard_metrics else None,
            "debiased_structural_threat": propaganda_eval.hard_metrics.get("debiased_structural_threat") if propaganda_eval and "debiased_structural_threat" in propaganda_eval.hard_metrics else None,
            "indigenous_tech_moat_score": digital_eval.hard_metrics.get("indigenous_tech_moat_score") if digital_eval and "indigenous_tech_moat_score" in digital_eval.hard_metrics else None,
            # Phase 228-238: Deep-Tech, Covert Statecraft, Metallurgy & Astro-Political Sieves
            "street_lawfare_score": lawfare_eval.hard_metrics.get("street_lawfare_score") if lawfare_eval and "street_lawfare_score" in lawfare_eval.hard_metrics else None,
            "capital_magnetism_score": geo_economist_eval.hard_metrics.get("capital_magnetism_score") if geo_economist_eval and "capital_magnetism_score" in geo_economist_eval.hard_metrics else None,
            "high_altitude_defense_score": military_eval.hard_metrics.get("high_altitude_defense_score") if military_eval and "high_altitude_defense_score" in military_eval.hard_metrics else None,
            "tripartite_coherence_score": geo_eval.hard_metrics.get("tripartite_coherence_score") if geo_eval and "tripartite_coherence_score" in geo_eval.hard_metrics else None,
            "demographic_sovereignty_score": demo_eval.hard_metrics.get("demographic_sovereignty_score") if demo_eval and "demographic_sovereignty_score" in demo_eval.hard_metrics else None,
            "metallurgy_autonomy_score": digital_eval.hard_metrics.get("metallurgy_autonomy_score") if digital_eval and "metallurgy_autonomy_score" in digital_eval.hard_metrics else None,
            "nuclear_ambiguity_score": hybrid_eval.hard_metrics.get("nuclear_ambiguity_score") if hybrid_eval and "nuclear_ambiguity_score" in hybrid_eval.hard_metrics else None,
            "resource_curse_vulnerability": geo_economist_eval.hard_metrics.get("resource_curse_vulnerability") if geo_economist_eval and "resource_curse_vulnerability" in geo_economist_eval.hard_metrics else None,
            "cognitive_sovereignty_score": propaganda_eval.hard_metrics.get("cognitive_sovereignty_score") if propaganda_eval and "cognitive_sovereignty_score" in propaganda_eval.hard_metrics else None,
            "astro_sovereignty_score": astro_eval.hard_metrics.get("astro_sovereignty_score") if astro_eval and "astro_sovereignty_score" in astro_eval.hard_metrics else None,
            "riparian_resilience_score": food_eval.hard_metrics.get("riparian_resilience_score") if food_eval and "riparian_resilience_score" in food_eval.hard_metrics else None,
            # Phase 240-246: Lawfare Asymmetry, Covert Fissile Espionage, Sovereign Longevity, Halo Smuggling, Hostage Coercion & Debt Contagion
            "veto_entrapment_risk": lawfare_eval.hard_metrics.get("veto_entrapment_risk") if lawfare_eval and "veto_entrapment_risk" in lawfare_eval.hard_metrics else None,
            "fissile_chokepoint_vulnerability": hybrid_eval.hard_metrics.get("fissile_chokepoint_vulnerability") if hybrid_eval and "fissile_chokepoint_vulnerability" in hybrid_eval.hard_metrics else None,
            "sovereign_longevity_score": deep_tech_eval.hard_metrics.get("sovereign_longevity_score") if deep_tech_eval and "sovereign_longevity_score" in deep_tech_eval.hard_metrics else None,
            "epistemic_smuggling_risk": propaganda_eval.hard_metrics.get("epistemic_smuggling_risk") if propaganda_eval and "epistemic_smuggling_risk" in propaganda_eval.hard_metrics else None,
            "hostage_coercion_leverage": hybrid_eval.hard_metrics.get("hostage_coercion_leverage") if hybrid_eval and "hostage_coercion_leverage" in hybrid_eval.hard_metrics else None,
            "sovereign_default_contagion_risk": geo_economist_eval.hard_metrics.get("sovereign_default_contagion_risk") if geo_economist_eval and "sovereign_default_contagion_risk" in geo_economist_eval.hard_metrics else None,
            # Phase 247-248: Digital Enclosure Trap & Kinetic Diversionary Escalation
            "digital_enclosure_trap_score": cash_eval.hard_metrics.get("digital_enclosure_trap_score") if cash_eval and "digital_enclosure_trap_score" in cash_eval.hard_metrics else None,
            "diversionary_escalation_risk": military_eval.hard_metrics.get("diversionary_escalation_risk") if military_eval and "diversionary_escalation_risk" in military_eval.hard_metrics else None,
            # Phases 253-259: Cultural Grayzone, Insurgency Blowback, Abyssal Seabed, Trophic Cascade, Cognitive Enclosure, Bullion Arbitrage & Archaeo-Chronology
            "cultural_grayzone_risk": civ_eval.hard_metrics.get("cultural_grayzone_risk") if civ_eval and "cultural_grayzone_risk" in civ_eval.hard_metrics else None,
            "partisan_blowback_risk": history_eval.hard_metrics.get("partisan_blowback_risk") if history_eval and "partisan_blowback_risk" in history_eval.hard_metrics else None,
            "abyssal_sovereignty_score": subsea_eval.hard_metrics.get("abyssal_sovereignty_score") if subsea_eval and "abyssal_sovereignty_score" in subsea_eval.hard_metrics else None,
            "trophic_cascade_risk": food_eval.hard_metrics.get("trophic_cascade_risk") if food_eval and "trophic_cascade_risk" in food_eval.hard_metrics else None,
            "cognitive_enclosure_risk": deep_tech_eval.hard_metrics.get("cognitive_enclosure_risk") if deep_tech_eval and "cognitive_enclosure_risk" in deep_tech_eval.hard_metrics else None,
            "bullion_dislocation_risk": cash_eval.hard_metrics.get("bullion_dislocation_risk") if cash_eval and "bullion_dislocation_risk" in cash_eval.hard_metrics else None,
            "chronological_validity_score": history_eval.hard_metrics.get("chronological_validity_score") if history_eval and "chronological_validity_score" in history_eval.hard_metrics else None,
            # Phases 260-267: PNT Sovereignty, AI Capture, Sub-Conventional Proxy, Textual Triangulation, Media Capture, Hydro Weaponization, Antiquity Restitution & Diaspora Sanctuary
            "pnt_sovereignty_score": military_eval.hard_metrics.get("pnt_sovereignty_score") if military_eval and "pnt_sovereignty_score" in military_eval.hard_metrics else None,
            "ai_regulatory_moat_risk": deep_tech_eval.hard_metrics.get("ai_regulatory_moat_risk") if deep_tech_eval and "ai_regulatory_moat_risk" in deep_tech_eval.hard_metrics else None,
            "asymmetric_attrition_threat": hybrid_eval.hard_metrics.get("asymmetric_attrition_threat") if hybrid_eval and "asymmetric_attrition_threat" in hybrid_eval.hard_metrics else None,
            "textual_fidelity_score": civ_eval.hard_metrics.get("textual_fidelity_score") if civ_eval and "textual_fidelity_score" in civ_eval.hard_metrics else None,
            "cognitive_subversion_risk": propaganda_eval.hard_metrics.get("cognitive_subversion_risk") if propaganda_eval and "cognitive_subversion_risk" in propaganda_eval.hard_metrics else None,
            "hydro_weaponization_resilience": food_eval.hard_metrics.get("hydro_weaponization_resilience") if food_eval and "hydro_weaponization_resilience" in food_eval.hard_metrics else None,
            "sacred_heritage_restitution_score": civ_eval.hard_metrics.get("sacred_heritage_restitution_score") if civ_eval and "sacred_heritage_restitution_score" in civ_eval.hard_metrics else None,
            "transnational_extremism_threat_score": geo_eval.hard_metrics.get("transnational_extremism_threat_score") if geo_eval and "transnational_extremism_threat_score" in geo_eval.hard_metrics else None,
            # Phases 268-273: Bullion Sovereignty, Chokepoint Hydrocarbon, Cognitive Cortical Resilience, Nuclear Fuel Autonomy, Sovereign BOP Shield, Sub-Regional Electoral Polarization
            "bullion_sovereignty_score": cash_eval.hard_metrics.get("bullion_sovereignty_score") if cash_eval and "bullion_sovereignty_score" in cash_eval.hard_metrics else None,
            "hydrocarbon_chokepoint_vulnerability_score": petro_eval.hard_metrics.get("hydrocarbon_chokepoint_vulnerability_score") if petro_eval and "hydrocarbon_chokepoint_vulnerability_score" in petro_eval.hard_metrics else None,
            "nuclear_fuel_cycle_autonomy_score": deep_tech_eval.hard_metrics.get("nuclear_fuel_cycle_autonomy_score") if deep_tech_eval and "nuclear_fuel_cycle_autonomy_score" in deep_tech_eval.hard_metrics else None,
            "sovereign_bop_shield_score": cash_eval.hard_metrics.get("sovereign_bop_shield_score") if cash_eval and "sovereign_bop_shield_score" in cash_eval.hard_metrics else None,
            "electoral_governance_stability_score": lawfare_eval.hard_metrics.get("electoral_governance_stability_score") if lawfare_eval and "electoral_governance_stability_score" in lawfare_eval.hard_metrics else None,
            # Phases 274-282: Refinery Sabotage, HNWI Capital, Gold Repatriation, Multi-Agent Consensus, Paleogenomics, Epistemic Triangulation, Soil Resilience, Dharmic Soft Power, Sectoral Rotation
            "refinery_sabotage_risk_score": petro_eval.hard_metrics.get("refinery_sabotage_risk_score") if petro_eval and "refinery_sabotage_risk_score" in petro_eval.hard_metrics else None,
            "capital_flight_risk_score": cash_eval.hard_metrics.get("capital_flight_risk_score") if cash_eval and "capital_flight_risk_score" in cash_eval.hard_metrics else None,
            "reserve_immunity_score": cash_eval.hard_metrics.get("reserve_immunity_score") if cash_eval and "reserve_immunity_score" in cash_eval.hard_metrics else None,
            "multi_agent_consensus_score": deep_tech_eval.hard_metrics.get("multi_agent_consensus_score") if deep_tech_eval and "multi_agent_consensus_score" in deep_tech_eval.hard_metrics else None,
            "paleogenomic_continuity_score": civ_eval.hard_metrics.get("paleogenomic_continuity_score") if civ_eval and "paleogenomic_continuity_score" in civ_eval.hard_metrics else None,
            "epistemic_triangulation_score": history_eval.hard_metrics.get("epistemic_triangulation_score") if history_eval and "epistemic_triangulation_score" in history_eval.hard_metrics else None,
            "soil_resilience_score": food_eval.hard_metrics.get("soil_resilience_score") if food_eval and "soil_resilience_score" in food_eval.hard_metrics else None,
            "dharmic_sovereignty_score": civ_eval.hard_metrics.get("dharmic_sovereignty_score") if civ_eval and "dharmic_sovereignty_score" in civ_eval.hard_metrics else None,
            "sectoral_rotation_score": geo_economist_eval.hard_metrics.get("sectoral_rotation_score") if geo_economist_eval and "sectoral_rotation_score" in geo_economist_eval.hard_metrics else None,
            # Phases 283-294: Island Net Security, Programmable CBDC, Inter-Agency Counter-Subversion, Banking CRAR, Sub-National Bureaucracy, GaN Radar, High-Altitude Airlift, BigTech Algorithmic Sovereignty, Sacred Economy, ODI Asset Capture, Archaeo-Astronomy, Black Projects
            "maritime_net_security_score": geo_eval.hard_metrics.get("maritime_net_security_score") if geo_eval and "maritime_net_security_score" in geo_eval.hard_metrics else None,
            "monetary_autonomy_score": digital_eval.hard_metrics.get("monetary_autonomy_score") if digital_eval and "monetary_autonomy_score" in digital_eval.hard_metrics else None,
            "counter_subversion_score": hybrid_eval.hard_metrics.get("counter_subversion_score") if hybrid_eval and "counter_subversion_score" in hybrid_eval.hard_metrics else None,
            "banking_fortress_score": cash_eval.hard_metrics.get("banking_fortress_score") if cash_eval and "banking_fortress_score" in cash_eval.hard_metrics else None,
            "administrative_velocity_score": bureaucratic_eval.hard_metrics.get("administrative_velocity_score") if bureaucratic_eval and "administrative_velocity_score" in bureaucratic_eval.hard_metrics else None,
            "gan_radar_sovereignty_score": deep_tech_eval.hard_metrics.get("gan_radar_sovereignty_score") if deep_tech_eval and "gan_radar_sovereignty_score" in deep_tech_eval.hard_metrics else None,
            "high_altitude_logistics_score": military_eval.hard_metrics.get("high_altitude_logistics_score") if military_eval and "high_altitude_logistics_score" in military_eval.hard_metrics else None,
            "algorithmic_sovereignty_score": digital_eval.hard_metrics.get("algorithmic_sovereignty_score") if digital_eval and "algorithmic_sovereignty_score" in digital_eval.hard_metrics else None,
            "sacred_economy_multiplier_score": civ_eval.hard_metrics.get("sacred_economy_multiplier_score") if civ_eval and "sacred_economy_multiplier_score" in civ_eval.hard_metrics else None,
            "asset_capture_score": geo_economist_eval.hard_metrics.get("asset_capture_score") if geo_economist_eval and "asset_capture_score" in geo_economist_eval.hard_metrics else None,
            "archaeo_astronomical_dating_score": history_eval.hard_metrics.get("archaeo_astronomical_dating_score") if history_eval and "archaeo_astronomical_dating_score" in history_eval.hard_metrics else None,
            "black_project_resilience_score": hybrid_eval.hard_metrics.get("black_project_resilience_score") if hybrid_eval and "black_project_resilience_score" in hybrid_eval.hard_metrics else None,
            # Phases 295-300: Trans-Himalayan Hydrology, Predatory Dumping, Epistemic Apaurusheya, Sacred Heritage, Narrative Inversion, Malacca Deterrence
            "hydro_deterrence_score": geo_eval.hard_metrics.get("hydro_deterrence_score") if geo_eval and "hydro_deterrence_score" in geo_eval.hard_metrics else None,
            "industrial_resilience_score": geo_economist_eval.hard_metrics.get("industrial_resilience_score") if geo_economist_eval and "industrial_resilience_score" in geo_economist_eval.hard_metrics else None,
            "epistemic_sovereignty_score": civ_eval.hard_metrics.get("epistemic_sovereignty_score") if civ_eval and "epistemic_sovereignty_score" in civ_eval.hard_metrics else None,
            "heritage_defense_score": lawfare_eval.hard_metrics.get("heritage_defense_score") if lawfare_eval and "heritage_defense_score" in lawfare_eval.hard_metrics else None,
            "narrative_immunity_score": propaganda_eval.hard_metrics.get("narrative_immunity_score") if propaganda_eval and "narrative_immunity_score" in propaganda_eval.hard_metrics else None,
            "maritime_chokepoint_deterrence_score": military_eval.hard_metrics.get("maritime_chokepoint_deterrence_score") if military_eval and "maritime_chokepoint_deterrence_score" in military_eval.hard_metrics else None,
            # Phases 301-307: Ritual Sovereignty, Dharmic Constitutionalism, Historical Sandarshan, Epic Fidelity, Theological Realism, Spiritual Integration, Dietary Plurality
            "ritual_sovereignty_score": lawfare_eval.hard_metrics.get("ritual_sovereignty_score") if lawfare_eval and "ritual_sovereignty_score" in lawfare_eval.hard_metrics else None,
            "dharmic_constitutionalism_score": lawfare_eval.hard_metrics.get("dharmic_constitutionalism_score") if lawfare_eval and "dharmic_constitutionalism_score" in lawfare_eval.hard_metrics else None,
            "historical_sandarshan_score": history_eval.hard_metrics.get("historical_sandarshan_score") if history_eval and "historical_sandarshan_score" in history_eval.hard_metrics else None,
            "canonical_fidelity_score": propaganda_eval.hard_metrics.get("canonical_fidelity_score") if propaganda_eval and "canonical_fidelity_score" in propaganda_eval.hard_metrics else None,
            "theological_realism_score": demo_eval.hard_metrics.get("theological_realism_score") if demo_eval and "theological_realism_score" in demo_eval.hard_metrics else None,
            "spiritual_integration_score": civ_eval.hard_metrics.get("spiritual_integration_score") if civ_eval and "spiritual_integration_score" in civ_eval.hard_metrics else None,
            "dietary_plurality_score": civ_eval.hard_metrics.get("dietary_plurality_score") if civ_eval and "dietary_plurality_score" in civ_eval.hard_metrics else None,
            # Phase 308: Quantum Decision Theory (QDT) & Dynamic Epistemic Gating
            # Phase angle responds to alignment divergence between Civilizational and Geopolitical amplitudes:
            # parallel coherence preserves 45 deg baseline; strong cross-domain conflict induces interference damping.
            "quantum_interference_index": round(
                min(1.0, max(0.0, 2.0 * math.sqrt(
                    max(0.01, (civ_eval.alignment_score + 1.0) / 2.0 if civ_eval else 0.5) *
                    max(0.01, (geo_eval.alignment_score + 1.0) / 2.0 if geo_eval else 0.5)
                ) * math.cos(math.radians(45.0 + 90.0 * abs(
                    max(0.01, (civ_eval.alignment_score + 1.0) / 2.0 if civ_eval else 0.5) -
                    max(0.01, (geo_eval.alignment_score + 1.0) / 2.0 if geo_eval else 0.5)
                ))))),
                4
            ),
            "dynamic_epistemic_gating_active": bool(prioritized_lenses and len(prioritized_lenses) > 0),
            # Phases 309-317: Sovereign Historiographical, Military & Geo-Economic Sieves
            "archival_fidelity_score": history_eval.hard_metrics.get("archival_fidelity_score") if history_eval and "archival_fidelity_score" in history_eval.hard_metrics else None,
            "academic_gatekeeping_score": propaganda_eval.hard_metrics.get("academic_gatekeeping_score") if propaganda_eval and "academic_gatekeeping_score" in propaganda_eval.hard_metrics else None,
            "succession_continuity_score": geo_economist_eval.hard_metrics.get("succession_continuity_score") if geo_economist_eval and "succession_continuity_score" in geo_economist_eval.hard_metrics else None,
            "linguistic_sprachbund_score": civ_eval.hard_metrics.get("linguistic_sprachbund_score") if civ_eval and "linguistic_sprachbund_score" in civ_eval.hard_metrics else None,
            "indigenous_stem_score": deep_tech_eval.hard_metrics.get("indigenous_stem_score") if deep_tech_eval and "indigenous_stem_score" in deep_tech_eval.hard_metrics else None,
            "subaltern_memory_score": history_eval.hard_metrics.get("subaltern_memory_score") if history_eval and "subaltern_memory_score" in history_eval.hard_metrics else None,
            "industrial_attrition_score": military_eval.hard_metrics.get("industrial_attrition_score") if military_eval and "industrial_attrition_score" in military_eval.hard_metrics else None,
            "imperial_debt_overreach_score": cash_eval.hard_metrics.get("imperial_debt_overreach_score") if cash_eval and "imperial_debt_overreach_score" in cash_eval.hard_metrics else None,
            "colonial_drain_score": history_eval.hard_metrics.get("colonial_drain_score") if history_eval and "colonial_drain_score" in history_eval.hard_metrics else None,
            # Phases 318-337: Forensic Epistemic & Multi-Domain Sieves
            "basel_gold_allocation_score": cash_eval.hard_metrics.get("basel_gold_allocation_score") if cash_eval and "basel_gold_allocation_score" in cash_eval.hard_metrics else None,
            "mnemonic_fidelity_score": civ_eval.hard_metrics.get("apaurusheya_mnemonic_fidelity_score") if civ_eval and "apaurusheya_mnemonic_fidelity_score" in civ_eval.hard_metrics else None,
            "deep_state_penetration_score": hybrid_eval.hard_metrics.get("mitrokhin_deep_state_penetration_score") if hybrid_eval and "mitrokhin_deep_state_penetration_score" in hybrid_eval.hard_metrics else None,
            "puranic_boundary_score": civ_eval.hard_metrics.get("puranic_metaphysical_boundary_score") if civ_eval and "puranic_metaphysical_boundary_score" in civ_eval.hard_metrics else None,
            "polemical_deflection_score": propaganda_eval.hard_metrics.get("polemics_vs_empirical_ratio_score") if propaganda_eval and "polemics_vs_empirical_ratio_score" in propaganda_eval.hard_metrics else None,
            "epic_geography_score": history_eval.hard_metrics.get("kishkindha_global_geography_score") if history_eval and "kishkindha_global_geography_score" in history_eval.hard_metrics else None,
            "vedic_etymology_score": civ_eval.hard_metrics.get("vedic_etymological_decolonization_score") if civ_eval and "vedic_etymological_decolonization_score" in civ_eval.hard_metrics else None,
            "quantum_spacetime_score": deep_tech_eval.hard_metrics.get("quantum_entangled_spacetime_score") if deep_tech_eval and "quantum_entangled_spacetime_score" in deep_tech_eval.hard_metrics else None,
            "semiconductor_monopoly_score": deep_tech_eval.hard_metrics.get("semiconductor_antitrust_hardware_score") if deep_tech_eval and "semiconductor_antitrust_hardware_score" in deep_tech_eval.hard_metrics else None,
            "fcra_subversion_score": hybrid_eval.hard_metrics.get("transnational_fcra_ecclesiastical_score") if hybrid_eval and "transnational_fcra_ecclesiastical_score" in hybrid_eval.hard_metrics else None,
            "cinematic_desacralization_score": propaganda_eval.hard_metrics.get("cinematic_iconography_sacrality_score") if propaganda_eval and "cinematic_iconography_sacrality_score" in propaganda_eval.hard_metrics else None,
            "infra_capex_multiplier_score": geo_economist_eval.hard_metrics.get("infrastructure_capex_multiplier_score") if geo_economist_eval and "infrastructure_capex_multiplier_score" in geo_economist_eval.hard_metrics else None,
            "classical_bullion_trade_score": cash_eval.hard_metrics.get("classical_bullion_inflow_score") if cash_eval and "classical_bullion_inflow_score" in cash_eval.hard_metrics else None,
            "statutory_lawfare_score": lawfare_eval.hard_metrics.get("asymmetric_statutory_lawfare_score") if lawfare_eval and "asymmetric_statutory_lawfare_score" in lawfare_eval.hard_metrics else None,
            "crypto_decentralization_score": digital_eval.hard_metrics.get("cryptographic_decentralization_score") if digital_eval and "cryptographic_decentralization_score" in digital_eval.hard_metrics else None,
            "hormuz_vulnerability_score": petro_eval.hard_metrics.get("hormuz_energy_escalation_score") if petro_eval and "hormuz_energy_escalation_score" in petro_eval.hard_metrics else None,
            "eurodollar_drain_score": cash_eval.hard_metrics.get("eurodollar_shadow_liquidity_score") if cash_eval and "eurodollar_shadow_liquidity_score" in cash_eval.hard_metrics else None,
            "black_swan_vulnerability_score": geo_eval.hard_metrics.get("black_swan_disruption_score") if geo_eval and "black_swan_disruption_score" in geo_eval.hard_metrics else None,
            "bullion_repatriation_velocity_score": cash_eval.hard_metrics.get("sovereign_gold_repatriation_velocity_score") if cash_eval and "sovereign_gold_repatriation_velocity_score" in cash_eval.hard_metrics else None,
            "speech_signal_divergence_score": propaganda_eval.hard_metrics.get("geopolitical_speech_forensics_score") if propaganda_eval and "geopolitical_speech_forensics_score" in propaganda_eval.hard_metrics else None,
            # Phases 338-353: Sovereign Whistleblower & Forensic Speech Intelligence Sieves
            "sovereign_public_interest_score": lawfare_eval.hard_metrics.get("sovereign_public_interest_score") if lawfare_eval and "sovereign_public_interest_score" in lawfare_eval.hard_metrics else None,
            "adversary_timing_correlation_score": geo_eval.hard_metrics.get("adversary_timing_correlation_score") if geo_eval and "adversary_timing_correlation_score" in geo_eval.hard_metrics else None,
            "documentary_provenance_authenticity_score": lawfare_eval.hard_metrics.get("documentary_provenance_authenticity_score") if lawfare_eval and "documentary_provenance_authenticity_score" in lawfare_eval.hard_metrics else None,
            "bear_raid_derivative_forensics_score": cash_eval.hard_metrics.get("bear_raid_derivative_forensics_score") if cash_eval and "bear_raid_derivative_forensics_score" in cash_eval.hard_metrics else None,
            "offshore_debt_covenant_contagion_score": cash_eval.hard_metrics.get("offshore_debt_covenant_contagion_score") if cash_eval and "offshore_debt_covenant_contagion_score" in cash_eval.hard_metrics else None,
            "exfiltration_and_foreign_sanctuary_score": hybrid_eval.hard_metrics.get("exfiltration_and_foreign_sanctuary_score") if hybrid_eval and "exfiltration_and_foreign_sanctuary_score" in hybrid_eval.hard_metrics else None,
            "retaliation_threat_and_opsec_score": hybrid_eval.hard_metrics.get("retaliation_threat_and_opsec_score") if hybrid_eval and "retaliation_threat_and_opsec_score" in hybrid_eval.hard_metrics else None,
            "vigilance_statutory_remedy_score": lawfare_eval.hard_metrics.get("vigilance_statutory_remedy_score") if lawfare_eval and "vigilance_statutory_remedy_score" in lawfare_eval.hard_metrics else None,
            "speech_kinesic_and_chromatic_forensics_score": kinesic_eval.hard_metrics.get("speech_kinesic_and_chromatic_forensics_score", 0.50) if kinesic_eval and "speech_kinesic_and_chromatic_forensics_score" in kinesic_eval.hard_metrics else 0.50,
            "speech_omission_and_negative_space_score": propaganda_eval.hard_metrics.get("speech_omission_and_negative_space_score") if propaganda_eval and "speech_omission_and_negative_space_score" in propaganda_eval.hard_metrics else None,
            "trade_based_money_laundering_score": geo_economist_eval.hard_metrics.get("trade_based_money_laundering_score") if geo_economist_eval and "trade_based_money_laundering_score" in geo_economist_eval.hard_metrics else None,
            "defense_scada_and_firmware_tamper_score": deep_tech_eval.hard_metrics.get("defense_scada_and_firmware_tamper_score") if deep_tech_eval and "defense_scada_and_firmware_tamper_score" in deep_tech_eval.hard_metrics else None,
            "cultural_heritage_and_sacrality_breach_score": civ_eval.hard_metrics.get("cultural_heritage_and_sacrality_breach_score") if civ_eval and "cultural_heritage_and_sacrality_breach_score" in civ_eval.hard_metrics else None,
            "perjury_risk_and_retributive_liability_score": lawfare_eval.hard_metrics.get("perjury_risk_and_retributive_liability_score") if lawfare_eval and "perjury_risk_and_retributive_liability_score" in lawfare_eval.hard_metrics else None,
            "qdt_whistleblower_cognitive_state_score": deep_tech_eval.hard_metrics.get("qdt_whistleblower_cognitive_state_score") if deep_tech_eval and "qdt_whistleblower_cognitive_state_score" in deep_tech_eval.hard_metrics else None,
            "sovereign_strategic_capex_impact_score": geo_economist_eval.hard_metrics.get("sovereign_strategic_capex_impact_score") if geo_economist_eval and "sovereign_strategic_capex_impact_score" in geo_economist_eval.hard_metrics else None,
            # Phases 355-364: Invisible Cash Flows & Dharmik Statecraft Sieves
            "bis_hidden_fx_swap_contagion_score": cash_eval.hard_metrics.get("bis_hidden_fx_swap_contagion_score") if cash_eval and "bis_hidden_fx_swap_contagion_score" in cash_eval.hard_metrics else None,
            "offshore_ubo_de_anonymizer_score": cash_eval.hard_metrics.get("offshore_ubo_de_anonymizer_score") if cash_eval and "offshore_ubo_de_anonymizer_score" in cash_eval.hard_metrics else None,
            "speech_to_balance_sheet_divergence_score": propaganda_eval.hard_metrics.get("speech_to_balance_sheet_divergence_score") if propaganda_eval and "speech_to_balance_sheet_divergence_score" in propaganda_eval.hard_metrics else None,
            "kinesic_contextual_baseline_drift_score": kinesic_eval.hard_metrics.get("kinesic_contextual_baseline_drift_score", 0.50) if kinesic_eval and "kinesic_contextual_baseline_drift_score" in kinesic_eval.hard_metrics else 0.50,
            "chanakya_upadha_integrity_score": civ_eval.hard_metrics.get("chanakya_upadha_integrity_score") if civ_eval and "chanakya_upadha_integrity_score" in civ_eval.hard_metrics else None,
            "kautilya_saptanga_score": geo_eval.hard_metrics.get("kautilya_saptanga_score") if geo_eval and "kautilya_saptanga_score" in geo_eval.hard_metrics else None,
            "krishna_rajadharma_exhaustion_score": civ_eval.hard_metrics.get("krishna_rajadharma_exhaustion_score") if civ_eval and "krishna_rajadharma_exhaustion_score" in civ_eval.hard_metrics else None,
            # Phases 368-390: Sovereign Forensic Sieves & Asymmetric Statecraft
            "cloud_monopoly_fragility_score": digital_eval.hard_metrics.get("cloud_monopoly_fragility_score", 0.0) if digital_eval else 0.0,
            "cognitive_deception_misdirection_score": hybrid_eval.hard_metrics.get("cognitive_deception_misdirection_score", 0.0) if hybrid_eval else 0.0,
            "counter_intelligence_honeytrap_score": hybrid_eval.hard_metrics.get("counter_intelligence_honeytrap_score", 0.0) if hybrid_eval else 0.0,
            "maritime_net_security_primacy_score": military_eval.hard_metrics.get("maritime_net_security_primacy_score", 0.0) if military_eval else 0.0,
            "false_flag_narrative_deception_score": hybrid_eval.hard_metrics.get("false_flag_narrative_deception_score", 0.0) if hybrid_eval else 0.0,
            "sovereign_cyber_extortion_score": deep_tech_eval.hard_metrics.get("sovereign_cyber_extortion_score", 0.0) if deep_tech_eval else 0.0,
            "maritime_port_dual_use_score": geo_economist_eval.hard_metrics.get("maritime_port_dual_use_score", 0.0) if geo_economist_eval else 0.0,
            "revealed_preference_divergence_score": propaganda_eval.hard_metrics.get("revealed_preference_divergence_score", 0.0) if propaganda_eval else 0.0,
            "sovereign_debt_syndicate_leverage_score": cash_eval.hard_metrics.get("sovereign_debt_syndicate_leverage_score", 0.0) if cash_eval else 0.0,
            "asymmetric_weapon_proliferation_leakage_score": military_eval.hard_metrics.get("asymmetric_weapon_proliferation_leakage_score", 0.0) if military_eval else 0.0,
            "legacy_infrastructure_obsolescence_score": digital_eval.hard_metrics.get("legacy_infrastructure_obsolescence_score", 0.0) if digital_eval else 0.0,
            "speculative_capex_overhang_score": cash_eval.hard_metrics.get("speculative_capex_overhang_score", 0.0) if cash_eval else 0.0,
            "subnational_fragmentation_lawfare_score": civ_eval.hard_metrics.get("subnational_fragmentation_lawfare_score", 0.0) if civ_eval else 0.0,
            "civilizational_epistemic_integrity_score": history_eval.hard_metrics.get("civilizational_epistemic_integrity_score", 0.0) if history_eval else 0.0,
            "algorithmic_cognitive_subversion_score": propaganda_eval.hard_metrics.get("algorithmic_cognitive_subversion_score", 0.0) if propaganda_eval else 0.0,
            "critical_scada_hardware_backdoor_score": deep_tech_eval.hard_metrics.get("critical_scada_hardware_backdoor_score", 0.0) if deep_tech_eval else 0.0,
            "circular_venture_valuation_bubble_score": cash_eval.hard_metrics.get("circular_venture_valuation_bubble_score", 0.0) if cash_eval else 0.0,
            "monopoly_patent_suppression_score": history_eval.hard_metrics.get("monopoly_patent_suppression_score", 0.0) if history_eval else 0.0,
            "sub_replacement_demographic_extinction_score": civ_eval.hard_metrics.get("sub_replacement_demographic_extinction_score", 0.0) if civ_eval else 0.0,
            "physical_capex_tangible_multiplier_score": geo_economist_eval.hard_metrics.get("physical_capex_tangible_multiplier_score", 0.0) if geo_economist_eval else 0.0,
            "open_system_asymmetric_infiltration_score": hybrid_eval.hard_metrics.get("open_system_asymmetric_infiltration_score", 0.0) if hybrid_eval else 0.0,
            "dynastic_extra_constitutional_shadow_cabinet_score": bureaucratic_eval.hard_metrics.get("dynastic_extra_constitutional_shadow_cabinet_score", 0.0) if bureaucratic_eval else 0.0,
            "superpower_naval_coercion_brinkmanship_score": military_eval.hard_metrics.get("superpower_naval_coercion_brinkmanship_score", 0.0) if military_eval else 0.0,
            # Phases 391-395: Sovereign Investigative Intelligence & Invisible Cash-Flow Forensics Matrix
            "transnational_semiconductor_kompromat_score": hybrid_eval.hard_metrics.get("transnational_semiconductor_kompromat_score", 0.0) if hybrid_eval else 0.0,
            "media_intelligence_leak_timing_score": propaganda_eval.hard_metrics.get("media_intelligence_leak_timing_score", 0.0) if propaganda_eval else 0.0,
            "generative_media_compute_hegemony_score": civ_eval.hard_metrics.get("generative_media_compute_hegemony_score", 0.0) if civ_eval else 0.0,
            "remote_silicon_microcode_killswitch_score": deep_tech_eval.hard_metrics.get("remote_silicon_microcode_killswitch_score", 0.0) if deep_tech_eval else 0.0,
            "gpu_debt_collateral_contagion_score": cash_eval.hard_metrics.get("gpu_debt_collateral_contagion_score", 0.0) if cash_eval else 0.0,
            # Phases 396-415: Sovereign Asymmetric War, Balance-Sheet Realism & Civilizational Sovereignty Matrix
            "informal_sector_statistical_divergence_score": cash_eval.hard_metrics.get("informal_sector_statistical_divergence_score", 0.0) if cash_eval else 0.0,
            "pboc_lgfv_liquidity_trap_score": cash_eval.hard_metrics.get("pboc_lgfv_liquidity_trap_score", 0.0) if cash_eval else 0.0,
            "asymmetric_air_defense_cost_exchange_score": military_eval.hard_metrics.get("asymmetric_air_defense_cost_exchange_score", 0.0) if military_eval else 0.0,
            "hypersonic_glide_penetration_score": military_eval.hard_metrics.get("hypersonic_glide_penetration_score", 0.0) if military_eval else 0.0,
            "sovereign_platform_regulatory_defiance_score": digital_eval.hard_metrics.get("sovereign_platform_regulatory_defiance_score", 0.0) if digital_eval else 0.0,
            "institutional_cartel_cross_shareholding_score": cash_eval.hard_metrics.get("institutional_cartel_cross_shareholding_score", 0.0) if cash_eval else 0.0,
            "msme_solvency_asphyxiation_score": cash_eval.hard_metrics.get("msme_solvency_asphyxiation_score", 0.0) if cash_eval else 0.0,
            "nuclear_launch_under_attack_latency_score": military_eval.hard_metrics.get("nuclear_launch_under_attack_latency_score", 0.0) if military_eval else 0.0,
            "border_state_narco_fiscal_subversion_score": hybrid_eval.hard_metrics.get("border_state_narco_fiscal_subversion_score", 0.0) if hybrid_eval else 0.0,
            "trilateral_superpower_condominium_exclusion_score": geo_eval.hard_metrics.get("trilateral_superpower_condominium_exclusion_score", 0.0) if geo_eval else 0.0,
            "quantum_hndl_vulnerability_score": deep_tech_eval.hard_metrics.get("quantum_hndl_vulnerability_score", 0.0) if deep_tech_eval else 0.0,
            "diplomatic_nonverbal_optics_score": kinesic_eval.hard_metrics.get("diplomatic_nonverbal_optics_score", 0.0) if kinesic_eval else 0.0,
            "cultural_religious_grayzone_lawfare_score": lawfare_eval.hard_metrics.get("cultural_religious_grayzone_lawfare_score", 0.0) if lawfare_eval else 0.0,
            "critical_mineral_weaponization_score": minerals_eval.hard_metrics.get("critical_mineral_weaponization_score", 0.0) if minerals_eval else 0.0,
            "agrochemical_food_weaponization_score": food_eval.hard_metrics.get("agrochemical_food_weaponization_score", 0.0) if food_eval else 0.0,
            "aviation_transit_slot_cartel_score": geo_economist_eval.hard_metrics.get("aviation_transit_slot_cartel_score", 0.0) if geo_economist_eval else 0.0,
            "airborne_command_survivability_score": military_eval.hard_metrics.get("airborne_command_survivability_score", 0.0) if military_eval else 0.0,
            "sub_tactical_honeytrap_espionage_score": hybrid_eval.hard_metrics.get("sub_tactical_honeytrap_espionage_score", 0.0) if hybrid_eval else 0.0,
            "naval_electronic_warfare_suppression_score": military_eval.hard_metrics.get("naval_electronic_warfare_suppression_score", 0.0) if military_eval else 0.0,
            "civilizational_epistemic_historiography_score": civ_eval.hard_metrics.get("civilizational_epistemic_historiography_score", 0.0) if civ_eval else 0.0,
            # Phases 416-433: Sovereign Forensic Sieves & Strategic Council Titans (18 Channels: 220 -> 238)
            "asymmetric_scada_blackout_vulnerability_score": digital_eval.hard_metrics.get("asymmetric_scada_blackout_vulnerability_score", 0.0) if digital_eval else 0.0,
            "synchronized_media_cartel_coordination_score": propaganda_eval.hard_metrics.get("synchronized_media_cartel_coordination_score", 0.0) if propaganda_eval else 0.0,
            "deep_state_banking_rating_squeeze_score": cash_eval.hard_metrics.get("deep_state_banking_rating_squeeze_score", 0.0) if cash_eval else 0.0,
            "directed_energy_weapon_neutralization_score": deep_tech_eval.hard_metrics.get("directed_energy_weapon_neutralization_score", 0.0) if deep_tech_eval else 0.0,
            "multilateral_alliance_autonomy_retention_score": geo_eval.hard_metrics.get("multilateral_alliance_autonomy_retention_score", 0.0) if geo_eval else 0.0,
            "offshore_banking_asset_repatriation_score": cash_eval.hard_metrics.get("offshore_banking_asset_repatriation_score", 0.0) if cash_eval else 0.0,
            "foreign_intelligence_institutional_penetration_score": hybrid_eval.hard_metrics.get("foreign_intelligence_institutional_penetration_score", 0.0) if hybrid_eval else 0.0,
            "cognitive_atrophy_service_displacement_score": civ_eval.hard_metrics.get("cognitive_atrophy_service_displacement_score", 0.0) if civ_eval else 0.0,
            "demographic_border_fortification_resilience_score": military_eval.hard_metrics.get("demographic_border_fortification_resilience_score", 0.0) if military_eval else 0.0,
            "algorithmic_faceless_procurement_efficiency_score": bureaucratic_eval.hard_metrics.get("algorithmic_faceless_procurement_efficiency_score", 0.0) if bureaucratic_eval else 0.0,
            "investigative_forensics_negative_space_score": propaganda_eval.hard_metrics.get("investigative_forensics_negative_space_score", 0.85) if propaganda_eval else 0.85,
            "sovereign_debt_maturity_rollover_risk_score": cash_eval.hard_metrics.get("sovereign_debt_maturity_rollover_risk_score", 0.0) if cash_eval else 0.0,
            "asymmetric_subversion_counter_penetration_score": hybrid_eval.hard_metrics.get("asymmetric_subversion_counter_penetration_score", 0.0) if hybrid_eval else 0.0,
            "sovereign_capex_moat_escape_velocity_score": bureaucratic_eval.hard_metrics.get("sovereign_capex_moat_escape_velocity_score", 0.0) if bureaucratic_eval else 0.0,
            "multipolar_hedging_reciprocal_leverage_score": geo_eval.hard_metrics.get("multipolar_hedging_reciprocal_leverage_score", 0.0) if geo_eval else 0.0,
            "sovereign_credit_rating_bias_score": geo_economist_eval.hard_metrics.get("sovereign_credit_rating_bias_score", 0.0) if geo_economist_eval else 0.0,
            "civilizational_jurisprudence_decolonial_score": lawfare_eval.hard_metrics.get("civilizational_jurisprudence_decolonial_score", 0.0) if lawfare_eval else 0.0,
            "empirical_falsification_cryptographic_verification_score": deep_tech_eval.hard_metrics.get("empirical_falsification_cryptographic_verification_score", 0.88) if deep_tech_eval else 0.88,
            # Phases 434-440: Semiotic Iconography, Global Polycrisis Cascades & Sovereign Resilient Sieves (7 Channels: 238 -> 245)
            "predictive_semiotic_deconstruction_score": _predictive_semiotic_score,
            "global_polycrisis_collision_index": geo_eval.hard_metrics.get("global_polycrisis_collision_index", 0.0) if geo_eval else 0.0,
            "cultural_religious_grayzone_subversion_score": lawfare_eval.hard_metrics.get("cultural_religious_grayzone_subversion_score", 0.0) if lawfare_eval else 0.0,
            "metabolic_pharmaceutical_disruption_score": food_eval.hard_metrics.get("metabolic_pharmaceutical_disruption_score", 0.0) if food_eval else 0.0,
            "orbital_weaponization_vulnerability_score": deep_tech_eval.hard_metrics.get("orbital_weaponization_vulnerability_score", 0.0) if deep_tech_eval else 0.0,
            "taiwan_quarantine_semiconductor_choke_index": minerals_eval.hard_metrics.get("taiwan_quarantine_semiconductor_choke_index", 0.0) if minerals_eval else 0.0,
            "electoral_lawfare_polarization_score": lawfare_eval.hard_metrics.get("electoral_lawfare_polarization_score", 0.0) if lawfare_eval else 0.0,
            # Phases 441-447: Sovereign Forensic Sieves & Multilateral Autonomy Tensors (7 Channels: 245 -> 252)
            "tripolar_condominium_exclusion_risk": geo_eval.hard_metrics.get("tripolar_condominium_exclusion_risk", 0.0) if geo_eval else 0.0,
            "ai_services_labor_displacement_index": deep_tech_eval.hard_metrics.get("ai_services_labor_displacement_index", 0.0) if deep_tech_eval else 0.0,
            "transnational_diaspora_subversion_risk": lawfare_eval.hard_metrics.get("transnational_diaspora_subversion_risk", 0.0) if lawfare_eval else 0.0,
            "gpu_export_control_chokepoint_vulnerability": minerals_eval.hard_metrics.get("gpu_export_control_chokepoint_vulnerability", 0.0) if minerals_eval else 0.0,
            "currency_appreciation_export_friction_score": geo_economist_eval.hard_metrics.get("currency_appreciation_export_friction_score", 0.0) if geo_economist_eval else 0.0,
            "supranational_deep_state_subversion_risk": lawfare_eval.hard_metrics.get("supranational_deep_state_subversion_risk", 0.0) if lawfare_eval else 0.0,
            "physical_bullion_pricing_power_and_cyber_resilience_score": deep_tech_eval.hard_metrics.get("physical_bullion_pricing_power_and_cyber_resilience_score", 0.0) if deep_tech_eval else 0.0,
            # Phases 448-449: Horizon Polycrisis & Multilateral Defense Interoperability (2 Channels: 252 -> 254)
            "economist_2027_poly_crisis_horizon_index": geo_eval.hard_metrics.get("economist_2027_poly_crisis_horizon_index", 0.0) if geo_eval else 0.0,
            "defense_interoperability_and_cognitive_immunity_score": lawfare_eval.hard_metrics.get("defense_interoperability_and_cognitive_immunity_score", 0.0) if lawfare_eval else 0.0,
            # Phase 450: Subcontinental Asymmetric Defense and Techno Sovereignty (1 Channel: 254 -> 255)
            "subcontinental_asymmetric_defense_and_techno_sovereignty_score": lawfare_eval.hard_metrics.get("subcontinental_asymmetric_defense_and_techno_sovereignty_score", 0.0) if lawfare_eval else 0.0,
            # Phase 454: Sovereign Cognitive Subterranean and Kinetic Interoperability (1 Channel: 255 -> 256)
            "unified_sovereign_hyper_resilience_score": geo_eval.hard_metrics.get("unified_sovereign_hyper_resilience_score", 0.0) if geo_eval else 0.0,
            # Phases 455, 458, 460 Capstone 1: Epistemic Taxonomy and Interleaved Validation (1 Channel: 256 -> 257)
            "epistemic_taxonomy_and_interleaved_validation_score": deep_tech_eval.hard_metrics.get("epistemic_taxonomy_and_interleaved_validation_score", 0.7850) if deep_tech_eval else 0.7850,
            # Phases 456, 457, 459 Capstone 2: Sovereign Industrial Capital and Propulsion (1 Channel: 257 -> 258)
            "sovereign_industrial_capital_and_propulsion_score": cash_eval.hard_metrics.get("sovereign_industrial_capital_and_propulsion_score", 0.7850) if cash_eval else 0.7850,
            # Phases 461-464: Sovereign Bullion/Marine/Brand, Impossible Trinity/OPSEC, Constitutional/Grayzone, Mother-Machine/Sonar/Hydrocide (4 Channels: 258 -> 262)
            "physical_bullion_marine_insurance_and_brand_sovereignty_score": cash_eval.hard_metrics.get("physical_bullion_marine_insurance_and_brand_sovereignty_score", 0.0) if cash_eval else 0.0,
            "impossible_trinity_tbml_and_counter_infiltration_score": hybrid_eval.hard_metrics.get("impossible_trinity_tbml_and_counter_infiltration_score", 0.0) if hybrid_eval else 0.0,
            "constitutional_engineering_and_grayzone_proxy_score": lawfare_eval.hard_metrics.get("constitutional_engineering_and_grayzone_proxy_score", 0.0) if lawfare_eval else 0.0,
            "mother_machine_sonar_liquidity_hydrocide_score": deep_tech_eval.hard_metrics.get("mother_machine_sonar_liquidity_hydrocide_score", 0.0) if deep_tech_eval else 0.0,
            # Phase 465: Corporate R&D/IPR Leakage, Bank RWA Concentration & Brain-Gain Tensor (1 Channel: 262 -> 263)
            "corporate_rnd_ipr_concentration_and_brain_gain_score": geo_economist_eval.hard_metrics.get("corporate_rnd_ipr_concentration_and_brain_gain_score", 0.0) if geo_economist_eval else 0.0,
            # Phase 466: Extraterritorial Allied-OEM Choke & Maritime Precursor Contraband Tensor (1 Channel: 263 -> 264)
            "extraterritorial_oem_choke_and_precursor_contraband_score": minerals_eval.hard_metrics.get("extraterritorial_oem_choke_and_precursor_contraband_score", 0.0) if minerals_eval else 0.0,
        }
        strategic_resilience_matrix = {
            k: (0.0 if v is None else v) for k, v in strategic_resilience_matrix.items()
        }

        # Add explicit Tier 1 physical log entries when fixture mode or domain-relevant prompt/event
        ev_ctx_low = (
            str(getattr(summit, "title", ""))
            + " " + str(getattr(summit, "summit_name", ""))
            + " " + str((getattr(summit, "metadata", None) or {}).get("raw_prompt", ""))
        ).lower()
        if fixture_mode or (not is_verification_claim_query and (
            event_type_val in ("SUMMIT", "BORDER_MILITARY") or any(w in ev_ctx_low for w in ("food", "grain", "fertilizer", "agro", "crop", "wheat", "famine"))
        )):
            if food_eval and food_eval.primary_epistemic_tier == EpistemicTier.TIER_1_PHYSICAL:
                arbitration_log.append(f"[ARBITRATION_T1_PHYSICAL] Food Security Lens verified grain buffer ratio {strategic_resilience_matrix['strategic_grain_buffer_ratio']:.2f}x statutory norm; fertilizer import exposure audited.")
        if fixture_mode or (not is_verification_claim_query and (
            event_type_val in ("SUMMIT", "BORDER_MILITARY", "BORDER_SECURITY") or any(w in ev_ctx_low for w in ("military", "defense", "defence", "border", "war", "missil", "army", "navy"))
        )):
            if military_eval and military_eval.primary_epistemic_tier == EpistemicTier.TIER_1_PHYSICAL:
                arbitration_log.append(f"[ARBITRATION_T1_PHYSICAL] Military Readiness Lens verified WWR ammunition depth at {strategic_resilience_matrix['wwr_ammunition_reserve_days']:.1f} days; two-front deterrence posture validated.")

        # Apply Inter-Lens Dynamic Coupling & Contradiction Analysis
        lens_evals, contradiction_penalty = cls.apply_inter_lens_coupling(
            lens_evals=lens_evals,
            hard_money_audit=hard_money_audit,
            arbitration_log=arbitration_log
        )
        if verification_penalty > 0:
            contradiction_penalty = min(0.80, contradiction_penalty + verification_penalty)

        # Epistemic Tier-Weighted Confidence Calculation with Dynamic Bayesian Calibration
        tier_weights = {
            EpistemicTier.TIER_0_INSUFFICIENT_EVIDENCE: 0.05,
            EpistemicTier.TIER_1_PHYSICAL: 1.0,
            EpistemicTier.TIER_2_FINANCIAL: 0.85,
            EpistemicTier.TIER_3_SOVEREIGN_REDLINES: 0.70,
            EpistemicTier.TIER_4_KINESICS: 0.30,
            EpistemicTier.TIER_5_COMMUNIQUE_PR: 0.10,
        }
        try:
            from ..storage.event_store import EventStore
            rel_map = EventStore().get_lens_reliability_multipliers()
        except Exception as exc:
            logger.debug("EventStore reliability multiplier lookup unavailable: %s", exc)
            rel_map = {}

        weighted_conf_sum = sum(
            l.confidence * tier_weights.get(l.primary_epistemic_tier, 0.50) * rel_map.get(l.lens_name, 1.0)
            for l in lens_evals
        )
        total_tier_weight = sum(
            tier_weights.get(l.primary_epistemic_tier, 0.50) * rel_map.get(l.lens_name, 1.0)
            for l in lens_evals
        )
        raw_conf = weighted_conf_sum / max(total_tier_weight, 1e-6)
        overall_confidence = max(0.10, round(raw_conf - contradiction_penalty, 2))
        if fv_false:
            overall_confidence = min(overall_confidence, 0.25)
            arbitration_log.append("[EPISTEMIC_DOWNGRADE] Primary verification detected FALSE claim(s); overall confidence capped <= 0.25.")
        elif fv_unverifiable:
            overall_confidence = min(overall_confidence, 0.35)
            arbitration_log.append("[EPISTEMIC_DOWNGRADE] Assertion lacks Tier-1 primary corroboration (UNVERIFIABLE); overall confidence capped <= 0.35.")
        elif fv_misleading:
            overall_confidence = min(overall_confidence, 0.45)
            arbitration_log.append("[EPISTEMIC_DOWNGRADE] Primary verification flagged MISLEADING/MISSING CONTEXT; overall confidence capped <= 0.45.")
        elif geo_disambiguated and is_verification_claim_query:
            overall_confidence = min(overall_confidence, 0.35)
            arbitration_log.append("[EPISTEMIC_DOWNGRADE] Natural-hazard/geological disambiguator blocked uncorroborated kinetic attribution; overall confidence capped <= 0.35.")
        elif (
            not fixture_mode
            and float(hard_money_audit.get("total_nominal_announced_usd", 0.0) or 0.0) <= 0.0
            and not kinesic_observations
            and (mode == TemporalMode.PROSPECTIVE_SCENARIO or unverifiable_cnt > 0)
        ):
            overall_confidence = min(overall_confidence, 0.55)
            arbitration_log.append("[EPISTEMIC_DOWNGRADE] Missing Tier-2 financial & Tier-4 kinesic evidence under prospective/unverified prompt; confidence bounded <= 0.55.")

        # Read prior longitudinal encounters BEFORE writing the current one (closes longitudinal memory loop)
        enc_id = None
        try:
            from ..storage.event_store import EventStore
            es = EventStore()
            entity_name = getattr(summit, "summit_name", getattr(summit, "event_name", getattr(summit, "title", "Strategic Event")))
            prior_chart = es.get_longitudinal_diagnostic_chart(entity_name, limit=10)
            if prior_chart and prior_chart.get("total_encounters", 0) > 0:
                arbitration_log.append(
                    f"[LONGITUDINAL_MEMORY] Retrieved {prior_chart['total_encounters']} prior encounter(s) for "
                    f"'{entity_name}' (mean_conf={prior_chart.get('mean_confidence', 0.0):.2f}, "
                    f"stability={prior_chart.get('diagnostic_stability_index', 0.0):.2f})."
                )
            query_repr = f"Synthesis of {entity_name} ({mode.value}) across {len(lens_evals)} lenses"
            anomalies = []
            if contradiction_penalty > 0:
                anomalies.append(f"Contradiction penalty: {contradiction_penalty:.2f}")
            if ach_report and ach_report.is_epistemically_contested:
                anomalies.append("ACH Contested causal hypotheses")
            if persist_encounter:
                enc_id = es.record_diagnostic_encounter(
                    entity_or_subject=entity_name,
                    query_text=query_repr,
                    primary_epistemic_tier="TIER_1_PHYSICAL",
                    confidence=overall_confidence,
                    reality_ratio=round(1.0 - contradiction_penalty, 2),
                    propaganda_ratio=round(contradiction_penalty, 2),
                    anomalies_detected=anomalies,
                    session_id=getattr(summit, "event_id", "summit_synthesis")
                )
                arbitration_log.append(f"[LONGITUDINAL_ENCOUNTER] Registered diagnostic encounter {enc_id} in EventStore.")

                # Queue Item 14: Register calibrated forecast card when learning/forecast persistence active
                if learn_from_session or (getattr(summit, "metadata", {}) or {}).get("register_forecast_card", False):
                    from ..forecasting.calibration import ForecastingEngine
                    import hashlib
                    f_id = f"FC-{hashlib.sha256(entity_name.encode('utf-8')).hexdigest()[:10].upper()}"
                    base_r = 0.50 if getattr(summit, "event_type", "SUMMIT") == "SUMMIT" else 0.35
                    pt_p = max(0.10, min(0.90, round(0.5 * overall_confidence + 0.5 * base_r, 4)))
                    card = ForecastingEngine.build_calibrated_forecast_card(
                        forecast_id=f_id,
                        hypothesis=f"{entity_name} delivers verifiable physical/statutory execution within horizon",
                        reference_class=f"{getattr(summit, 'event_type', 'SUMMIT')}_EXECUTION_BASELINE",
                        base_rate=base_r,
                        point_p=pt_p,
                        interval_low=max(0.05, round(pt_p - 0.15, 4)),
                        interval_high=min(0.95, round(pt_p + 0.15, 4)),
                        resolution_date=f"{getattr(summit, 'year', 2026) + 1}-03-31",
                        falsification_trigger="No gazette notification or escrow-backed disbursement verified by resolution date",
                    )
                    ForecastingEngine.register_forecast_card(es, card, event_name=entity_name)
                    arbitration_log.append(f"[FORECAST_LEDGER] Registered CalibratedForecastCard {f_id} (p={pt_p:.2f}, base={base_r:.2f}).")
        except Exception as exc:
            logger.debug("Longitudinal encounter registration skipped: %s", exc)

        # Phase 111: Dynamic Causal Graph Shock Propagation Hook
        causal_shocks: Dict[str, Any] = {}
        try:
            from .causal_graph import EpistemicKnowledgeGraph
            kg = EpistemicKnowledgeGraph.build_canonical_graph()
            ev_text = (str(getattr(summit, "title", "")) + " " + str(getattr(summit, "summit_name", ""))).lower()
            if claims:
                ev_text += " " + " ".join([str(getattr(c, "asserted_fact", getattr(c, "assertion", ""))) for c in claims]).lower()

            active_triggers = {}
            if any(w in ev_text for w in ["hormuz", "tanker", "crude freight", "chokepoint", "sodium perchlorate", "mv star line"]):
                active_triggers["hormuz_interdiction"] = 0.90
            if any(w in ev_text for w in ["gallium", "germanium", "export ban", "wafer", "herrenknecht", "allied oem", "rare earth", "mofcom"]):
                active_triggers["gallium_germanium_export_ban"] = 0.85
            if any(w in ev_text for w in ["saltpetre", "criminal tribes", "caste census", "1871"]):
                active_triggers["eic_1770_saltpetre_monopsony"] = 0.80
            if any(w in ev_text for w in ["drone", "shahed", "burnout", "interceptor", "swarm"]):
                active_triggers["low_cost_drone_swarm_saturation"] = 0.90
            if any(w in ev_text for w in ["caste lawfare", "sb 403", "seattle"]):
                active_triggers["transnational_caste_lawfare_campaign"] = 0.75
            if any(w in ev_text for w in ["welfarism", "freebie", "jizya", "taxpayer", "blunder"]):
                active_triggers["electoral_welfarism_expansion"] = 0.85
            if any(w in ev_text for w in ["pqc", "quantum", "shor", "decrypt"]):
                active_triggers["post_quantum_cryptographic_vulnerability"] = 0.85
            if any(w in ev_text for w in ["gold repatriation", "rbi gold", "bank of england gold", "pooled gold", "pgi"]):
                active_triggers["sovereign_gold_reserve_repatriation"] = 0.85
            if any(w in ev_text for w in ["aviation sabotage", "kamikaze", "airspace closure"]):
                active_triggers["aviation_insider_sabotage"] = 0.85
            if any(w in ev_text for w in ["biosecurity", "pathogen", "lab release", "bwc"]):
                active_triggers["dual_use_biosecurity_leak"] = 0.85
            if any(w in ev_text for w in ["temple", "hrce", "hr&ce", "thirupparankundram", "waqf"]):
                active_triggers["institutional_temple_lawfare"] = 0.80
            if any(w in ev_text for w in ["brahmaputra", "medog", "upper siang", "yarlung tsangpo", "hydrological"]):
                active_triggers["brahmaputra_riverine_thalassocracy"] = 0.85
            if any(w in ev_text for w in ["kinesic", "photocall", "touch feet", "body language", "ab drift", "sponsor self-censorship"]):
                active_triggers["kinesic_cognitive_warfare"] = 0.80

            if active_triggers:
                causal_shocks = kg.propagate_shock(initial_shocks=active_triggers, max_hops=4)
                arbitration_log.append(
                    f"[CAUSAL_GRAPH_SHOCK_PROPAGATION] Propagated {len(active_triggers)} shocks across {len(causal_shocks)} nodes in EpistemicKnowledgeGraph."
                )
        except Exception:
            causal_shocks = {}

        # Chanakya Nīti Operational Optics Matrix (Upadhā-Parīkṣā, Mantra-Gupti, 7-Upāya & Āsana/Dhairya)
        chanakya_optics_res: Dict[str, Any] = {}
        try:
            from .chanakya_optics import ChanakyaOpticsEvaluator
            _co_hm: Dict[str, Any] = {}
            for _ev_obj in (civ_eval, hybrid_eval, propaganda_eval, lawfare_eval, cash_eval, kinesic_eval):
                if _ev_obj and isinstance(getattr(_ev_obj, "hard_metrics", None), dict):
                    _co_hm.update(_ev_obj.hard_metrics)
            _co_text = (
                f"{getattr(summit, 'title', '')} "
                f"{getattr(summit, 'summit_name', '')} "
                f"{getattr(summit, 'communique_text', getattr(summit, 'description', ''))}"
            ).strip()
            if claims:
                _co_text += " " + " ".join(
                    str(getattr(c, "asserted_fact", getattr(c, "assertion", ""))) for c in claims
                )
            chanakya_optics_res = ChanakyaOpticsEvaluator.evaluate(
                narrative_context=_co_text,
                strategic_resilience_matrix=strategic_resilience_matrix,
                hard_metrics=_co_hm,
                explicit_metadata=getattr(summit, "metadata", None) or {},
                claims_count=len(claims) if claims else 0,
                is_fixture_mode=bool(fixture_mode and not is_verification_claim_query),
                negative_space_count=len(negative_space_synopsis) if negative_space_synopsis else 0,
                overall_confidence=overall_confidence,
                independent_telemetry_present=bool(financial_flows or kinesic_observations or evidence_items),
            )
            civilizational_inner_meaning["chanakya_optics"] = chanakya_optics_res["optics_summary"]
            arbitration_log.append(
                f"[CHANAKYA_OPTICS] Primary Upaya={chanakya_optics_res['primary_upaya']}/{chanakya_optics_res['secondary_upaya']} "
                f"({chanakya_optics_res['asana_dhairya_stance']}) | Upadha Integrity={chanakya_optics_res['upadha_integrity_score']:.2f} "
                f"| Mantra-Gupti={chanakya_optics_res['mantra_gupti_index']:.2f} | Filter={chanakya_optics_res['mitra_amitra_filter']}"
            )
        except Exception:
            chanakya_optics_res = {}

        # Phase 111 + Queue Item 14: Event-Grounded Dual-Track Layman Intuitive Synthesis Layer
        layman_summary = LaymanSynthesizer.generate_intuitive_summary(
            event_name=getattr(summit, "summit_name", getattr(summit, "title", "Strategic Event")),
            hard_money_audit=hard_money_audit,
            overall_confidence=overall_confidence,
            contradiction_penalty=contradiction_penalty,
            claims=claims,
            verification_notes=verification_notes,
            country_ledgers=country_ledgers,
        )

        return SummitAnalysisReport(
            event=summit,
            lens_evaluations=lens_evals,
            negative_space_synopsis=negative_space_synopsis,
            country_ledgers=country_ledgers,
            kinesic_forensics=kinesic_observations,
            hard_money_audit=hard_money_audit,
            civilizational_synthesis=civilizational_inner_meaning,
            chanakya_optics=chanakya_optics_res,
            strategic_resilience_matrix=strategic_resilience_matrix,
            ach_evaluation=ach_report.to_dict() if ach_report else None,
            overall_confidence_score=overall_confidence,
            diagnostic_encounter_id=enc_id,
            epistemic_arbitration_log=arbitration_log,
            causal_shock_propagation=causal_shocks,
            layman_intuitive_summary=layman_summary
        )


    @classmethod
    def synthesize_and_export(
        cls,
        summit: Union[SummitEvent, StrategicEvent],
        claims: Optional[List[Any]] = None,
        evidence_items: Optional[List[Any]] = None,
        prioritized_lenses: Optional[List[str]] = None,
        export_formats: Optional[Union[str, List[str]]] = None,
        output_dir: str = "reports",
        base_filename: Optional[str] = None,
        persona: str = "neutral"
    ) -> Tuple[SummitAnalysisReport, Dict[str, str]]:
        """
        Synthesizes the 5-Tier SummitAnalysisReport and automatically exports it into
        interactive HTML dashboard, Markdown audit, and publication-grade PDF documents.
        """
        report = cls.synthesize_report(
            summit,
            claims=claims,
            evidence_items=evidence_items,
            prioritized_lenses=prioritized_lenses
        )
        from ..visualization import export_report
        files = export_report(
            report,
            formats=export_formats or ["html", "md", "pdf"],
            output_dir=output_dir,
            base_filename=base_filename,
            persona=persona
        )
        return report, files

    # Alias for synthesize_report
    synthesize = synthesize_report



    def compute_sovereign_risk_composite_index(
        self, strategic_resilience_matrix: dict
    ) -> dict:
        """
        Phase 220: Sovereign Risk Composite Index (SRCI).
        Aggregates 6 key SRM indicators into a single σ-bounded sovereign risk scalar.
        Replaces ad-hoc manual reading of 30+ SRM keys with one actionable number.

        Mathematical formula:
          z = w1*cable_vulnerability_index
            + w2*refining_concentration_risk
            + w3*(1 - min(2.0, strategic_equilibrium_ratio) / 2.0)  # cartel normalization
            + w4*cultural_grayzone_hijack_probability
            + w5*(1 - sanctions_firewall_score)                       # inverse firewall
            + w6*demographic_border_vulnerability
          SRCI = sigma(z - 0.5)  # centered sigmoid, SRCI in [0,1]

        Weights (sum to 1.0):
          w1=0.18 (cable),  w2=0.22 (minerals), w3=0.15 (cartel),
          w4=0.12 (grayzone), w5=0.20 (sanctions), w6=0.13 (demographic)

        Tier thresholds:
          SRCI >= 0.80: CRITICAL_SOVEREIGN_VULNERABILITY
          SRCI >= 0.65: HIGH_RISK_MULTI_DOMAIN_EXPOSURE
          SRCI >= 0.50: MODERATE_COMPOSITE_RISK
          SRCI >= 0.35: MANAGEABLE_SOVEREIGN_RISK
          SRCI < 0.35:  LOW_COMPOSITE_SOVEREIGN_RISK
        """
        import math

        def sigma(z: float) -> float:
            return 1.0 / (1.0 + math.exp(-z))

        rm = strategic_resilience_matrix or {}

        cable_vi      = float(rm.get("cable_vulnerability_index") or 0.50)
        refining_risk = float(rm.get("refining_concentration_risk") or 0.50)
        eq_ratio      = float(rm.get("strategic_equilibrium_ratio") or 1.0)
        gz_prob       = float(rm.get("cultural_grayzone_hijack_probability") or 0.30)
        sanctions_fw  = float(rm.get("sanctions_firewall_score") or 0.50)
        demo_vuln     = float(rm.get("demographic_border_vulnerability") or 0.40)

        # Cartel normalization: equilibrium > 2.0 = fully shielded
        cartel_risk_term = 1.0 - min(2.0, eq_ratio) / 2.0

        # Weights
        w1, w2, w3, w4, w5, w6 = 0.18, 0.22, 0.15, 0.12, 0.20, 0.13

        z = (
            w1 * cable_vi
            + w2 * refining_risk
            + w3 * cartel_risk_term
            + w4 * gz_prob
            + w5 * (1.0 - sanctions_fw)
            + w6 * demo_vuln
            - 0.5  # center the sigmoid at midpoint
        )
        srci = sigma(z * 4.0)  # scale factor 4 for better discrimination

        # Determine tier
        if srci >= 0.80:
            tier = "CRITICAL_SOVEREIGN_VULNERABILITY"
            dominant_keys = sorted(
                [("cable", w1 * cable_vi), ("minerals", w2 * refining_risk),
                 ("cartel", w3 * cartel_risk_term), ("grayzone", w4 * gz_prob),
                 ("sanctions", w5 * (1 - sanctions_fw)), ("demo", w6 * demo_vuln)],
                key=lambda x: x[1], reverse=True
            )
            dominant_domain = dominant_keys[0][0]
        elif srci >= 0.65:
            tier = "HIGH_RISK_MULTI_DOMAIN_EXPOSURE"
            dominant_domain = "multi_domain"
        elif srci >= 0.50:
            tier = "MODERATE_COMPOSITE_RISK"
            dominant_domain = "composite"
        elif srci >= 0.35:
            tier = "MANAGEABLE_SOVEREIGN_RISK"
            dominant_domain = "manageable"
        else:
            tier = "LOW_COMPOSITE_SOVEREIGN_RISK"
            dominant_domain = "low_risk"

        # Dominant domain for any tier
        if srci >= 0.50:
            contributions = {
                "cable": w1 * cable_vi,
                "minerals": w2 * refining_risk,
                "cartel": w3 * cartel_risk_term,
                "grayzone": w4 * gz_prob,
                "sanctions": w5 * (1.0 - sanctions_fw),
                "demographic": w6 * demo_vuln,
            }
            dominant_domain = max(contributions, key=contributions.get)

        return {
            "srci_score": round(srci, 4),
            "srci_tier": tier,
            "dominant_risk_domain": dominant_domain,
            "component_inputs": {
                "cable_vulnerability_index": round(cable_vi, 4),
                "refining_concentration_risk": round(refining_risk, 4),
                "strategic_equilibrium_ratio": round(eq_ratio, 4),
                "cultural_grayzone_hijack_probability": round(gz_prob, 4),
                "sanctions_firewall_score": round(sanctions_fw, 4),
                "demographic_border_vulnerability": round(demo_vuln, 4),
            },
        }


class LaymanSynthesizer:
    """
    Translates complex forensic multi-lens tensors, 5-tier arbitration outputs,
    and media audits into event-grounded Track 1 citizen summaries (0% raw jargon)
    cleanly separated from Track 2 forensic technical tensors.
    """

    @staticmethod
    def generate_intuitive_summary(
        event_name: str,
        hard_money_audit: Dict[str, Any],
        overall_confidence: float,
        contradiction_penalty: float,
        claims: Optional[List[Any]] = None,
        verification_notes: Optional[List[str]] = None,
        country_ledgers: Optional[List[Any]] = None,
    ) -> Dict[str, Any]:
        haircut = float((hard_money_audit or {}).get("aggregate_haircut_pct", 0.0) or 0.0)
        eff_b = float((hard_money_audit or {}).get("total_effective_capex_usd", 0.0) or 0.0) / 1e9
        nom_b = float((hard_money_audit or {}).get("total_nominal_announced_usd", 0.0) or 0.0) / 1e9
        v_notes = verification_notes or []
        claims_list = claims or []
        is_verification = any("verification" in str(n).lower() or "unverifiable" in str(n).lower() for n in v_notes) or "verification" in str(event_name).lower()

        if is_verification:
            metaphor_title = f"Fact-Check Verdict & Provenance Filter: {event_name}"
            metaphor_story = (
                f"Claims circulating around '{event_name}' currently score {int(overall_confidence * 100)}% verified "
                f"grounding. Viral or unattributed statements are separated from verified official records before "
                f"drawing diplomatic or political conclusions."
            )
        elif haircut >= 75.0:
            metaphor_title = f"The Grand Gate & The Leaking Foundation ({event_name})"
            metaphor_story = (
                f"Across '{event_name}', nominal pledges total ${nom_b:.1f}B, yet {haircut:.1f}% lacks binding escrow "
                f"or physical disbursement trails—leaving ~${eff_b:.1f}B in hard operational execution."
                if nom_b > 0.0
                else f"Across '{event_name}', {haircut:.1f}% of announced commitments lack verified escrow or physical disbursement backing."
            )
        elif nom_b > 0.0:
            metaphor_title = f"Physical Execution Track ({event_name})"
            metaphor_story = (
                f"'{event_name}' converts ${eff_b:.1f}B of ${nom_b:.1f}B announced deals ({max(0.0, 100.0 - haircut):.1f}% "
                f"funded) into verifiable pipelines and infrastructure."
            )
        else:
            metaphor_title = f"Signal vs Noise Summary ({event_name})"
            metaphor_story = (
                f"Audit of '{event_name}' relies on {len(claims_list)} tracked claim(s) and "
                f"{len(country_ledgers or [])} country ledger(s) at {int(overall_confidence * 100)}% confidence."
            )

        lead_claims = []
        for c in claims_list:
            ev_id = str(getattr(c, "evidence_id", getattr(c, "claim_id", "")) or "")
            src_nm = str(getattr(c, "source_name", "") or "")
            c_txt = str(getattr(c, "asserted_fact", getattr(c, "assertion", ""))).strip()
            if not c_txt:
                continue
            # Gap #4 fix: never display raw user prompt questions under 'Key Grounded Facts'
            is_raw_prompt_question = (
                "PROMPT-" in ev_id.upper()
                or src_nm in ("Primary User Prompt", "StrategicPromptInquiry")
                or c_txt.endswith("?")
                or bool(re.search(r"(?i)\b(?:is it true|what think|what thank|all member|one by one|all aspect)\b", c_txt))
            )
            if is_raw_prompt_question:
                continue
            prov_badge = "[HARD_DATA]" if any(k in c_txt.lower() for k in ("$", "billion", "crore", "act", "section", "treaty", "rbi", "gdpr", "statute")) else "[INFERRED_BEHAVIORAL]"
            lead_claims.append(f"{prov_badge} {c_txt[:150]}")
            if len(lead_claims) >= 2:
                break
        layman_takeaways = [
            f"Plain Verdict: Audited confidence for '{event_name}' is {int(overall_confidence * 100)}% (contradiction penalty {contradiction_penalty:.2f}).",
            (
                f"Money Check [HARD_DATA]: Only ${eff_b:.1f}B of ${nom_b:.1f}B announced pledges has concrete backing (discount {haircut:.1f}%)."
                if nom_b > 0.0
                else "Money Check [HARD_DATA]: Zero binding multilateral capital escrow pledges were substantiated in this specific prompt."
            ),
            (
                f"Key Grounded Facts: {' | '.join(lead_claims)}"
                if lead_claims
                else "Evidence Status [UNVERIFIED_PROMPT_QUERY]: No verified primary documents supplied in prompt; physical/regulatory corroboration pending."
            ),
        ]
        if v_notes:
            layman_takeaways.append(f"Verification Check: {v_notes[0][:180]}")

        return {
            "headline": f"Plain-Language Sovereign Audit: {event_name}",
            "track_1_citizen_brief": {
                "summary": metaphor_story,
                "citizen_investor_bullets": layman_takeaways,
                "jargon_free": True,
            },
            "track_2_technical_audit_ref": {
                "confidence_score": round(float(overall_confidence), 4),
                "contradiction_penalty": round(float(contradiction_penalty), 4),
                "haircut_pct": round(haircut, 2),
                "country_ledger_count": len(country_ledgers or []),
            },
            "core_metaphor": {
                "title": metaphor_title,
                "narrative": metaphor_story
            },
            "layman_takeaways": layman_takeaways,
            "verdict": (
                "Separate unverified stage claims or viral headlines from traceable physical infrastructure, "
                "signed budgets, and verified primary documents."
            )
        }

    @staticmethod
    def render_media_brief(
        audit_result: Dict[str, Any],
        event_title: str = "",
        calibrated_forecasts: Optional[List[Dict[str, Any]]] = None,
    ) -> Dict[str, Any]:
        """
        Queue Item 14 Dual-Track Extension: Renders an AudioStreamConnector media audit
        into plain-English citizen/investor Track 1 takeaways cleanly separated from Track 2
        forensic scores and structured CalibratedForecastCard entries (zero ornamental math).
        """
        media_id = str(audit_result.get("media_id", "unknown"))
        title = event_title or f"Media Stream {media_id}"
        reality_pct = audit_result.get("reality_percentage")
        classification = audit_result.get("epistemic_classification_ascii", "UNVERIFIED_UNTRANSCRIBED")
        decomp = audit_result.get("discourse_decomposition") or {}
        flags = list(audit_result.get("media_integrity_flags") or [])
        substantive = list(decomp.get("substantive_claims_extracted_despite_vitriol") or audit_result.get("substantive_claims_extracted_despite_vitriol") or [])
        ts_focus = audit_result.get("timestamp_focus") or {}

        if reality_pct is None or classification == "UNVERIFIED_UNTRANSCRIBED":
            reason = audit_result.get("caption_block_reason") or "Captions disabled or blocked"
            return {
                "media_id": media_id,
                "headline": f"Unverified Broadcast ({title}): Captions Unavailable",
                "track_1_citizen_brief": {
                    "plain_verdict": f"Cannot verify spoken claims because captions were unavailable ({reason}). Avoid sharing title-only claims as fact.",
                    "verified_facts": [],
                    "misleading_or_unverified_warnings": flags or [reason],
                    "citizen_impact": "Wait for full transcript or official press release before acting on viral titles.",
                },
                "track_2_forensic_summary": {
                    "reality_percentage": None,
                    "epistemic_classification": "UNVERIFIED_UNTRANSCRIBED",
                    "caption_block_reason": reason,
                    "media_integrity_flags": flags,
                },
                "calibrated_forecasts": calibrated_forecasts or [],
            }

        warnings = []
        if audit_result.get("bribery_normalization_detected"):
            warnings.append("Speaker normalized paying bribes to officials instead of following legal procurement rules.")
        if audit_result.get("synthetic_visual_contamination_detected"):
            warnings.append("Speaker disclosed using unverified or AI-generated imagery instead of primary photos.")
        if audit_result.get("is_archival_stale"):
            warnings.append(f"Older upload ({audit_result.get('archival_age_days')} days old); check newer policy updates before relying on it today.")
        if audit_result.get("headline_body_contradiction_detected"):
            warnings.append("Clickbait headline contradicts what speakers actually clarified on air.")
        q_fab = audit_result.get("quote_fabrication_audit") or {}
        if q_fab.get("fabricated_quote_suspected"):
            warnings.append("Attributed historical quote lacks primary volume/page verification.")
        if float(decomp.get("abusive_vitriol_density", 0.0) or 0.0) >= 0.20:
            warnings.append("High abusive/insult rhetoric detected alongside procedural points; separate insult from verifiable facts.")

        focus_note = ""
        if float(ts_focus.get("anchored_start_seconds", 0.0) or 0.0) > 0.0 and ts_focus.get("anchored_focus_text"):
            focus_note = f"At timestamp {int(ts_focus['anchored_start_seconds'])}s: {str(ts_focus['anchored_focus_text'])[:220]}"

        verdict_plain = (
            f"Mostly grounded in factual anchors ({reality_pct:.1f}% fact signal; {classification})."
            if float(reality_pct) >= 65.0
            else (
                f"Mixed reliability ({reality_pct:.1f}% fact signal; {classification}): check highlighted warnings before citing."
                if float(reality_pct) >= 40.0
                else f"Low factual grounding ({reality_pct:.1f}% fact signal; {classification}): heavy polemic, distortion, or unverified claims."
            )
        )

        return {
            "media_id": media_id,
            "headline": f"Plain-English Media Check: {title}",
            "track_1_citizen_brief": {
                "plain_verdict": verdict_plain,
                "verified_or_procedural_points": substantive[:5],
                "misleading_or_unverified_warnings": warnings,
                "timestamp_focus_note": focus_note,
                "citizen_impact": "Use verified statutory figures, budget documents, and court orders—not viral clips or insults—for decisions.",
            },
            "track_2_forensic_summary": {
                "reality_percentage": float(reality_pct),
                "propaganda_percentage": audit_result.get("propaganda_percentage"),
                "epistemic_classification": classification,
                "abusive_vitriol_density": float(decomp.get("abusive_vitriol_density", 0.0) or 0.0),
                "cultural_grayzone_risk": (audit_result.get("cultural_grayzone_audit") or {}).get("cultural_grayzone_risk", 0.0),
                "chanakya_upaya": (audit_result.get("chanakya_optics") or {}).get("primary_upaya"),
                "media_integrity_flags": flags,
            },
            "calibrated_forecasts": calibrated_forecasts or [],
        }
class PuranicMetaphysicalBoundarySieve:
    """
    Phase 321: Enforces strict epistemic gating: clamps subjective, unverifiable metaphysical
    claims (e.g., 12th-dimension consciousness, literal personified demonic entities) to Tier 0
    (Subjective Mythos), preventing corruption of Tier 1 physical sensor data.

    Operational Rule:
      If verifiability_index < 0.20 and empirical_sensors == 0:
         clamp confidence ceiling to 0.15 and flag as TIER_0_METAPHYSICAL_MYTHOS.
      Otherwise:
         z = 3.0 * verifiability_index + 2.8 * empirical_sensors - 3.0 * subjective_claim_intensity - 0.3
         S = 1.0 / (1.0 + exp(-z))
    """

    @staticmethod
    def calculate(
        verifiability_index: float = 0.10,
        empirical_sensors: float = 0.0,
        subjective_claim_intensity: float = 0.85,
    ) -> dict:
        v_idx = max(0.0, min(1.0, float(verifiability_index)))
        sensors = max(0.0, min(1.0, float(empirical_sensors)))
        subj = max(0.0, min(1.0, float(subjective_claim_intensity)))

        is_clamped = False
        if v_idx < 0.20 and sensors == 0.0:
            score = min(0.15, round(v_idx * 0.5, 4))
            is_clamped = True
            tier = "TIER_0_METAPHYSICAL_MYTHOS_GATED"
            verdict = "ISOLATED_FROM_PHYSICAL_TELEMETRY"
            rationale = (
                f"Epistemic boundary enforced: Subjective metaphysical assertions ({subj:.2f}) lack physical sensor grounding "
                f"({sensors:.2f}); clamped to confidence ceiling {score:.4f} to prevent Tier 1 reality contamination."
            )
        else:
            z = 3.0 * v_idx + 2.8 * sensors - 3.0 * subj - 0.3
            score = round(1.0 / (1.0 + math.exp(-z)), 4)
            tier = "EMPIRICALLY_VERIFIED_PHYSICAL_SIGNAL" if score >= 0.60 else "AMBIGUOUS_NARRATIVE_STREAM"
            verdict = "INTEGRATED_INTO_SITUATIONAL_TELEMETRY"
            rationale = f"Grounded observation ({score:.4f}): Sensor backing ({sensors:.2f}) warrants epistemic inclusion."

        return {
            "puranic_metaphysical_boundary_score": score,
            "verifiability_index": round(v_idx, 4),
            "empirical_sensors": round(sensors, 4),
            "subjective_claim_intensity": round(subj, 4),
            "is_metaphysically_gated": is_clamped,
            "metaphysical_boundary_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
        }
class BlackSwanDisruptionSieve:
    """
    Phase 335: Quantifies the strategic probability and systemic ripple effects of low-frequency,
    high-impact non-linear shocks (e.g., sudden leadership decapitation, global cloud outages,
    chokepoint blockades) using extreme value theory (EVT).

    Mathematical Formulation:
      z = 3.2 * shock_tail_risk_index + 2.8 * infrastructure_coupling_density - 3.0 * redundancy_isolation_buffer - 0.3
      S_BlackSwan_Vulnerability = 1.0 / (1.0 + exp(-z))
    """

    @staticmethod
    def calculate(
        shock_tail_risk_index: float = 0.75,
        infrastructure_coupling_density: float = 0.80,
        redundancy_isolation_buffer: float = 0.30,
    ) -> dict:
        risk = max(0.0, min(1.0, float(shock_tail_risk_index)))
        coupling = max(0.0, min(1.0, float(infrastructure_coupling_density)))
        redundancy = max(0.0, min(1.0, float(redundancy_isolation_buffer)))

        z = 3.2 * risk + 2.8 * coupling - 3.0 * redundancy - 0.3
        score = round(1.0 / (1.0 + math.exp(-z)), 4)

        if score >= 0.70:
            tier = "CRITICAL_SYSTEMIC_BLACK_SWAN_CASCADE"
            verdict = "CATASTROPHIC_NON_LINEAR_DISRUPTION_RISK"
            rationale = (
                f"High black-swan systemic vulnerability ({score:.4f}): Tightly coupled critical nodes ({coupling:.2f}) and tail risk "
                f"({risk:.2f}) threaten catastrophic cascade due to inadequate isolation buffers ({redundancy:.2f})."
            )
        elif score >= 0.45:
            tier = "MODERATE_TAIL_RISK_EXPOSURE"
            verdict = "LOCALIZED_SHOCK_ABSORPTION"
            rationale = f"Moderate exposure ({score:.4f}): Partial decoupling prevents immediate systemic cascade."
        else:
            tier = "ROBUST_ANTI_FRAGILE_SYSTEM_ISOLATION"
            verdict = "RESILIENT_TO_NON_LINEAR_EXTERNAL_SHOCKS"
            rationale = f"Anti-fragile architecture ({score:.4f}): Redundant physical buffers ({redundancy:.2f}) absorb extreme shocks."

        return {
            "black_swan_disruption_score": score,
            "shock_tail_risk_index": round(risk, 4),
            "infrastructure_coupling_density": round(coupling, 4),
            "redundancy_isolation_buffer": round(redundancy, 4),
            "black_swan_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_black_swan_vulnerable": score >= 0.70,
        }


def audit_cross_video_batch_integrity(
    audits: List[Dict[str, Any]],
    fetch_parliamentary_context: bool = False,
) -> Dict[str, Any]:
    """Queue 18.5 & Sansad wiring: cross-check unnotified scheme contradictions, host variance, and gender mismatches."""
    flags: List[str] = []
    scheme_amounts: List[str] = []
    host_scores: Dict[str, List[float]] = {}
    gender_mismatches: List[str] = []

    for a in audits:
        title = str(a.get("title") or "")
        spoken = str(a.get("spoken_text") or "")
        host = str(a.get("channel_host") or "")
        score = a.get("reality_score")
        if host and isinstance(score, (int, float)):
            host_scores.setdefault(host, []).append(float(score))
        for m in re.findall(r"(?:10k|15k|₹\s*\d+(?:[.,]\d+)?[kKmM]?|10000|15000|\d+\s*(?:हजार|लाख))", f"{title} {spoken}"):
            norm_amt = m.lower().replace(" ", "").replace("10k", "10000").replace("15k", "15000")
            scheme_amounts.append(norm_amt)
        # Scope female guest morphology audit to avoid false positives when male anchors introduce guests
        is_host_intro_dialogue = bool(
            re.search(r"(?:जी\s*से\s*पूछ|जी\s*के\s*साथ|हमारे\s*साथ\s*हैं|welcoming|interviewing)", spoken, re.I)
        )
        if (
            not is_host_intro_dialogue
            and re.search(
                r"\b(?:shamika|priya|ananya|sunita|meera|kavita|palki|smita|nirmala|smriti|shreya|neha|divya|pooja|rekha|radhika|anjali|gayatri|maya|seema|ritu|sonia|mamata|rohini|swati)\b",
                title,
                re.I,
            )
            and re.search(r"(?:कह रहा हूं|कोशिश करूंगा|बता रहा हूं)", spoken)
        ):
            gender_mismatches.append(str(a.get("media_id") or title))

    if len(set(scheme_amounts)) >= 2:
        flags.append("[CONTESTED_UNNOTIFIED_SCHEME_SPLIT]")
    for h, vals in host_scores.items():
        if len(vals) >= 2 and (max(vals) - min(vals)) >= 20.0:
            flags.append(f"[HOST_VARIANCE_ALERT:{h}]")
    if gender_mismatches:
        flags.append("[GUEST_GENDER_MORPHOLOGY_MISMATCH]")

    parliamentary_signals: List[str] = []
    if fetch_parliamentary_context:
        try:
            from ..ingestion.sovereign_rss import SovereignRSSClient
            items = SovereignRSSClient().fetch_sansad_committee_reports(max_items=5)
            parliamentary_signals = [it.raw_text for it in items]
        except Exception:
            parliamentary_signals = []

    return {
        "cross_batch_flags": flags,
        "gender_mismatches": gender_mismatches,
        "parliamentary_signals_count": len(parliamentary_signals),
    }
