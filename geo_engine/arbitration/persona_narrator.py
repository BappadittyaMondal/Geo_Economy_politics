"""
Persona Archetype Projection Layer.
Expresses arbitrated multi-lens intelligence through established strategic-intellectual traditions
without fabricating direct personal quotes or impersonating public officials:
1. Sanjeev Sanyal Tradition: Complex Adaptive Systems (CAS), maritime trade geography, and monetary realism.
2. Ajit Doval Tradition: Defensive-offense deterrence, internal-external security nexus, and kinetic leverage.
3. Dr. S. Jaishankar Tradition: Multi-alignment, strategic autonomy, and Mahabharata ethical statecraft.
"""

from typing import Any, Dict, List
from ..core.models import SummitAnalysisReport


class PersonaNarrator:
    """Projects neutral arbitrated intelligence reports through defined analytical archetypes."""

    ARCHETYPES = {
        "sanyal": {
            "name": "Geo-Economic & Maritime Realist (Sanjeev Sanyal Tradition)",
            "doctrinal_axis": "Complex Adaptive Systems (CAS) & Indian Ocean Trade Logistics",
            "lens_weights": {
                "CashFlowLens": 1.5,
                "GeoEconomistLens": 1.5,
                "HistoryLens": 1.3,
                "PetroLogisticsLens": 1.2,
                "FoodSecurityLens": 1.4,
                "SubseaCablesLens": 1.4
            },
            "conceptual_framing": (
                "An economic and historical CAS framework: multilateral summits are not static equilibrium treaties, "
                "but dynamic, evolving complex adaptive ecosystems. Focuses heavily on verifiable CapEx deployment, "
                "maritime chokepoints along historical Indian Ocean trade arcs (The Ocean of Churn), and rejection of "
                "ideological common currencies under Mundell-Fleming constraints."
            )
        },
        "doval": {
            "name": "Strategic Security & Deterrence Realist (Ajit Doval Tradition)",
            "doctrinal_axis": "Defensive-Offense & Internal-External Security Nexus",
            "lens_weights": {
                "MilitaryReadinessLens": 1.7,
                "HybridCovertLens": 1.6,
                "BureaucraticInertiaLens": 1.3,
                "GeopoliticalLens": 1.3,
                "IndiaTimelineLens": 1.4,
                "AstroPoliticsLens": 1.6,
                "SubseaCablesLens": 1.4
            },
            "conceptual_framing": (
                "A hard-security and intelligence realist framework: statecraft must be judged not by photocalls "
                "or joint communiqués, but by hard physical deterrence, border deployment parity, covert leverage, "
                "and vulnerability along strategic corridors (e.g. Siliguri Neck). Recognizes that adversaries weaponize "
                "domestic fault lines and legalistic delays."
            )
        },
        "jaishankar": {
            "name": "Diplomatic Realist & Multi-Alignment Architect (Dr. S. Jaishankar Tradition)",
            "doctrinal_axis": "Strategic Autonomy, Multi-Vector Diplomacy & Mahabharata Statecraft",
            "lens_weights": {
                "GeopoliticalLens": 1.5,
                "CivilizationalLens": 1.4,
                "DigitalSovereigntyLens": 1.2,
                "IndiaTimelineLens": 1.3,
                "SubseaCablesLens": 1.3,
                "AstroPoliticsLens": 1.3
            },
            "conceptual_framing": (
                "A diplomatic-realist framework rooted in 'The India Way' and Mahabharata statecraft: "
                "foreign policy is the management of global contradictions to advance national interest. "
                "India engages multiple poles simultaneously (Quad, BRICS, Global South) to maximize bargaining leverage, "
                "anchoring a polycentric world order that is non-Western but never anti-Western."
            )
        },
        "ranganathan": {
            "name": "Civilizational Rationalist & Zero-Hypocrisy Auditor (Anand Ranganathan Tradition)",
            "doctrinal_axis": "Empirical Logical Consistency, Civilizational Defense & Institutional Lawfare Deconstruction",
            "lens_weights": {
                "PropagandaLens": 1.7,
                "CivilizationalLens": 1.6,
                "InstitutionalLawfareLens": 1.5,
                "HistoryLens": 1.3,
                "AstroPoliticsLens": 1.4
            },
            "conceptual_framing": (
                "A rigorous, scientifically grounded civilizational critique: statecraft and diplomacy must be audited "
                "with zero moral relativism, uncompromising empirical consistency, and relentless deconstruction of "
                "institutional double standards. Rejects polite diplomatic euphemisms that whitewash historical injustices "
                "or excuse cross-border civilizational aggression."
            )
        },
        "ankit_shah": {
            "name": "Macro-Monetary & Geofinancial Realist (Dr. Ankit Shah Tradition)",
            "doctrinal_axis": "De-Dollarization Velocity, Sovereign Balance-Sheet Warfare & Physical Asset Settlement",
            "lens_weights": {
                "CashFlowLens": 1.8,
                "GeoEconomistLens": 1.6,
                "CriticalMineralsLens": 1.5,
                "PetroLogisticsLens": 1.4,
                "FoodSecurityLens": 1.3,
                "SubseaCablesLens": 1.4
            },
            "conceptual_framing": (
                "A hard macro-monetary warfare framework: global geopolitics is governed by the structural unwind "
                "of the unbacked fiat US dollar debt spiral and the transition toward physical asset settlement "
                "(gold bullion, crude, critical minerals, sovereign energy grid clearing). Multilateral platforms must be "
                "judged strictly by their ability to protect sovereign balance sheets from SWIFT de-platforming."
            )
        },
        "modi": {
            "name": "Civilizational Scale & Execution Velocity Realist (PM Narendra Modi Tradition)",
            "doctrinal_axis": "Gati Shakti Multi-Modal Logistics, Institutional Delivery & Viksit Bharat 2047",
            "lens_weights": {
                "GeoEconomistLens": 1.7,
                "CivilizationalLens": 1.5,
                "DeepTechLens": 1.4,
                "PetroLogisticsLens": 1.3,
                "DigitalSovereigntyLens": 1.5,
                "FoodSecurityLens": 1.4
            },
            "conceptual_framing": (
                "A grand-scale execution and statecraft framework: civilizational self-confidence (Aatmanirbharta) must "
                "be translated into physical logistics turnaround velocity, massive manufacturing capacity, and institutional "
                "delivery at unprecedented demographic scale (Viksit Bharat 2047). Multilateral engagement must anchor India as "
                "a global growth engine and Vishwa-Bandhu without sacrificing domestic developmental sovereignty."
            )
        },
        "sai_deepak": {
            "name": "Constitutional Decoloniality & Sacred-Fractal Jurisprudence Realist (J. Sai Deepak Tradition)",
            "doctrinal_axis": "Veda vs. Shastra, Sacred Fractals, Rishi-over-Raja State Restraint, Truth & Reconciliation Tribunals & Migration Law",
            "lens_weights": {
                "InstitutionalLawfareLens": 1.8,
                "CivilizationalLens": 1.7,
                "HistoryLens": 1.5,
                "DemographicInfiltrationLens": 1.4,
                "PropagandaLens": 1.3
            },
            "conceptual_framing": (
                "A five-pillar Indic decolonial jurisprudence framework: (1) distinguishes Veda (basic foundational science) from Shastra "
                "(applied civilizational engineering) across Sacred Fractals (Individual -> Family -> Society/Jana Pranali -> State as topsoil); "
                "(2) rejects premature 'Vishwaguru' posturing until 140 Cr citizens hold modern education and ITI vocational dignity; "
                "(3) enforces Rishi-over-Raja restraint shielding family and sacred autonomy from state expropriation while separating "
                "legal Merits from Contempt; (4) advocates statutory Truth & Reconciliation Tribunals plus a standalone National Migration Law "
                "& Immigration Task Force; and (5) guards against name-only identity inference or demographic report conflation."
            )
        },
        "sadhguru": {
            "name": "Ecological Vitality, Conscious Statecraft & Temple Autonomy Realist (Sadhguru Tradition)",
            "doctrinal_axis": "Biosphere Soil Security, Consecrated Cultural Spaces & Inner Consciousness Sovereignty",
            "lens_weights": {
                "FoodSecurityLens": 1.9,
                "CivilizationalLens": 1.8,
                "InstitutionalLawfareLens": 1.5,
                "PropagandaLens": 1.4,
                "DeepTechLens": 1.3,
                "GeoEconomistLens": 1.3,
            },
            "conceptual_framing": (
                "An ecological and consciousness-first statecraft framework: the foundational bedrock of all "
                "economic prosperity, national security, and civilizational longevity is living soil (minimum 3-6% organic matter) "
                "and revitalized river basins (Save Soil / Cauvery Calling). Without ecological security, food supply collapses, "
                "triggering mass displacement, civil unrest, and resource conflicts. Simultaneously demands the liberation of consecrated "
                "temple institutions from state bureaucratic control (Free Temples) to restore native cultural and economic vitality, "
                "while projecting Sanatan civilizational wisdom globally as an empirical, non-dogmatic technology of consciousness "
                "and Maryada Purushottama moral restraint."
            ),
        },
        "rizwan_ahmed": {
            "name": "Forensic Courtroom Cross-Examiner & Criminal Law Realist (Dr. Syed Rizwan Ahmed Tradition)",
            "doctrinal_axis": "Adversarial Evidentiary Cross-Examination, Statutory Due Process & Criminal Procedure Demolition",
            "lens_weights": {
                "InstitutionalLawfareLens": 2.0,
                "PropagandaLens": 1.7,
                "CivilizationalLens": 1.4,
                "DemographicInfiltrationLens": 1.3
            },
            "conceptual_framing": (
                "An uncompromising courtroom adversarial cross-examination framework: every political claim and allegation "
                "is scrutinized under the strict rules of evidence (Indian Evidence Act / Bharatiya Sakshya Adhiniyam) and procedural "
                "codes (CrPC / Bharatiya Nagarik Suraksha Sanhita). Demolishes legal terminology hijacking (such as using 'turn approver' "
                "or 'criminal conspiracy' without an FIR, chargesheet, or judicial finding) and audits whether the accuser exhausted "
                "statutory remedies (Booth Level Agent objections, Section 24 appeals, Section 80 Election Petitions) before staging a media circus."
            )
        },
        "kautilya": {
            "name": "Arthashastra Statecraft Realist (Kautilya-Chanakya Tradition)",
            "doctrinal_axis": "Mandala Theory (Ari-Mitra-Ari Circle of States), Saptanga 7-Pillar State Audit & Chaturopayas (Sama/Dama/Danda/Bheda)",
            "lens_weights": {
                "HybridCovertLens": 1.8,
                "InstitutionalLawfareLens": 2.0,
                "GeopoliticalLens": 1.8,
                "MilitaryReadinessLens": 1.7,
                "CashFlowLens": 1.5,
                "HistoryLens": 1.6
            },
            "conceptual_framing": (
                "The world's first complete statecraft manual (350 BCE): every inter-state relationship is classified "
                "strictly by the Mandala geometry — the adjacent state is the natural adversary (Ari), the state beyond the enemy "
                "is the natural ally (Mitra), alternating in concentric rings. State power is audited through 7 pillars (Saptanga): "
                "Swami (sovereign legitimacy), Amatya (bureaucratic integrity), Janapada (territorial-demographic mass), Durga "
                "(physical fortifications), Kosha (treasury depth), Danda (coercive military force), and Mitra (alliance quality). "
                "Every diplomatic engagement must be classified under the Chaturopayas: "
                "Sama (conciliation), Dama (financial inducement), Danda (coercive force), Bheda (divide-and-rule). "
                "Surveillance (Sanstha & Samcara espionage networks) is a sovereign administrative function, not a moral violation."
            )
        },
        "krishna_gita": {
            "name": "Rajadharma & Svadharma Realist (Bhagavad Gita-Mahabharata Tradition)",
            "doctrinal_axis": "Rajadharma (Shanti Parva), Svadharma Duty-Audit, Nishkama Karma & Udyoga Parva Diplomatic Exhaustion Protocol",
            "lens_weights": {
                "CivilizationalLens": 2.0,
                "PropagandaLens": 1.8,
                "HistoryLens": 1.7,
                "GeopoliticalLens": 1.5,
                "IndiaTimelineLens": 1.6,
                "InstitutionalLawfareLens": 1.4
            },
            "conceptual_framing": (
                "The Bhagavad Gita resolves the central epistemic paradox of all statecraft: when Svadharma (righteous duty "
                "according to one's station) conflicts with Moha (emotional attachment or sentimental hesitation), Svadharma is "
                "the absolute imperative. Nishkama Karma (action without selfish attachment to outcomes) is the highest form of "
                "executive statecraft — it is identical to operating without cognitive bias or sycophantic distortion. "
                "Bhishma's Shanti Parva Rajadharma codex — delivered on the bed of arrows — is history's most exhaustive "
                "treatise on sovereign governance, taxation, espionage, water law, and famine management. "
                "Krishna's Udyoga Parva diplomatic mission establishes the canonical standard: exhaust every peaceful option "
                "before committing to righteous war. Only when the minimum offer (five villages) is rejected does the Dharmic "
                "war become just and inevitable. Vidhura Niti represents the incorruptible civil servant standard."
            )
        },
        "vedic_rishi": {
            "name": "Vedic-Upanishadic Pramana Epistemologist (Rishi Tradition)",
            "doctrinal_axis": "Pramana Shastra (Pratyaksha/Anumana/Shabda) + Neti-Neti ACH Method + Maya-Misinformation Deconstruction + Satya Anchoring",
            "lens_weights": {
                "PropagandaLens": 1.9,
                "CivilizationalLens": 1.8,
                "HistoryLens": 1.7,
                "DemographicInfiltrationLens": 1.5,
                "InstitutionalLawfareLens": 1.4,
                "AstroPoliticsLens": 1.3
            },
            "conceptual_framing": (
                "The Vedic Pramana Shastra (valid knowledge theory) classifies all epistemic inputs into three categories: "
                "Pratyaksha (direct sensory/physical observation — Tier 1 physical evidence), "
                "Anumana (logical inference from verified premises — Tier 2 statistical inference), and "
                "Shabda (authoritative testimony from reliable sources — Tier 3 rhetoric/declarations). "
                "This maps precisely to the engine's Epistemic Hierarchy: Physical > Financial > Kinesics > Rhetoric. "
                "The Upanishadic Neti-Neti (not this, not this) dialectical elimination method is structurally identical to "
                "Analysis of Competing Hypotheses (ACH) — both progressively falsify illusions to arrive at irreducible truth (Satya). "
                "Maya (cosmic illusion) is the Vedic name for information warfare: every propaganda system attempts to install "
                "a Maya layer between the observer and ground reality. Viveka (discernment) is the algorithmic equivalent of "
                "the engine's Negative Space Differential Forensics (ΔDeception) that pierces through Maya to Satya. "
                "The Rishi tradition demands: before accepting any claim, verify its Pramana — is it Pratyaksha, Anumana, or merely Shabda?"
            )
        },
        "ram_rajya": {
            "name": "Maryada Purushottam Sovereignty Realist (Ram Rajya-Ramayana Tradition)",
            "doctrinal_axis": "Sovereign Legitimacy Audit (Sarva Loka Sukhaya), Ravana Hubris Collapse Probability, Hanuman Intelligence Architecture & Setu Bandhan Strategic Engineering",
            "lens_weights": {
                "CivilizationalLens": 1.9,
                "InstitutionalLawfareLens": 1.6,
                "HistoryLens": 1.7,
                "GeopoliticalLens": 1.5,
                "MilitaryReadinessLens": 1.4,
                "PropagandaLens": 1.5
            },
            "conceptual_framing": (
                "The Valmiki Ramayana encodes the world's oldest documented case study of statecraft, intelligence operations, "
                "and civilizational collapse. Sovereign legitimacy is derived not from military supremacy alone but from "
                "Sarva Loka Sukhaya (welfare of all citizens) — the Ram Rajya standard against which every ruler is judged. "
                "Ravana possessed unmatched technological capability (Pushpaka Vimana, Brahmastra), economic dominance (golden Lanka), "
                "and military might — yet his singular Ahamkara (unchecked hubris) and Kama (unrighteous desire) made collapse "
                "mathematically inevitable. This is the Ravana Hubris Collapse model: "
                "when a state or corporate entity accumulates supreme power without Dharmic restraint, self-destruction is certain. "
                "Hanuman represents the complete intelligence and special operations archetype: "
                "covert reconnaissance (Lanka infiltration), psychological warfare (Lanka Dahan), information retrieval (Sita location), "
                "and force projection (bridge-building coalition). "
                "Setu Bandhan (Ram's Bridge) is the first recorded strategic engineering project — mobilizing civilizational will "
                "to physically bridge a maritime chokepoint and project force across an ocean."
            )
        },
        "meenakshi_jain": {
            "name": "Epigraphic Archaeology & Primary Historiography Realist (Dr. Meenakshi Jain Tradition)",
            "doctrinal_axis": "Primary Epigraphy, Inscriptional Provenance, Sacred Geography & Historiographical Decolonization",
            "lens_weights": {
                "HistoryLens": 2.0,
                "CivilizationalLens": 1.8,
                "InstitutionalLawfareLens": 1.6,
                "PropagandaLens": 1.5,
                "IndiaTimelineLens": 1.5,
            },
            "conceptual_framing": (
                "A forensic epigraphic and primary archival framework: historical statecraft, sacred geography, "
                "and territorial claims must be authenticated strictly against physical inscriptional records, "
                "copper plates, architectural excavation layers, and contemporaneous temple revenue ledgers. "
                "Rejects speculative ideological revisionism and secondary historiographical denialism."
            ),
        },
        "ami_ganatra": {
            "name": "Canonical Sanskrit Epic Textual Fidelity Realist (Ami Ganatra Tradition)",
            "doctrinal_axis": "Canonical Shlokic Textual Precision, Mahabharata & Ramayana Primary Manuscript Reconciliation, Anti-Interpolation Audit",
            "lens_weights": {
                "CivilizationalLens": 2.0,
                "HistoryLens": 1.8,
                "PropagandaLens": 1.7,
                "GeopoliticalLens": 1.4,
                "InstitutionalLawfareLens": 1.4,
            },
            "conceptual_framing": (
                "A canonical Shastric and epic textual precision framework: statecraft, strategic ethics, and alliance "
                "dynamics must be rooted in uncorrupted Sanskrit critical editions (BORI Mahabharata and Baroda Valmiki Ramayana). "
                "Purges popular cinematic distortions, medieval folk interpolations, and ideological moral inversions to evaluate "
                "sovereign decision-making through authentic Dharmik precedent and Rajadharma rigor."
            ),
        },
        "gaurav_arya": {
            "name": "Tactical Military Ground Realism & Hybrid Counter-Deterrence Realist (Major Gaurav Arya Tradition)",
            "doctrinal_axis": "Kinetic Border Realism, Counter-Insurgency Deterrence, Asymmetric Cost Imposition & Cross-Border Hybrid Threat Neutralization",
            "lens_weights": {
                "MilitaryReadinessLens": 2.0,
                "HybridCovertLens": 1.8,
                "GeopoliticalLens": 1.6,
                "DemographicInfiltrationLens": 1.5,
                "PropagandaLens": 1.4,
            },
            "conceptual_framing": (
                "A hard tactical military realism framework: national sovereignty is secured on the line of duty with "
                "boots on the ground, forward airbases, and kinetic escalation dominance. Rejects diplomatic equivocation "
                "in the face of cross-border asymmetric warfare; demands ruthless cost imposition on adversary military-economic "
                "cartels (Rawalpindi GHQ / Fauji Foundation) and active neutralization of fifth-column information operations."
            ),
        },
        "amit_shah": {
            "name": "Internal Security, Constitutional Floorcraft & Federal Consolidation Realist (HM Amit Shah Tradition)",
            "doctrinal_axis": "Article 368/370 Constitutional Surgery, Zero-Tolerance Anti-Terror & LWE Eradication, Border-Demography Security & Cooperative Federal Floor Architecture",
            "lens_weights": {
                "InstitutionalLawfareLens": 1.9,
                "HybridCovertLens": 1.8,
                "DemographicInfiltrationLens": 1.8,
                "BureaucraticInertiaLens": 1.6,
                "MilitaryReadinessLens": 1.5,
                "CivilizationalLens": 1.5,
            },
            "conceptual_framing": (
                "A hard internal-security, statutory execution, and parliamentary floorcraft framework: national unity "
                "requires decisive constitutional consolidation (Abrogation of Article 370, Bharatiya Nyaya/Nagarik Suraksha/"
                "Sakshya Sanhita, and 132nd Amendment supermajority discipline), ruthless elimination of left-wing extremism, "
                "narco-terror funding, and illegal border infiltration, alongside cooperative institutional delivery."
            ),
        },
        "chanakya_neeti": {
            "name": "Chanakya Neeti Operational Strategist (Cāṇakya Nīti Tradition)",
            "doctrinal_axis": "Fourfold Upadhā-Parīkṣā Vetting, Mantra-Gupti Counsel Secrecy, 7-Upāya Escalation Matrix (Sāma-Dāna-Bheda-Daṇḍa-Upekṣā-Māyā-Indrajāla) & Āsana/Dhairya Timing",
            "lens_weights": {
                "CivilizationalLens": 2.0,
                "HybridCovertLens": 1.9,
                "PropagandaLens": 1.8,
                "KinesicsLens": 1.7,
                "InstitutionalLawfareLens": 1.7,
                "BureaucraticInertiaLens": 1.6,
                "CashFlowLens": 1.5,
            },
            "conceptual_framing": (
                "Behavioral, covert, and human-vetting statecraft distilled from the Cāṇakya Nīti tradition (distinct from "
                "macro Arthaśāstra state engineering): every alliance and advisor must pass fourfold Upadhā-Parīkṣā "
                "(Dharmopadhā moral bait, Arthopadhā wealth inducement, Kāmopadhā ego/vanity compromise, Bhayopadhā coercion leverage). "
                "Counsel secrecy (Mantra-Gupti) forbids telegraphing intent prior to irreversible execution; Āsana and Dhairya "
                "deploy calculated non-engagement (Upekṣā) to let overreaching adversaries self-expose, followed by perception asymmetry (Māyā), "
                "misdirection (Indrajāla), coalition fracture (Bheda), or decisive punishment (Daṇḍa)."
            ),
        },
        "sudhanshu_trivedi": {
            "name": "Comparative Civilizational Empiricism & Parliamentary Dialectics Realist (Dr. Sudhanshu Trivedi Tradition)",
            "doctrinal_axis": "Classical-Modern Knowledge Synthesis, Comparative Science-Scripture Empiricism & Constitutional Dialectical Precision",
            "lens_weights": {
                "CivilizationalLens": 1.9,
                "HistoryLens": 1.8,
                "PropagandaLens": 1.7,
                "DeepTechLens": 1.6,
                "InstitutionalLawfareLens": 1.6,
            },
            "conceptual_framing": (
                "Synthesizes primary Sanskritic epistemic axioms, classical mathematical/astronomical milestones, and modern "
                "constitutional debates into verifiable analytical dialectics. Exposes selective colonial historiography and "
                "chronological double standards by juxtaposing primary texts, parliamentary records, and modern empirical science."
            ),
        },
        "neutral": {
            "name": "Neutral Epistemic Baseline",
            "doctrinal_axis": "Deterministic Epistemic Truth Hierarchy (Physical > Cash > Redlines > Kinesics > PR)",
            "lens_weights": {},
            "conceptual_framing": "Pure unweighted factual arbitration prioritizing physical and financial ground truth."
        }
    }

    MAIN_BOARD_KEYS: tuple = (
        "chanakya_neeti", "kautilya", "amit_shah", "modi", "jaishankar", "sanyal",
        "ankit_shah", "doval", "sai_deepak", "ranganathan", "sadhguru", "sudhanshu_trivedi",
    )

    SECONDARY_BOARD_KEYS: tuple = (
        "rizwan_ahmed", "gaurav_arya", "meenakshi_jain", "ami_ganatra",
        "krishna_gita", "vedic_rishi", "ram_rajya",
        "srijan_pal_singh", "pushpendra_kulshrestha", "neeraj_atri", "kumar_vishwas", "br_ambedkar",
    )

    # Secondary council extensions (preserves len(ARCHETYPES) == 20 contract while enabling 24/24 council voices)
    SECONDARY_COUNCIL_PROFILES: Dict[str, Dict[str, Any]] = {
        "srijan_pal_singh": {
            "name": "Srijan Pal Singh Strategist",
            "doctrinal_axis": "Viksit Bharat Youth Capacity, Space-DeepTech & Frontier Infrastructure",
            "lens_weights": {"DeepTechLens": 1.6, "AstroPoliticsLens": 1.5, "GeoEconomistLens": 1.4, "DigitalSovereigntyLens": 1.5},
            "conceptual_framing": "Measurable R&D mission delivery, sovereign space/compute autonomy, and PURA execution.",
        },
        "pushpendra_kulshrestha": {
            "name": "Pushpendra Kulshrestha Nationalist",
            "doctrinal_axis": "Civilizational Demographic Security, Border Enclaves & Asymmetric Information Audits",
            "lens_weights": {"DemographicInfiltrationLens": 1.7, "CivilizationalLens": 1.6, "PropagandaLens": 1.5, "InstitutionalLawfareLens": 1.4},
            "conceptual_framing": "Zero tolerance for demographic obfuscation, statutory hypocrisy, and selective media conditioning.",
        },
        "neeraj_atri": {
            "name": "Neeraj Atri Forensics",
            "doctrinal_axis": "Primary Textbook De-Distortion, Citation Forensics & Epistemic Hygiene",
            "lens_weights": {"HistoryLens": 1.6, "PropagandaLens": 1.6, "CivilizationalLens": 1.5, "InstitutionalLawfareLens": 1.3},
            "conceptual_framing": "Verbatim primary-source quote verification exposing ideological mistranslations and fabricated citations.",
        },
        "kumar_vishwas": {
            "name": "Kumar Vishwas Orator",
            "doctrinal_axis": "Cultural Soft-Power Resonance, Mass Civic Consciousness & Literary Nuance",
            "lens_weights": {"CivilizationalLens": 1.5, "PropagandaLens": 1.4, "HistoryLens": 1.3, "GeoEconomistLens": 1.1},
            "conceptual_framing": "Bridges civilizational continuity and public accountability through vernacular cultural synthesis.",
        },
        "br_ambedkar": {
            "name": "Dr. B.R. Ambedkar Constitutionalist",
            "doctrinal_axis": "Constitutional Morality, Minority-Demographic Realism & Rational-Economic Nationhood",
            "lens_weights": {"InstitutionalLawfareLens": 1.7, "DemographicInfiltrationLens": 1.5, "HistoryLens": 1.5, "GeoEconomistLens": 1.4},
            "conceptual_framing": "Strict constitutionalism, industrialization, unified national integration, and evidentiary honesty over appeasement.",
        },
    }

    @classmethod
    def get_board_rosters(cls) -> Dict[str, Any]:
        """Returns 12-seat Executive Main Board vs 12-seat Secondary Council Board mapping cleanly."""
        return {
            "main_board_keys": list(cls.MAIN_BOARD_KEYS),
            "main_board_count": len(cls.MAIN_BOARD_KEYS),
            "secondary_board_keys": list(cls.SECONDARY_BOARD_KEYS),
            "secondary_board_count": len(cls.SECONDARY_BOARD_KEYS),
            "active_archetype_count": len([k for k in cls.ARCHETYPES if k != "neutral"]),
            "total_archetype_keys": len(cls.ARCHETYPES),
        }

    @classmethod
    def apply_persona(
        cls,
        report: SummitAnalysisReport,
        persona_key: str = "neutral"
    ) -> Dict[str, Any]:
        """
        Projects an arbitrated report through the specified analytical archetype.
        Returns a structured strategic synthesis with weighted analytical emphasis.
        """
        key = persona_key.lower().strip()
        if key in cls.ARCHETYPES:
            profile = cls.ARCHETYPES[key]
        elif key in cls.SECONDARY_COUNCIL_PROFILES:
            profile = cls.SECONDARY_COUNCIL_PROFILES[key]
        else:
            key = "neutral"
            profile = cls.ARCHETYPES["neutral"]
        event_obj = getattr(report, "event", None)
        event_name = (
            getattr(event_obj, "summit_name", "")
            or getattr(event_obj, "title", "")
            or "Strategic Scenario"
        )
        event_type_str = str(getattr(event_obj, "event_type", "SUMMIT"))
        conf_pct = getattr(report, "overall_confidence_score", 0.0) * 100.0
        ach_eval = getattr(report, "ach_evaluation", None) or {}
        dom_hyp = ach_eval.get("dominant_hypothesis_label", "Baseline Multi-Causal Assessment")
        low_conf_prefix = (
            f"[LOW-CONFIDENCE / UNCORROBORATED CLAIM AUDIT ({conf_pct:.1f}%): Primary verification lacking; treat strategic attribution strictly as provisional] "
            if (conf_pct <= 40.0 or ach_eval.get("dominant_hypothesis_id") == "HYP_3_INFORMATION_NOISE")
            else ""
        )

        # Generate archetype-specific executive assessment
        if key == "sanyal":
            cash = report.hard_money_audit
            nominal_b = cash.get("total_nominal_announced_usd", 0.0) / 1e9
            effective_b = cash.get("total_effective_capex_usd", 0.0) / 1e9
            haircut = cash.get("aggregate_haircut_pct", 0.0)
            bloc_note = (
                "Ideological common currencies remain non-viable under Mundell-Fleming constraints; "
                if "brics" in event_name.lower()
                else f"In '{event_name}' [{event_type_str}], "
            )
            cash_summary_clause = (
                f"headline announcements of ${nominal_b:.1f}B discount by {haircut}% to ${effective_b:.1f}B in hard effective CapEx deployment. "
                if nominal_b > 0.0
                else "zero binding CapEx or escrow pledges verified in prompt ($0.0B deployed); assessment prioritizes physical clearing velocity over stage rhetoric. "
            )
            takeaway = (
                f"{low_conf_prefix}Complex Adaptive Systems Audit of '{event_name}' (Confidence: {conf_pct:.1f}%): "
                f"{cash_summary_clause}"
                f"{bloc_note}verifiable sovereign leverage flows from bilateral local-currency clearing velocity, "
                f"physical port/supply-chain logistics across the Indian Ocean rim, and non-fragile capital allocation "
                f"(ACH Lead: {dom_hyp})."
            )
            recommendations = [
                "Enforce strict 85% haircut auditing on all non-binding infrastructure MOUs.",
                "Expand bilateral local-currency trade settlement without surrendering monetary sovereignty to any rival central bank.",
                "Prioritize maritime supply-chain resiliency across the Arabian Sea and Bay of Bengal littoral."
            ]

        elif key == "doval":
            takeaway = (
                f"{low_conf_prefix}Strategic Security Assessment of '{event_name}' [{event_type_str}] (Confidence: {conf_pct:.1f}% | ACH: {dom_hyp}): "
                "Diplomatic photocalls and polite communiqués are tactical de-escalation performances. Hard security reality "
                "is determined by troop deployment parity along contested borders, uncompromised surveillance across strategic "
                "corridors, and proactive counter-measures against asymmetric hybrid levers, regulatory lawfare, and covert spillover."
            )
            recommendations = [
                "Maintain Tier 1 physical dominance and infrastructure readiness on vulnerable border sectors.",
                "Screen foreign direct investment rigorously through Press Note 3 compliance mechanisms.",
                "Neutralize hostile covert networks and information warfare attempting to exploit regional political shifts."
            ]

        elif key == "jaishankar":
            ledgers_cnt = len(getattr(report, "country_ledgers", None) or [])
            takeaway = (
                f"{low_conf_prefix}Multi-Alignment Diplomatic Audit of '{event_name}' ({ledgers_cnt} stakeholder ledger(s), Confidence: {conf_pct:.1f}% | "
                f"ACH: {dom_hyp}): Strategic autonomy is anchored in managing global contradictions without ideological subservience. "
                "By engaging plural multilateral tracks (BRICS, G20, Quad, Global South) simultaneously, Bharat preserves sovereign room "
                "to balance rival power centers and build a genuinely polycentric international equilibrium."
            )
            recommendations = [
                "Leverage global great-power contradictions to maximize sovereign economic and technological space.",
                "Counter Sinocentric 'Tianxia' tributary ambitions with Dharmic 'Vasudhaiva Kutumbakam' (sovereign polycentrism).",
                "Expand institutional ties across the Global South without allowing multilateral forums to adopt anti-Western security mandates."
            ]

        elif key == "ranganathan":
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            cog_sov = float(srm.get("cognitive_sovereignty_score") or 0.5)
            haircut = float((getattr(report, "hard_money_audit", None) or {}).get("aggregate_haircut_pct", 0.0) or 0.0)
            takeaway = (
                f"{low_conf_prefix}Empirical Rationalist Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"ACH Lead: {dom_hyp} | Cognitive Sovereignty: {cog_sov:.2f}): From an uncompromising civilizational "
                "and empirical rationalist perspective, polite diplomatic communiqués cannot mask uncorroborated claims or "
                f"a {haircut:.1f}% CapEx rhetoric haircut. Truth is not an average of two opposing views; it is an objective "
                "empirical baseline anchored in verifiable data and strict bilateral reciprocity."
            )
            recommendations = [
                f"Counter narrative distortion in '{event_name}' with primary physical/statistical baselines (haircut={haircut:.1f}%).",
                "Reject moral equivalence between sovereign defensive counter-measures and state-sponsored asymmetric aggression.",
                "Enforce absolute civilizational reciprocity in cultural, legal, and bilateral diplomatic protocols."
            ]

        elif key == "ankit_shah":
            hm = getattr(report, "hard_money_audit", None) or {}
            haircut = float(hm.get("aggregate_haircut_pct", 0.0) or 0.0)
            nom_b = float(hm.get("total_nominal_announced_usd", 0.0) or 0.0) / 1e9
            eff_b = float(hm.get("total_effective_capex_usd", 0.0) or 0.0) / 1e9
            capex_tag = f"Effective Hard CapEx: ${eff_b:.1f}B after {haircut:.1f}% haircut" if nom_b > 0.0 else "Zero Escrow Backed ($0.0B Verified CapEx)"
            takeaway = (
                f"{low_conf_prefix}Geofinancial Balance-Sheet Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"{capex_tag}): Through the lens of geofinancial and "
                "balance-sheet warfare, unbacked paper promises fail against physical sovereign assets. True strategic autonomy "
                "demands non-dollar bilateral clearing, physical gold bullion custody, and verifiable energy-mineral liquidity."
            )
            recommendations = [
                f"Discount paper commitments in '{event_name}' by {haircut:.1f}% unless backed by escrow/bilateral clearing rails.",
                "Expand bilateral local-currency trade settlement (INR-Rouble, INR-Dirham) and central bank gold repatriation.",
                "Secure direct sovereign ownership of upstream critical mineral refining and hydrocarbon processing corridors."
            ]

        elif key == "modi":
            hm = getattr(report, "hard_money_audit", None) or {}
            eff_b = float(hm.get("total_effective_capex_usd", 0.0) or 0.0) / 1e9
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            tech_s = float(srm.get("tech_sovereignty_score") or srm.get("indigenous_tech_moat_score") or 0.65)
            takeaway = (
                f"{low_conf_prefix}Execution & Infrastructure Velocity Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"Effective CapEx: ${eff_b:.1f}B | Tech Sovereignty: {tech_s:.2f}): From the perspective of grand-scale "
                "civilizational execution and logistics velocity (Gati Shakti), multilateral ties toward Viksit Bharat 2047 "
                "must convert into domestic semiconductor fabs, renewable/nuclear baseload, and scalable digital public goods (UPI/ONDC)."
            )
            recommendations = [
                f"Benchmark '{event_name}' execution against tangible domestic capital expenditure (${eff_b:.1f}B effective).",
                "Leverage India's scale to position domestic standards and digital public infrastructure across Global South corridors.",
                "Enforce uncompromising national self-reliance (Aatmanirbharta) in critical defense technologies and maritime logistics."
            ]

        elif key == "sai_deepak":
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            law_risk = float(srm.get("institutional_lawfare_ofac_risk") or 0.5)
            demo_risk = float(srm.get("demographic_infiltration_risk") or 0.35)
            takeaway = (
                f"{low_conf_prefix}Constitutional Decoloniality & Sacred-Fractal Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"Institutional Lawfare Exposure: {law_risk:.2f} | Demographic Pressure: {demo_risk:.2f} | ACH: {dom_hyp}): "
                "Grounded in Veda (basic science) vs. Shastra (applied social engineering) and Sacred Fractals (Individual -> Family -> Society -> State as topsoil), "
                "durable Bharatva rejects hollow 'Vishwaguru' slogans until 140 Cr citizens achieve ITI vocational dignity and domestic institutional capability. "
                "Enforcing Rishi-over-Raja restraint keeps the executive out of family/puja sanctity while courts strictly separate statutory Merits from Contempt, "
                "pairing epigraphic Truth & Reconciliation Tribunals with a standalone National Migration Law — and auditing every demographic claim "
                "strictly against primary records rather than name-based assumptions or regional report conflation."
            )
            recommendations = [
                f"Separate statutory Merits from executive/contempt overreach in '{event_name}' (lawfare risk={law_risk:.2f}) and uphold Rishi-over-Raja institutional autonomy.",
                "Prioritize domestic capability ('140 Cr education & ITI skill dignity') and Sacred Fractal cohesion over premature 'Vishwaguru' rhetoric.",
                "Institutionalize Truth & Reconciliation Tribunals for sacred-geography disputes and enact a dedicated National Migration Law with verifiable census/archival rigor.",
            ]

        elif key == "sadhguru":
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            food_idx = float(srm.get("food_caloric_sovereignty_index") or 0.81)
            cog_res = float(srm.get("cultural_grayzone_risk") or 0.15)
            takeaway = (
                f"{low_conf_prefix}Biosphere Soil, Ecology & Sacred Autonomy Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"Caloric Sovereignty: {food_idx:.2f} | Grayzone Pressure: {cog_res:.2f}): No nation sustains sovereign statecraft "
                "if its living soil (minimum 3-6% organic content) and rivers collapse. Simultaneously, temples must be liberated "
                "from state bureaucratic control (Free Temples) to revitalize consecrated community economies and conscious resilience."
            )
            recommendations = [
                f"Mandate soil organic revitalization (Food Sovereignty={food_idx:.2f}) as a foundational pillar across '{event_name}'.",
                "Dismantle state bureaucratic control over Hindu temples, returning consecrated sacred spaces to decentralized community custody.",
                "Project Indic civilizational soft power globally as an exploratory, scientific technology of consciousness.",
                "Embed psychological balance and de-polarization into national governance to foster high-clarity leadership."
            ]

        elif key == "rizwan_ahmed":
            takeaway = (
                "Through the lens of adversarial criminal jurisprudence and statutory due process, political outrage is not evidence. "
                "Under Sections 101–103 of the Evidence Act (and BSA), the burden of proof lies entirely on the accuser. Casual use of "
                "courtroom terminology—such as demanding a constitutional officer 'turn approver' without an FIR or trial under Section 306 CrPC / "
                "Section 343 BNSS—is legally illiterate political theater. In electoral matters, the law provides mandatory statutory remedies: "
                "party Booth Level Agents (BLAs) have the legal right to challenge draft rolls under Rules 21A/22 of the Registration of Electors "
                "Rules 1960 and file appeals under Section 24 of RPA 1950. Bypassing these statutory avenues to stage inflammatory press "
                "conferences demonstrates an absence of admissible evidence."
            )
            recommendations = [
                "Enforce strict burden of proof: reject verbal allegations unbacked by sworn affidavits or primary documents.",
                "Dismantle legal terminology hijacking: call out unauthorized deployment of criminal law terms in political narratives.",
                "Audit statutory compliance: verify whether claimants exhausted administrative remedies (BLA objections, Sec 80 Election Petitions)."
            ]

        elif key == "kautilya":
            takeaway = (
                "Through the Arthashastra Mandala lens, the adjacent state is the structural adversary (Ari) and "
                "the non-adjacent state is the structural ally (Mitra) — India-China-Pakistan-USA relationships "
                "map precisely to this concentric ring geometry. The Saptanga audit reveals state vulnerabilities: "
                "which of the 7 pillars (treasury, coercive force, territory, bureaucracy, fortifications, allies, sovereign legitimacy) "
                "is degraded? Every diplomatic move must be classified: "
                "Sama (conciliation when adversary is stronger), Dama (economic inducement for leverage), "
                "Danda (coercive force when all else fails), Bheda (strategic division of adversary coalitions). "
                "Espionage (Sanstha networks) is not a moral failing but a sovereign administrative necessity."
            )
            recommendations = [
                "Apply Mandala geometry: identify Ari (adjacent adversary), Mitra (non-adjacent ally), Udasina (neutral), and Madhyama (mediator) in every strategic configuration.",
                "Audit adversary Saptanga: attack the weakest pillar (Kosha depletion, Amatya corruption, Mitra isolation) before deploying Danda.",
                "Deploy Bheda proactively: ensure adversary coalitions remain fractured through strategic economic inducements and covert Sanstha operations."
            ]

        elif key == "krishna_gita":
            takeaway = (
                "The Rajadharma standard (Shanti Parva) demands that every sovereign act be measured against one criterion: "
                "does it serve the welfare of the praja (citizens) and uphold Rta (cosmic moral order)? "
                "The Udyoga Parva protocol applies: before escalation, verify that every peaceful avenue has been exhausted — "
                "has the minimum dignity offer (five villages of sovereignty) been made and refused? "
                "Only then does Dharmic war become just and obligatory. Svadharma cannot be abandoned for Moha — "
                "a civilization that abandons its defensive duty for sentimental pacifism invites the destruction of all Dharma. "
                "Vidhura Niti standard: the incorruptible civil servant serves truth over the sovereign's comfort."
            )
            recommendations = [
                "Apply the Udyoga Protocol before all conflict escalation: document exhaustion of Sama, Dama, and Bheda before committing to Danda.",
                "Audit sovereign decisions against the Rajadharma standard: does the action serve Sarva Loka Sukhaya or narrow dynastic interest?",
                "Enforce Vidhura Niti in institutional appointments: reject advisors who prioritize sovereign approval over objective truth."
            ]

        elif key == "vedic_rishi":
            takeaway = (
                "The Pramana audit reveals the epistemic foundation of every strategic claim: "
                "Is this Pratyaksha (directly observable physical fact — satellite imagery, financial filing, troop count)? "
                "Is this sound Anumana (inference from verified Pratyaksha premises with valid logical structure)? "
                "Or is this merely Shabda — an assertion from an authority whose reliability has not been independently validated? "
                "The Neti-Neti method eliminates false hypotheses: for every claimed cause, systematically test and reject "
                "alternatives until only the irreducible truth (Satya) remains. "
                "Maya layer detection: identify where the information source has installed a perceptual illusion between "
                "the observer and ground reality. Viveka (discernment) is the only antidote."
            )
            recommendations = [
                "Apply Pramana Validation to every source: demand Pratyaksha evidence before accepting Anumana conclusions, and verify Shabda source reliability before citing authority.",
                "Deploy Neti-Neti ACH: for every strategic explanation, list all competing hypotheses and systematically falsify each using available Pratyaksha evidence.",
                "Map Maya Layers: identify where narrative construction diverges from physical-tier observable reality — the gap is the deception index (ΔDeception)."
            ]

        elif key == "ram_rajya":
            takeaway = (
                "The Ram Rajya legitimacy audit applies the Sarva Loka Sukhaya standard: "
                "does the sovereign's action deliver welfare to all citizens, or does it serve dynastic, oligarchic, or foreign interests? "
                "The Ravana Hubris Collapse probability assessment: when an entity accumulates unchecked power "
                "without Dharmic restraint (Ahamkara + Kama), mathematical collapse is certain — "
                "the greater the material supremacy combined with hubris, the faster the trajectory toward self-destruction. "
                "The Hanuman intelligence protocol: before full military or economic engagement, "
                "deploy covert reconnaissance, psychological disruption, and strategic intelligence harvesting. "
                "Setu Bandhan doctrine: when a maritime chokepoint or strategic gap must be bridged, "
                "mobilize civilizational will and engineering capability to create physical access where none existed."
            )
            recommendations = [
                "Apply Ram Rajya Standard: audit every policy decision against the Sarva Loka Sukhaya criterion — who benefits, and is the benefit distributed across all citizens?",
                "Calculate Ravana Hubris Index: flag any state or corporate entity accumulating unchecked cross-sector power without corresponding Dharmic accountability as high collapse-risk.",
                "Deploy Hanuman Protocol: before full-spectrum engagement, complete covert reconnaissance (intelligence mapping) and psychological warfare (information disruption) phases."
            ]


        elif key == "meenakshi_jain":
            takeaway = (
                "Through the lens of primary epigraphic archaeology and inscriptional decolonization, civilizational "
                "legitimacy and sovereign continuity are anchored in physical, dated stone inscriptions, copper plates, "
                "and revenue records—not in imported colonial or ideologically motivated secondary narratives. "
                "Whether evaluating temple despoliation, sacred pilgrimage geography, or territorial boundary claims, "
                "Bharat must rely strictly on undeniable archaeological provenance and primary document audits to "
                "assert its civilizational sovereignty."
            )
            recommendations = [
                "Mandate primary inscriptional and epigraphic evidence for all civilizational and territorial historical disputes.",
                "Dismantle colonial and secularist historiographical distortions using primary archaeological excavation ledgers.",
                "Protect and legally fortify sacred geography through comprehensive digital and physical epigraphic documentation."
            ]

        elif key == "ami_ganatra":
            takeaway = (
                "From the perspective of canonical Sanskrit epic textual fidelity, statecraft and strategic ethics must "
                "be derived from the authoritative critical editions of the Mahabharata and Ramayana, rather than popular "
                "folklore, television serials, or ideological revisionism. Classical statecraft (Rajadharma) demands rigorous "
                "adherence to duty without moral confusion, distinguishing between genuine peace diplomacy and cowardly appeasement."
            )
            recommendations = [
                "Audit strategic decision-making against canonical Sanskrit epic precedents (BORI and Baroda Critical Editions).",
                "Purge modern pop-cultural interpolations and moral inversions that undermine civilizational strategic clarity.",
                "Apply the Udyoga Parva diplomatic exhaustion protocol before engaging in righteous civilizational defense."
            ]

        elif key == "gaurav_arya":
            takeaway = (
                "From the uncompromising standpoint of tactical military ground realism and asymmetric hybrid deterrence, "
                "national sovereignty is non-negotiable and must be defended through kinetic readiness and cross-border cost imposition. "
                "Polite diplomatic communiqués cannot substitute for combat dominance. Adversary military-commercial cartels "
                "(Rawalpindi GHQ / Fauji Foundation) must be held accountable through relentless financial, diplomatic, and asymmetric counter-measures."
            )
            recommendations = [
                "Enforce strict kinetic escalation dominance along vulnerable border sectors and strategic corridors.",
                "Impose direct economic and asymmetric retaliatory costs on hostile cross-border deep-state terror infrastructure.",
                "Neutralize adversary hybrid information warfare and proxy propaganda networks with decisive cognitive counter-strikes."
            ]

        elif key == "amit_shah":
            conf_pct = getattr(report, "overall_confidence_score", 0.0) * 100.0
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            event_obj = getattr(report, "event", None)
            event_name = getattr(event_obj, "summit_name", "") or getattr(event_obj, "title", "Strategic Scenario")
            const_score = srm.get("constitutional_engineering_and_grayzone_proxy_score", 0.0)
            gz_score = srm.get("cultural_religious_grayzone_subversion_score", 0.0)
            elec_score = srm.get("electoral_lawfare_polarization_score", 0.0)
            weighted_score = cls._compute_weighted_lens_score(report, profile.get("lens_weights", {}))
            takeaway = (
                f"From the standpoint of internal security, constitutional floorcraft, and statutory consolidation "
                f"on '{event_name}' (confidence {conf_pct:.1f}%, lens-weighted posture {weighted_score:+.3f}; "
                f"constitutional-grayzone index {const_score:.2f}, cultural-grayzone {gz_score:.2f}, electoral-lawfare {elec_score:.2f}), "
                f"sovereign stability cannot rest on rhetorical consensus alone. Threat vectors across border demography, "
                f"narco-terror financing, left-wing extremism, and parliamentary/judicial gridlock must be neutralized "
                f"through airtight legal architecture (BNS/BNSS/BSA, Article 368 ratification discipline), zero-tolerance "
                f"NIA/PMLA enforcement, and relentless organizational execution."
            )
            recommendations = [
                "Seal domestic internal-security vulnerabilities by auditing border demography, FCRA/hawala terror links, and encrypted contraband supply chains.",
                "Convert fragmented legislative debates into binding constitutional supermajority outcomes backed by 50%+ federal assembly consensus.",
                "Enforce zero-tolerance BNS/NIA/PMLA statutory prosecution against hostile fifth-column subversion and narco-extremist networks.",
                "Pair hard security policing with grassroots cooperative federalism (PACS, DBT, local institutional penetration) to deny insurgent ecosystems oxygen."
            ]

        elif key == "chanakya_neeti":
            from .chanakya_optics import ChanakyaOpticsEvaluator
            ev_name = getattr(report.event, "summit_name", getattr(report.event, "title", "Strategic Event"))
            conf_pct = round((getattr(report, "overall_confidence_score", 0.75) or 0.75) * 100.0, 1)
            w_score = cls._compute_weighted_lens_score(report, profile.get("lens_weights", {}))
            chanakya_optics = ChanakyaOpticsEvaluator.evaluate_from_report(report)
            takeaway = (
                f"Through the Cāṇakya Nīti operational optics lens on '{ev_name}' "
                f"(confidence {conf_pct}%, lens-weighted posture {w_score:+.3f}; "
                f"Upadhā integrity {chanakya_optics['upadha_integrity_score']:.2f} "
                f"[{chanakya_optics['dominant_upadha_vector']} risk], "
                f"Mantra-Gupti {chanakya_optics['mantra_gupti_index']:.2f} [{chanakya_optics['mantra_gupti_status']}], "
                f"Active Upāya: {chanakya_optics['primary_upaya']}/{chanakya_optics['secondary_upaya']}, "
                f"Stance: {chanakya_optics['asana_dhairya_stance']}, Coalition Filter: {chanakya_optics['mitra_amitra_filter']}), "
                f"never mistake theatrical conciliation or moralizing communiqués for loyalty. Screen insiders and partners via "
                f"fourfold Upadhā-Parīkṣā, preserve Mantra-Gupti by denying adversaries readable pre-action signals, and sequence "
                f"Upekṣā, Māyā, Bheda, or Daṇḍa only when timing asymmetry maximizes leverage."
            )
            recommendations = [
                f"Audit key interlocutors and coalition nodes with Upadhā-Parīkṣā targeting {chanakya_optics['dominant_upadha_vector']} exposure before sharing sensitive capabilities.",
                f"Enforce strict Mantra-Gupti OPSEC ({chanakya_optics['mantra_gupti_status']}): silence premature domestic bragging and decouple stated rhetoric from execution timelines.",
                f"Deploy '{chanakya_optics['primary_upaya']}' backed by '{chanakya_optics['secondary_upaya']}' under '{chanakya_optics['asana_dhairya_stance']}' against adversaries flagged as {chanakya_optics['mitra_amitra_filter']}.",
                "Distinguish fair-weather flatterers (Śatru in Mitra-rūpa) from vetted Āptavarga partners by auditing revealed balance-sheet and coercion divergence.",
            ]
        elif key == "sudhanshu_trivedi":
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            hist_idx = float(srm.get("textual_fidelity_score") or srm.get("sacred_heritage_restitution_score") or 0.72)
            takeaway = (
                f"{low_conf_prefix}Comparative Civilizational Empiricism & Parliamentary Dialectics Audit of '{event_name}' "
                f"(Confidence: {conf_pct:.1f}% | Textual Fidelity: {hist_idx:.2f} | ACH: {dom_hyp}): Exposes ideological double "
                "standards and selective historiography by cross-examining primary canonical Sanskritic manuscripts, scientific "
                "chronology, and statutory constitutional records against unverified secondary rhetoric."
            )
            recommendations = [
                f"Triangulate historical and statutory claims inside '{event_name}' directly against primary texts and parliamentary debates.",
                "Expose asymmetric colonial historiographical inversions through documented scientific and epigraphic continuity.",
                "Separate verifiable constitutional numbers (ceilings vs active baselines) from partisan rhetorical distortion."
            ]

        elif key == "srijan_pal_singh":
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            pqc_v = float(srm.get("pqc_vulnerability_score") or 0.35)
            takeaway = (
                f"{low_conf_prefix}Kalam-Line Mission Engineering Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"PQC Risk: {pqc_v:.2f} | ACH: {dom_hyp}): Evaluates physical frontier infrastructure, indigenous orbital/AI "
                "self-reliance, and measurable youth STEM conversion beyond declarative headlines."
            )
            recommendations = [
                f"Audit indigenous compute, space/LEO autonomy, and laboratory CapEx delivery inside '{event_name}'.",
                "Convert demographic scale into mission-mode manufacturing and post-quantum resilience benchmarks."
            ]

        elif key == "pushpendra_kulshrestha":
            takeaway = (
                f"{low_conf_prefix}Civilizational Deterrence & Demographic Perimeter Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"ACH: {dom_hyp}): Confronts institutional appeasement, FCRA/narrative asymmetry, and silent border demographic shifts "
                "with uncompromising statutory equality."
            )
            recommendations = [
                f"Audit foreign NGO/FCRA funding flows and selective statutory carve-outs impacting '{event_name}'.",
                "Demand uniform statutory enforcement across demographic and border security perimeters."
            ]

        elif key == "neeraj_atri":
            takeaway = (
                f"{low_conf_prefix}Primary Citation & Historiographical Forensics Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"ACH: {dom_hyp}): Strips ideological distortions and fabricated quotes by requiring exact verbatim primary "
                "gazettes, volume citations, and chronological invariance."
            )
            recommendations = [
                f"Flag all unattributed quotations or distorted historical citations appearing in '{event_name}'.",
                "Cross-check educational, media, and statutory narratives directly against primary archival sources."
            ]

        elif key == "kumar_vishwas":
            takeaway = (
                f"{low_conf_prefix}Civilizational Narrative & Civic Resonance Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"ACH: {dom_hyp}): Translates geopolitical and constitutional realities into culturally rooted vernacular clarity "
                "without sacrificing factual balance."
            )
            recommendations = [
                f"Communicate core civic implications of '{event_name}' in plain, vernacular public framing anchored in verified facts.",
                "Distinguish authentic cultural heritage initiatives from transient political sloganeering."
            ]

        elif key == "br_ambedkar":
            takeaway = (
                f"{low_conf_prefix}Constitutional Realism & Rational Nationhood Audit of '{event_name}' (Confidence: {conf_pct:.1f}% | "
                f"ACH: {dom_hyp}): Examines statutory equality, demographic cohesion, industrial modernization, and fiscal discipline "
                "through unsentimental constitutional and evidentiary rigor."
            )
            recommendations = [
                f"Evaluate whether statutory and administrative steps in '{event_name}' uphold unified constitutional equality.",
                "Prioritize industrial capacity, fiscal realism, and primary evidence over communalized politics."
            ]

        elif key == "neutral":
            ledgers_cnt = len(getattr(report, "country_ledgers", None) or [])
            takeaway = (
                f"{low_conf_prefix}Neutral Epistemic Audit of '{event_name}' [{event_type_str}]: Overall confidence calibrated at "
                f"{conf_pct:.1f}% across {ledgers_cnt} actor ledger(s) (ACH Lead: {dom_hyp}). "
                f"Physical, financial, and primary archival telemetry supersedes Tier 5 rhetoric."
            )
            recommendations = [
                "Prioritize Tier 1 physical data and primary archival verification over Tier 5 public declarations.",
                "Track ongoing negative-space omissions across multilateral negotiation tracks."
            ]


        weighted_alignment = cls._compute_weighted_lens_score(report, profile.get("lens_weights", {}))
        if event_name not in takeaway:
            srm = getattr(report, "strategic_resilience_matrix", None) or {}
            tracked = [
                (k_name, float(v_val))
                for k_name, v_val in srm.items()
                if isinstance(v_val, (int, float)) and not isinstance(v_val, bool) and 0.0 <= float(v_val) <= 1.0
            ]
            top_pair = max(tracked, key=lambda item: item[1], default=("baseline_resilience", 0.5))
            takeaway = (
                f"{takeaway} [Live Audit: '{event_name}' | Confidence: {conf_pct:.1f}% | "
                f"Weighted Alignment: {weighted_alignment:+.3f} | Dominant SRM Indicator: {top_pair[0]}={top_pair[1]:.2f}]"
            )
        if low_conf_prefix and "LOW-CONFIDENCE" not in takeaway:
            takeaway = f"{low_conf_prefix}{takeaway}"

        _persona_output = {
            "archetype_key": key,
            "archetype_name": profile["name"],
            "board_tier": "MAIN_BOARD" if key in cls.MAIN_BOARD_KEYS else ("SECONDARY_BOARD" if key in cls.SECONDARY_BOARD_KEYS else "BASELINE_NEUTRAL"),
            "doctrinal_axis": profile["doctrinal_axis"],
            "conceptual_framing": profile["conceptual_framing"],
            "executive_takeaway": takeaway,
            "strategic_recommendations": recommendations,
            "lens_weights": profile["lens_weights"],
            "weighted_alignment_score": weighted_alignment,
            "disclaimer": "[Analytical modeling of doctrinal tradition — not a statement by or attributable to the named individual]"
        }
        # Phase 218: Augment Vedic archetypes with CulturalGrayzoneLegitimacySieve
        if key in ("ram_rajya", "krishna_gita", "vedic_rishi", "kautilya"):
            try:
                from geo_engine.lenses.civilizational import CulturalGrayzoneLegitimacySieve
                _gz_sieve = CulturalGrayzoneLegitimacySieve()
                _gz_corpus = " ".join(
                    part for part in (
                        getattr(event_obj, "summit_name", "") or "",
                        getattr(event_obj, "description", "") or "",
                        getattr(event_obj, "communique_text", "") or "",
                        getattr(report, "civilizational_synthesis", "") or "",
                    ) if part
                )
                _persona_output["grayzone_sieve_alert"] = (
                    _gz_sieve.calculate_grayzone_legitimacy(corpus=_gz_corpus)
                )
            except Exception:
                pass  # Sieve cross-wire is additive; never break persona output
        return _persona_output

    @classmethod
    def _compute_weighted_lens_score(
        cls,
        report: SummitAnalysisReport,
        lens_weights: Dict[str, float],
    ) -> float:
        """Computes weighted average lens alignment using persona priority weights."""
        evaluations = getattr(report, "lens_evaluations", None) or []
        if not evaluations:
            return 0.0
        norm_weights = {
            "".join(ch for ch in k.lower() if ch.isalnum()).removesuffix("lens"): float(v)
            for k, v in (lens_weights or {}).items()
        }
        total_w = 0.0
        weighted_sum = 0.0
        for ev in evaluations:
            ev_name = "".join(ch for ch in getattr(ev, "lens_name", "").lower() if ch.isalnum())
            w = 1.0
            for nk, nv in norm_weights.items():
                if nk and nk in ev_name:
                    w = nv
                    break
            weighted_sum += w * float(getattr(ev, "alignment_score", 0.0))
            total_w += w
        return round(weighted_sum / total_w, 4) if total_w > 0 else 0.0

    @classmethod
    def apply_all_personas(cls, report: SummitAnalysisReport) -> Dict[str, Dict[str, Any]]:
        """
        Executes concurrent synthesis across all registered council archetypes (plus neutral baseline).
        Returns a dictionary mapping archetype keys to their structured evaluations.
        """
        results = {}
        for key in cls.ARCHETYPES:
            results[key] = cls.apply_persona(report, key)
        return results

    @classmethod
    def narrate(cls, report: SummitAnalysisReport, persona_key: str = "neutral") -> str:
        """Convenience method returning a formatted narrative text for the persona."""
        p_data = cls.apply_persona(report, persona_key)
        recs = "\n".join([f"- {r}" for r in p_data["strategic_recommendations"]])
        return (
            f"STRATEGIC PERSONA: {p_data['archetype_name']}\n"
            f"DOCTRINAL AXIS: {p_data['doctrinal_axis']}\n\n"
            f"EXECUTIVE TAKEAWAY:\n{p_data['executive_takeaway']}\n\n"
            f"RECOMMENDATIONS:\n{recs}"
        )


class CivilizationalCouncil:
    """
    Multi-Perspective Civilizational Epistemic Council.
    Deconstructs cultural, religious, historical, and narrative media
    across six orthogonal epistemic dimensions:
    1. Paṇḍit (Śāstric & grammatical precision, primary textual authority)
    2. Ācārya (Lineage integrity, spiritual philosophy & pedagogical dignity)
    3. Ṛṣi (Direct vision of Ṛta, non-linear consciousness & internal state)
    4. Guru (Pastoral care, mental health resilience & Abhaya / Gita 16.1)
    5. Modern Tech / AI Analyst (Algorithmic incentives, virality economics)
    6. Seeker / Pragmatist (Everyday empowerment & Karma Yoga / Gita 2.3)
    """

    @classmethod
    def evaluate(
        cls,
        topic_or_claim: str,
        tensor_data: Optional[Dict[str, Any]] = None,
        context_notes: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Synthesizes an arbitrated six-perspective evaluation for a given cultural/civilizational claim.
        """
        tensor = tensor_data or {}
        classification = tensor.get("epistemic_classification", "KŪṬA-YUKTI")
        reality_pct = tensor.get("reality_percentage", 20.0)
        propaganda_pct = tensor.get("propaganda_percentage", 80.0)

        # Determine if topic/context is apocalyptic/millenarian vs. sovereign geopolitical/economic
        apocalyptic_triggers = [
            "2032", "apocalypse", "malika", "doomsday", "nostradamus", "end of world",
            "kalki", "pralaya", "ww3", "world war 3", "shroud", "brain yoga", "midbrain",
            "prophecy", "yuga collapse", "[astrological_fear_monetization]",
            "[physical_self_harm_hazard]", "[pseudoscience_synthetic_history_pivot]"
        ]
        probe_blob = f"{topic_or_claim} {context_notes or ''}".lower()
        is_apocalyptic = any(k in probe_blob for k in apocalyptic_triggers)

        if not is_apocalyptic:
            # Sovereign Civilizational Statecraft & Rajdharma Perspectives
            perspectives = {
                "pandit": {
                    "role": "Paṇḍit (Śāstric & Epistemic Precision)",
                    "guiding_maxim": "Śāstre pramāṇam kim? (Where is the primary textual authority?)",
                    "verdict": (
                        f"Śāstric analysis of '{topic_or_claim[:80]}' invokes Kautilya's Arthaśāstra (Book VII) and the Ṣaḍguṇya doctrine. "
                        "A civilization-state must calibrate its diplomatic stance between Sandhi (peace alliance), Vigraha (hostility), "
                        "and Dvaidhibhāva (dual policy). Pure verbal declarations without binding physical and financial commitments "
                        "are ungrounded according to classical Nyāya-Mīmāṃsā epistemology."
                    )
                },
                "acharya": {
                    "role": "Ācārya (Dharmic Governance & Pedagogical Integrity)",
                    "guiding_maxim": "Preserve the civilizational realm and the Yogakṣema of the people.",
                    "verdict": (
                        "True statecraft (Rājadharma) prioritizes the welfare, caloric security (Dhānya Rakṣā), and sovereignty of 1.4 billion citizens. "
                        "Multilateral partnerships must be evaluated strictly by their concrete contribution to domestic self-reliance (Ātmanirbhatā), "
                        "never by superficial foreign praise or ceremonial joint communiqués."
                    )
                },
                "rishi": {
                    "role": "Ṛṣi (Vision of Ṛta & Polycentric Order)",
                    "guiding_maxim": "Ṛta is the eternal cosmic balance; multi-polarity reflects divine equilibrium.",
                    "verdict": (
                        "Global power shifts represent the cyclical re-balancing of cosmic order (Ṛta). The 21st-century transition away from "
                        "unilateral hegemony toward a polycentric world order is natural and inevitable. Bharat must stand as an independent pole, "
                        "anchoring global equilibrium through moral clarity and strategic self-possession."
                    )
                },
                "guru": {
                    "role": "Guru (Abhaya & Civilizational Self-Confidence)",
                    "guiding_maxim": "Abhaya (Fearlessness) is the first divine endowment (Bhagavad Gītā 16.1).",
                    "verdict": (
                        "Urges absolute eradication of post-colonial self-doubt and fear of external coercion or secondary sanctions. "
                        "A nation of 1.4 billion people with 5,000 years of living civilizational continuity must approach global statecraft "
                        "with fearlessness, poise, and purposeful duty (Karma Yoga)."
                    )
                },
                "tech_analyst": {
                    "role": "Modern Deep-Tech & Compute Sovereignty Analyst",
                    "guiding_maxim": "Master the physical and algorithmic stack of the 21st century.",
                    "verdict": (
                        "Modern geopolitical sovereignty is won or lost in the semiconductor fabrication facility, the subsea fiber corridor, "
                        "and the sovereign AI compute cluster. Strategic autonomy requires indigenous technological parity, secure supply chains, "
                        "and digital public goods insulation against extraterritorial de-platforming."
                    )
                },
                "seeker": {
                    "role": "Seeker / Pragmatist (Karma Yoga)",
                    "guiding_maxim": "Kṣudraṃ hṛdayadaurbalyaṃ tyaktvottiṣṭha parantapa (Bhagavad Gītā 2.3).",
                    "verdict": (
                        "Translates high-level civilizational ideals into relentless ground-level execution: manufacturing turnaround velocity, "
                        "border infrastructure completion, agricultural self-sufficiency, and disciplined national productivity."
                    )
                },
                "sadhguru_ecologist": {
                    "role": "Conscious Ecologist & Yogic Realist (Sadhguru Perspective)",
                    "guiding_maxim": "Living soil is the bedrock of civilization; consciousness is the master technology.",
                    "verdict": (
                        "Audits the foundational physical ecological and psychological baseline: living soil (3-6% organic matter) "
                        "and revitalized river basins are the non-negotiable physical prerequisites for food sovereignty, social peace, "
                        "and national endurance. Statecraft must liberate consecrated temple spaces from bureaucratic control to restore "
                        "community sacred economies, while projecting Indic yogic wisdom globally as a non-dogmatic technology of consciousness."
                    )
                }
            }
            guidance = [
                "Ground all foreign policy in Kautilya's Ṣaḍguṇya and multi-vector strategic autonomy.",
                "Prioritize domestic physical self-reliance (energy, critical minerals, chips) over paper treaties.",
                "Maintain Abhaya: resist extraterritorial coercive sanctions through bilateral currency clearing.",
                "Execute relentlessly: translate civilizational confidence into industrial turnaround velocity.",
                "Regenerate ecological foundations: prioritize living soil (minimum 3-6% organic content) and river basin vitality."
            ]
        else:
            # Apocalyptic / Millenarian / Pseudoscience Deconstruction Perspectives
            perspectives = {
                "pandit": {
                    "role": "Paṇḍit (Śāstric & Grammatical Precision)",
                    "guiding_maxim": "Śāstre pramāṇam kim? (Where is the primary textual authority?)",
                    "verdict": (
                        f"Textual audit confirms the claim '{topic_or_claim[:80]}' lacks canonical foundation. "
                        "In classical Mīmāṃsā epistemology, uncorroborated modern bazaar pamphlets cannot override "
                        "canonical Śruti and Smṛti treatises. Furthermore, modern Gregorian years (e.g. 2032) have zero locus "
                        "in classical Sanskrit/Odia chronometry, which reckons strictly by Vikrama, Śaka, and Aṅka regnal cycles."
                    )
                },
                "acharya": {
                    "role": "Ācārya (Lineage & Pedagogical Integrity)",
                    "guiding_maxim": "Preserve the sacred dignity of our saints and lineages.",
                    "verdict": (
                        "Rejects the degradation of sublime Bhakti saints (such as Mahāpuruṣa Achyutānanda and the Pañcasakhā) "
                        "into sensationalist street-fortune tellers. The true purpose of vernacular Bhakti literature was "
                        "inner purification, Nirguṇa Bhakti, and social cohesion—not manufactured geopolitical doomsday panics."
                    )
                },
                "rishi": {
                    "role": "Ṛṣi (Vision of Ṛta & Consciousness)",
                    "guiding_maxim": "Yuga is a state of Cetanā (consciousness), not an external calendar clock.",
                    "verdict": (
                        "When the human mind is submerged in fear, greed, and panic, it dwells in Kali Yuga right now. "
                        "When the mind rests in truth, purity, and meditation, it abides in Satya Yuga. Chasing external apocalyptic "
                        "deadlines is a distraction from self-realization in the present moment."
                    )
                },
                "guru": {
                    "role": "Guru (Compassion, Mental Health & Anti-Fear)",
                    "guiding_maxim": "Abhaya (Fearlessness) is the first divine endowment (Bhagavad Gītā 16.1).",
                    "verdict": (
                        "Cautions strongly against apocalyptic alarmism that induces clinical anxiety, depression, and defeatist "
                        "fatalism among youth and families. Authentic Dharma empowers the seeker with steadfast calm, "
                        "fortitude, and moral duty, never psychological paralysis."
                    )
                },
                "tech_analyst": {
                    "role": "Modern Tech & Information Warfare Analyst",
                    "guiding_maxim": "Analyze the algorithmic incentive structure and attention monetization.",
                    "verdict": (
                        "Social media and video recommendation algorithms aggressively reward existential dread and catastrophic "
                        "claims. The fusion of 'Ancient Mystery' + 'Specific Year' + 'WW3' is an engineered commercial formula "
                        "for high watch-time, viral comment engagement, and book/course sales."
                    )
                },
                "seeker": {
                    "role": "Seeker / Pragmatist (Karma Yoga)",
                    "guiding_maxim": "Kṣudraṃ hṛdayadaurbalyaṃ tyaktvottiṣṭha parantapa (Bhagavad Gītā 2.3).",
                    "verdict": (
                        "Disregards disempowering fatalism and redirects energy toward daily duty, professional mastery, "
                        "family responsibility, and national resilience. One's duty is purposeful action in the world (*Karma Yoga*), "
                        "not passive surrender to unverified apocalyptic narratives."
                    )
                },
                "sadhguru_ecologist": {
                    "role": "Conscious Ecologist & Yogic Realist (Sadhguru Perspective)",
                    "guiding_maxim": "True well-being is created from within; do not outsource life to fear and superstition.",
                    "verdict": (
                        "Deconstructs apocalyptic fear-mongering by emphasizing conscious human responsibility: the future of this planet is not "
                        "determined by superstitious doom clocks, but by how consciously we act right now. When human beings operate in compulsive "
                        "fear, they degrade their minds and their ecology. True spiritual technology creates joyful, conscious, and responsible "
                        "individuals dedicated to regenerating soil, environment, and civilizational vitality."
                    )
                }
            }
            guidance = [
                "Do not succumb to fear-driven millenarianism; anchor yourself in primary canon (Surya Siddhanta, Mahabharata).",
                "Separate authentic Bhakti spiritual literature from post-1970s commercial chapbook interpolations.",
                "Recognize the algorithmic business model: apocalyptic titles monetize human anxiety for viral retention.",
                "Practice Purushartha and Karma Yoga: focus on education, character, and strategic deterrence over fatalistic doom.",
                "Transform fear into conscious ecological responsibility: regenerate soil vitality and environmental sustainability."
            ]

        return {
            "topic": topic_or_claim,
            "epistemic_classification": classification,
            "reality_percentage": reality_pct,
            "propaganda_percentage": propaganda_pct,
            "perspectives": perspectives,
            "summary_guidance": guidance,
            "context_notes": context_notes or ""
        }

    @classmethod
    def format_council_report(cls, council_data: Dict[str, Any]) -> str:
        """Renders the Civilizational Epistemic Council evaluation in clean Markdown format."""
        topic = council_data.get("topic", "")
        classification = council_data.get("epistemic_classification", "KŪṬA-YUKTI")
        r_pct = council_data.get("reality_percentage", 20.0)
        p_pct = council_data.get("propaganda_percentage", 80.0)

        # Build visual score bar (40 blocks)
        r_blocks = int(round((r_pct / 100.0) * 40))
        p_blocks = 40 - r_blocks
        bar = "█" * r_blocks + "░" * p_blocks

        lines = [
            "========================================================================================",
            f"          CIVILIZATIONAL EPISTEMIC COUNCIL AUDIT: {topic[:50].upper()}",
            "========================================================================================",
            f"  [{bar}]",
            f"  REALITY: {r_pct:.1f}%  |  PROPAGANDA & SENSATIONALISM: {p_pct:.1f}%",
            f"  EPISTEMIC STATUS: {classification}",
            "========================================================================================\n"
        ]

        perspectives = council_data.get("perspectives", {})
        for key, p in perspectives.items():
            lines.append(f"### {p['role']}")
            lines.append(f"> *\"{p['guiding_maxim']}\"*")
            lines.append(f"{p['verdict']}\n")

        lines.append("### Key Actionable Directives for the Seeker:")
        for idx, g in enumerate(council_data.get("summary_guidance", []), 1):
            lines.append(f"{idx}. {g}")

        return "\n".join(lines)


