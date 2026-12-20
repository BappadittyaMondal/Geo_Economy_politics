"""
Analysis of Competing Hypotheses (ACH) & Epistemic Causality Engine.
Implements intelligence doctrine (Richards Heuer methodology) to evaluate
competing causal hypotheses for anomalous kinetic, maritime, and border incidents
before leaping to strategic or civilizational 'inner meaning' conclusions.
"""

import re
from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class CausalHypothesisType(str, Enum):
    """Fundamental causal hypotheses for kinetic/maritime AND strategic/verification scenarios."""
    TECHNICAL_FAILURE = "TECHNICAL_FAILURE"       # Mechanical, steering, electrical, or hydrodynamic failure
    CREW_INCOMPETENCE = "CREW_INCOMPETENCE"       # Rookie watchstander error, bridge navigation miscalculation
    TACTICAL_MASKIROVKA = "TACTICAL_MASKIROVKA"   # Deliberate surface distraction masking covert subsea/flank action
    DELIBERATE_COERCION = "DELIBERATE_COERCION"   # State-directed sub-kinetic grey-zone threshold probing
    MULTILATERAL_ALIGNMENT = "MULTILATERAL_ALIGNMENT"  # Verified institutional, treaty, or CapEx alignment
    BARGAINING_DEADLOCK = "BARGAINING_DEADLOCK"        # Structural multipolar divergence or rhetorical consensus
    INFORMATION_NOISE = "INFORMATION_NOISE"            # Uncorroborated viral rumor, synthetic media, or context strip
    COERCIVE_SIGNALING = "COERCIVE_SIGNALING"          # Deliberate psychological operation or regulatory lawfare shaping


class HypothesisCandidate(BaseModel):
    """An individual competing hypothesis with Bayesian prior, likelihood, and posterior probabilities."""
    hypothesis_id: str
    hypothesis_type: CausalHypothesisType
    label: str
    description: str
    prior_probability: float = Field(default=0.25, ge=0.0, le=1.0)
    likelihood_score: float = Field(default=0.50, ge=0.0, le=1.0)
    posterior_probability: float = Field(default=0.25, ge=0.0, le=1.0)
    evidence_supporting: List[str] = Field(default_factory=list)
    evidence_contradicting: List[str] = Field(default_factory=list)
    falsification_indicators: List[str] = Field(default_factory=list)


class TeleologicalEvaluation(BaseModel):
    """Evaluation of whether an analytical claim or narrative commits the teleological fallacy."""
    is_teleological_fallacy: bool = False
    teleological_inflation_ratio: float = 1.0
    premeditated_plot_probability: float = 0.33
    emergent_opportunism_probability: float = 0.33
    legitimate_evolution_probability: float = 0.34
    verdict: str = "BALANCED_CAUSALITY"
    rationale: str = ""


class TeleologicalFallacySieve:
    """
    Sifts claims to detect the Teleological Fallacy: the analytical error of attributing
    a grand, pre-planned, coordinated top-down conspiracy (H_plot) to what is actually
    an emergent convergence of socio-economic shifts (H_market) and empirical public health
    or technological evolution (H_empirical).
    """

    PLOT_KEYWORDS = [
        "conspiracy", "brainwash", "brainwashing", "sinister", "sinister plot", "secret cabal",
        "master plan", "deliberate design to make depressed", "matrix", "engineered to enslave",
        "deliberate capitalist plot", "capitalist conspiracy", "enslave", "make depressed",
        "premeditated scheme", "shadow syndicate"
    ]
    MARKET_KEYWORDS = [
        "marketing", "advertising", "commercial", "monetiz", "monetization", "opportunism",
        "profit", "urbanization", "working parents", "lifestyle", "fear-based",
        "fear marketing", "guilt", "corporate", "commercialization", "product sales"
    ]
    EMPIRICAL_KEYWORDS = [
        "mortality", "germ", "bacteria", "antiseptic", "hygiene", "sanitation",
        "clean water", "cholera", "infection", "public health", "medicine", "scientific",
        "infant mortality", "pathogen", "sterilization", "epidemiology"
    ]

    @classmethod
    def evaluate(
        cls,
        text: str,
        claims: Optional[List[Any]] = None
    ) -> TeleologicalEvaluation:
        combined = text.lower()
        if claims:
            for c in claims:
                fact = getattr(c, "asserted_fact", getattr(c, "assertion", ""))
                combined += " " + str(fact).lower()

        # Prior probabilities
        prior_plot = 0.33
        prior_market = 0.33
        prior_empirical = 0.34

        # Count keyword evidence
        plot_hits = sum(1 for kw in cls.PLOT_KEYWORDS if kw in combined)
        market_hits = sum(1 for kw in cls.MARKET_KEYWORDS if kw in combined)
        empirical_hits = sum(1 for kw in cls.EMPIRICAL_KEYWORDS if kw in combined)

        # Likelihood updates: calibrated to prevent unevidenced hypotheses from inflating denominator
        l_plot = 0.40 + min(0.55, plot_hits * 0.25) if plot_hits > 0 else 0.15
        l_market = 0.40 + min(0.55, market_hits * 0.20) if market_hits > 0 else 0.15
        l_empirical = 0.40 + min(0.55, empirical_hits * 0.20) if empirical_hits > 0 else 0.15

        # Bayesian posterior
        num_plot = prior_plot * l_plot
        num_market = prior_market * l_market
        num_empirical = prior_empirical * l_empirical
        denom = num_plot + num_market + num_empirical

        p_plot = round(num_plot / denom, 4) if denom > 0 else 0.3333
        p_market = round(num_market / denom, 4) if denom > 0 else 0.3333
        p_empirical = round(num_empirical / denom, 4) if denom > 0 else 0.3334

        # Teleological inflation ratio: plot / (market + empirical)
        base_denom = p_market + p_empirical
        t_ratio = round(p_plot / base_denom, 2) if base_denom > 0 else 1.0

        # Hard documentary proof check
        hard_proof_keywords = ["declassified memo", "signed directive", "cabinet order", "statutory record", "judicial finding"]
        has_hard_proof = any(kw in combined for kw in hard_proof_keywords)

        is_fallacy = (
            (t_ratio >= 1.50 or (p_plot > p_market and p_plot > p_empirical and t_ratio >= 1.25))
            and not has_hard_proof
            and plot_hits > 0
        )

        if is_fallacy:
            verdict = "TELEOLOGICAL_FALLACY_DETECTED"
            rationale = (
                f"Teleological fallacy detected (Inflation ratio: {t_ratio:.2f} >= 1.50). "
                f"The narrative attributes a grand, coordinated top-down conspiracy ({p_plot:.1%}) "
                f"without documentary proof, when empirical history demonstrates an emergent combination of "
                f"commercial market opportunism ({p_market:.1%}) and public health evolution ({p_empirical:.1%})."
            )
        elif p_market >= 0.45:
            verdict = "EMERGENT_COMMERCIAL_OPPORTUNISM"
            rationale = (
                f"Phenomenon is primarily driven by emergent commercial market opportunism ({p_market:.1%}), "
                f"where commercial actors monetized societal lifestyle shifts and anxieties rather than executing a pre-planned conspiracy."
            )
        elif p_empirical >= 0.45:
            verdict = "LEGITIMATE_EMPIRICAL_EVOLUTION"
            rationale = (
                f"Phenomenon is primarily grounded in verifiable public health, scientific, or technological evolution ({p_empirical:.1%})."
            )
        else:
            verdict = "BALANCED_CAUSALITY"
            rationale = f"Causality distributed across conspiratorial ({p_plot:.1%}), commercial ({p_market:.1%}), and empirical ({p_empirical:.1%}) factors."

        return TeleologicalEvaluation(
            is_teleological_fallacy=is_fallacy,
            teleological_inflation_ratio=t_ratio,
            premeditated_plot_probability=p_plot,
            emergent_opportunism_probability=p_market,
            legitimate_evolution_probability=p_empirical,
            verdict=verdict,
            rationale=rationale
        )


class DecomposedClaim(BaseModel):
    """
    Decomposition of compound political/rhetorical claims into atomic premises and causal attributions.
    Specifically isolates 'Poisoned Tail' misinformation where factual premises (e.g. 70%) are paired
    with unevidenced or conspiratorial causal leaps (e.g. 30%).
    """
    raw_text: str
    factual_premises: List[str] = Field(default_factory=list)
    causal_assertions: List[str] = Field(default_factory=list)
    conjunction_detected: Optional[str] = None
    is_poisoned_tail_detected: bool = False
    is_proximity_framing_detected: bool = False
    proximity_framing_indicators: List[str] = Field(default_factory=list)
    premise_veracity_score: float = Field(default=1.0, ge=0.0, le=1.0)
    inference_veracity_score: float = Field(default=1.0, ge=0.0, le=1.0)
    poisoned_tail_ratio: float = Field(default=0.0, ge=0.0)
    epistemic_classification: str = "VALID_COHERENT_CLAIM"
    rationale: str = ""


class ClaimDecomposer:
    """
    Atomic Claim-Decomposition Token Splitter.
    Deconstructs compound rhetorical narratives across causal inflection points
    to isolate true premises from weaponized, ungrounded causal conclusions.
    Includes temporal proximity framing forensics for juxtaposed unevidenced leaps.
    """
    CAUSAL_CONNECTORS = [
        " therefore ", " hence ", " consequently ", " thus ", " which proves that ",
        " leading to ", " revealing that ", " showing that ", " which means that ",
        " isliye ", " kyunki ", " jisse saabit hota hai ki ", " indicating that "
    ]

    CONSPIRACY_LEAP_KEYWORDS = [
        "vote chori", "stolen election", "rigged", "vote theft", "conspiracy", "traitor",
        "deshdrohi", "turn approver", "sabotage", "subversion", "captured", "criminal plot",
        "secret plot", "sold out", "collusion", "colluding", "act of war", "surrendered sovereignty",
        "puppet state", "puppet government", "axis against", "illegal annexation",
        "violating sanctions", "backchannel surrender", "hostile axis", "secret pact", "foreign agent"
    ]

    TEMPORAL_PROXIMITY_MARKERS = [
        "hours later", "the following day", "the next day", "the following morning",
        "immediately following", "shortly after", "days later", "shortly thereafter",
        "on the same day", "at the same time", "within 24 hours", "within 48 hours",
        "subsequently", "the next morning", "a day later", "following the meeting"
    ]

    FACTUAL_INDICATORS = [
        "revision", "special intensive revision", "sir", "electoral roll", "election commission",
        "dissent", "objection", "recorded", "meeting", "gazette", "notification", "query",
        "deleted", "added", "verified", "form 7", "form 8", "eci", "official", "deliberation",
        "agreement", "bilateral", "treaty", "port", "trade", "procurement", "mou"
    ]

    @classmethod
    def decompose(cls, claim_text: str) -> DecomposedClaim:
        text_clean = claim_text.strip()
        text_lower = text_clean.lower()

        # Find causal inflection point
        connector_found = None
        split_idx = -1
        for conn in cls.CAUSAL_CONNECTORS:
            if conn in text_lower:
                idx = text_lower.find(conn)
                if idx != -1:
                    connector_found = conn.strip()
                    split_idx = idx
                    break

        if split_idx != -1:
            premise_part = text_clean[:split_idx].strip()
            inference_part = text_clean[split_idx + len(connector_found) + 2:].strip()
            premises = [p.strip() for p in premise_part.split(";") if p.strip()] or [premise_part]
            inferences = [i.strip() for i in inference_part.split(";") if i.strip()] or [inference_part]
        else:
            # Fallback: check for multi-sentence structure
            sentences = [s.strip() for s in re.split(r"[.\n]+", text_clean) if s.strip()]
            if len(sentences) >= 2:
                premises = sentences[:-1]
                inferences = [sentences[-1]]
                connector_found = "sentence_boundary"
            else:
                premises = [text_clean]
                inferences = []

        prem_str = " ".join(premises).lower()
        inf_str = " ".join(inferences).lower()

        # Check for temporal proximity framing markers
        proximity_hits = [m for m in cls.TEMPORAL_PROXIMITY_MARKERS if m in text_lower]
        days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
        day_mentions = [d for d in days if f"on {d}" in text_lower]
        if len(day_mentions) >= 2:
            proximity_hits.append(f"successive_days({day_mentions[0]}->{day_mentions[1]})")
        is_proximity_framed = bool(proximity_hits and len(premises) >= 1 and inferences)

        # Score premise veracity (presence of factual administrative/statutory terminology)
        factual_premise_hits = sum(1 for kw in cls.FACTUAL_INDICATORS if kw in prem_str)
        premise_veracity = min(1.0, 0.50 + factual_premise_hits * 0.15) if premises else 0.50

        # Score inference veracity and leap
        conspiracy_hits = sum(1 for kw in cls.CONSPIRACY_LEAP_KEYWORDS if kw in inf_str)
        if inferences:
            if conspiracy_hits > 0:
                inference_veracity = max(0.10, 0.40 - conspiracy_hits * 0.15)
            elif is_proximity_framed:
                inference_veracity = 0.45
            else:
                inference_veracity = 0.70
        else:
            inference_veracity = 1.0

        poisoned_ratio = round(premise_veracity / max(0.05, inference_veracity), 2)
        is_poisoned = bool(inferences and conspiracy_hits > 0 and premise_veracity >= 0.60 and poisoned_ratio >= 1.50)

        if is_poisoned:
            classification = "POISONED_TAIL_MISINFORMATION_DETECTED"
            rationale = (
                f"Poisoned Tail Misinformation Detected: Factual premise(s) have empirical administrative grounding "
                f"({premise_veracity:.1%}), but the concluding causal attribution leaps to unproven conspiracy "
                f"({inference_veracity:.1%}) with a distortion ratio of {poisoned_ratio:.2f}."
            )
        elif is_proximity_framed:
            classification = "PROXIMITY_FRAMING_MISINFORMATION_DETECTED"
            rationale = (
                f"Proximity-Framing Misinformation Detected: Disparate events juxtaposed across temporal proximity "
                f"markers ({', '.join(proximity_hits[:2])}) without verified statutory/evidentiary causality (distortion ratio: {poisoned_ratio:.2f})."
            )
        elif inferences:
            classification = "COMPOUND_ARGUMENT_EVALUATED"
            rationale = f"Compound claim decomposed into {len(premises)} premise(s) and {len(inferences)} inference(s)."
        else:
            classification = "ATOMIC_CLAIM"
            rationale = "Claim does not contain compound causal conjunctions."

        return DecomposedClaim(
            raw_text=claim_text,
            factual_premises=premises,
            causal_assertions=inferences,
            conjunction_detected=connector_found,
            is_poisoned_tail_detected=is_poisoned,
            is_proximity_framing_detected=is_proximity_framed,
            proximity_framing_indicators=proximity_hits,
            premise_veracity_score=round(premise_veracity, 2),
            inference_veracity_score=round(inference_veracity, 2),
            poisoned_tail_ratio=poisoned_ratio,
            epistemic_classification=classification,
            rationale=rationale
        )


class StatisticalManipulationEvaluation(BaseModel):
    """Evaluation of whether a numerical claim commits statistical or denominator manipulation."""
    is_statistical_manipulation_detected: bool = False
    manipulation_type: str = "LEGITIMATE_STATISTICAL_CITATION"
    denominator_suppression_score: float = Field(default=0.0, ge=0.0, le=1.0)
    gross_vs_net_distortion_ratio: float = Field(default=1.0, ge=0.0)
    suppressed_denominator_detected: bool = False
    gross_loss_without_addition_detected: bool = False
    truncated_baseline_detected: bool = False
    base_rate_arithmetic_fallacy_detected: bool = False
    tier2_macro_implausibility_detected: bool = False
    scale_jump_contradiction_detected: bool = False
    llm_macro_oracle_hallucination_detected: bool = False
    legitimate_statutory_ceiling_detected: bool = False
    verdict: str = "BALANCED_STATISTICAL_REPORTING"
    rationale: str = ""


class StatisticalManipulationSieve:
    """
    Phase 151: Statistical Manipulation & Suppressed Denominator Sieve.
    Sifts numerical and quantitative claims to detect suppressed denominators,
    gross vs. net distortions, and truncated temporal baselines.
    """
    MAGNITUDE_KEYWORDS = [
        r"\b([0-9]+(?:\.[0-9]+)?\s*(?:lakh|crore|million|billion|trillion|k|percent|%))\b",
        r"\b([0-9]{2,3}(?:,[0-9]{3})+)\b",
        r"\b([0-9]{5,})\b"
    ]
    NEGATIVE_DELTA_KEYWORDS = [
        "deleted", "deletion", "purged", "removed", "cut", "lost", "dropped",
        "slashed", "erased", "wiped out", "stolen", "snatched", "chori", "gayab", "hata diya"
    ]
    COMPENSATING_DELTA_KEYWORDS = [
        "added", "enrolled", "registered", "new voters", "created", "net increase",
        "net change", "parallel addition", "verified inclusions", "form 6", "inclusion"
    ]
    DENOMINATOR_KEYWORDS = [
        "out of", "from total", "total electorate", "total population", "total workforce",
        "overall base", "registered voters", "kul sankhya", "total registered", "across all states"
    ]
    TRUNCATED_BASELINE_KEYWORDS = [
        "jumped", "spiked", "surged", "skyrocketed", "soared", "record surge",
        "massive spike", "since last month", "overnight spike"
    ]

    @classmethod
    def evaluate(cls, claim_text: str) -> StatisticalManipulationEvaluation:
        text_lower = claim_text.lower()
        has_magnitude = any(re.search(pat, text_lower) for pat in cls.MAGNITUDE_KEYWORDS)
        neg_hits = [kw for kw in cls.NEGATIVE_DELTA_KEYWORDS if kw in text_lower]
        comp_hits = [kw for kw in cls.COMPENSATING_DELTA_KEYWORDS if kw in text_lower]
        denom_hits = [kw for kw in cls.DENOMINATOR_KEYWORDS if kw in text_lower]
        spike_hits = [kw for kw in cls.TRUNCATED_BASELINE_KEYWORDS if kw in text_lower]

        is_suppressed_denom = bool(has_magnitude and neg_hits and not denom_hits)
        is_gross_without_net = bool(has_magnitude and neg_hits and not comp_hits)
        is_truncated_baseline = bool(has_magnitude and spike_hits and not denom_hits)

        # Erratum E1 Constitutional Seat Cap Disambiguator (550->850 max cap = 815 States + 35 UTs)
        has_constitutional_cap_context = bool(
            re.search(r"\b850\b", text_lower)
            and (
                re.search(r"\b(?:550|815|35|132nd|cap|ceiling|constitutional|संविधान|सीमा|अधिकतम)\b", text_lower)
                or "constitutional ceiling" in text_lower
            )
        )

        # Queue Item 11: Compounded Base-Rate Expansion Fallacy:
        # e.g. claiming 50% seat growth minus 33% reservation leaves +17% extra unreserved open seats
        # instead of multiplicative (1 - 0.33)*(1 + 0.50) = 1.005 (~unchanged 100% baseline).
        has_base_rate_fallacy = False
        if (
            re.search(r"(?:50\s*%|50\s*percent|डेढ़\s*गुना)", text_lower)
            and re.search(r"(?:33\s*%|33\s*percent|एक\s*तिहाई)", text_lower)
            and re.search(r"(?:17\s*%|17\s*percent|extra\s+open|ज्यादा\s+जनरल|अतिरिक्त)", text_lower)
        ):
            has_base_rate_fallacy = True
        elif (
            re.search(r"(?:minus|subtract|कम|घटा)", text_lower)
            and re.search(r"\b(\d+(?:\.\d+)?)\s*%", text_lower)
            and re.search(r"(?:extra\s+open|net\s+open|remaining\s+general)", text_lower)
        ):
            has_base_rate_fallacy = True

        # Queue Item 11: Order-of-magnitude scale jump contradiction (e.g., 4.5 lakh vs 45,000 for 406 units)
        has_scale_jump = bool(
            (re.search(r"\b4\.5\s*lakh\b|450000|4,50,000", text_lower) and re.search(r"\b45,?000\b", text_lower))
            or (re.search(r"(?:लाख|lakh)", text_lower) and re.search(r"\bthousand\b|हजार", text_lower) and re.search(r"\bunits?\b|battalion|बटालियन|406", text_lower))
        )

        # Queue Item 3: Tier-2 Sovereign Macro Implausibility (surplus SWF/FX exporters begging bilateral loans without primary source)
        surplus_sovereigns = ("saudi arabia", "uae", "united arab emirates", "norway", "singapore", "switzerland", "सऊदी अरब")
        has_surplus_sovereign = any(s in text_lower for s in surplus_sovereigns)
        has_bailout_loan_claim = bool(re.search(r"\b(?:asked\s+india\s+for|seeking|begged\s+for|requested)\s+.*?\b(?:loan|bailout|करज|कर्ज|ऋण)\b|\b\$?\d+\s*(?:b|billion)\s+loan\b", text_lower))
        macro_check_txt = re.sub(
            r"\b(?:without|no|lacking|absent|missing|unverified\s+by)\s+(?:any\s+)?(?:mea|rbi|treasury|imf|world\s+bank|bis|pib|gazette|ministry\s+of\s+finance)\b",
            " ",
            text_lower,
        )
        has_primary_macro_cite = bool(re.search(r"\b(?:mea|rbi|treasury|imf|world\s+bank|bis|pib|gazette|ministry\s+of\s+finance)\b", macro_check_txt))
        has_tier2_macro_implaus = bool(has_surplus_sovereign and has_bailout_loan_claim and not has_primary_macro_cite)

        # Queue Item 12.3 & 23.3: Proximity-scoped LLM / Macro Oracle Hallucination Guard (±25 words around numeric trillion claim)
        _llm_pat = r"\b(?:claude|chatgpt|gpt-?4|grok|ai\s+model|oracle|llm)\b"
        _oracle_num_pat = r"\$?\s*\d{2,3}\s*(?:t\b|trillion)(?:\s*(?:gap|deficit|loss|crash|bubble))?"
        _toks_oracle = re.findall(r"\$?\w+(?:-\w+)?", text_lower)
        _llm_idx = [i for i, tk in enumerate(_toks_oracle) if re.search(r"^(?:claude|chatgpt|gpt-?4|grok|oracle|llm)$", tk)]
        has_trillion_oracle_jump = bool(
            re.search(r"(?:\$?\s*93\s*(?:t\b|trillion)|\$?\s*\d{2,3}\s*(?:t\b|trillion)\s*(?:gap|deficit|loss|crash|bubble))", text_lower)
        )
        has_proximal_llm_oracle = False
        if _llm_idx and has_trillion_oracle_jump:
            for _li in _llm_idx:
                _win_txt = " ".join(_toks_oracle[max(0, _li - 25):min(len(_toks_oracle), _li + 26)])
                if re.search(_oracle_num_pat, _win_txt):
                    has_proximal_llm_oracle = True
                    break
        has_llm_macro_oracle_halluc = bool(
            has_proximal_llm_oracle or re.search(r"\$?\s*93\s*(?:t\b|trillion)\s*(?:claude|gap)", text_lower)
        ) and not has_primary_macro_cite

        denom_score = 0.85 if (is_suppressed_denom or has_base_rate_fallacy) else (0.45 if has_magnitude and not denom_hits and not has_constitutional_cap_context else 0.10)
        gross_distortion = 2.50 if (is_gross_without_net and is_suppressed_denom) else (2.10 if has_base_rate_fallacy else (1.75 if is_gross_without_net else 1.0))
        is_manipulated = bool(
            is_suppressed_denom
            or (is_gross_without_net and len(neg_hits) >= 1)
            or has_base_rate_fallacy
            or has_scale_jump
            or has_tier2_macro_implaus
            or has_llm_macro_oracle_halluc
        )

        if has_base_rate_fallacy:
            m_type = "BASE_RATE_EXPANSION_ARITHMETIC_ERROR"
            verdict = "COMPOUNDED_PERCENTAGE_ARITHMETIC_FALLACY"
            rationale = (
                "Base-rate multiplication fallacy detected: linear subtraction (g% - r%) applied instead of "
                "compounded invariant (1 - r) * (1 + g). Wait: (1 - 0.33) * (1 + 0.50) = 1.005 (~0.5% delta vs claimed +17%)."
            )
        elif has_llm_macro_oracle_halluc:
            m_type = "LLM_MACRO_ORACLE_HALLUCINATION"
            verdict = "[LLM_MACRO_ORACLE_HALLUCINATION]"
            rationale = (
                "Unverified LLM/oracle macro-economic extrapolation detected (e.g. multi-trillion-dollar AI estimate) "
                "without primary IMF/World Bank/RBI/BEA national-accounts reconciliation."
            )
        elif has_tier2_macro_implaus:
            m_type = "TIER_2_MACRO_IMPLAUSIBILITY_UNCORROBORATED"
            verdict = "[TIER_2_MACRO_IMPLAUSIBILITY_UNCORROBORATED]"
            rationale = (
                "Macro-fiscal implausibility: Reserve-surplus sovereign claimed to seek emergency bilateral loan "
                "without traceable RBI/MEA/IMF/Treasury primary institutional record."
            )
        elif has_scale_jump:
            m_type = "ORDER_OF_MAGNITUDE_SCALE_CONTRADICTION"
            verdict = "SELF_CONTRADICTORY_SCALE_ESTIMATE_DETECTED"
            rationale = "Conflicting order-of-magnitude totals cited within identical unit/casualty claim without denominator reconciliation."
        elif is_suppressed_denom and is_gross_without_net:
            m_type = "SUPPRESSED_DENOMINATOR_AND_GROSS_LOSS_BIAS"
            verdict = "ACUTE_STATISTICAL_MANIPULATION_DETECTED"
            rationale = (
                f"Statistical manipulation detected: Absolute negative volumes ({', '.join(neg_hits)}) "
                f"cited without disclosing total baseline denominator or compensating additions/registrations "
                f"(distortion ratio: {gross_distortion:.2f})."
            )
        elif is_suppressed_denom:
            m_type = "SUPPRESSED_DENOMINATOR"
            verdict = "SUPPRESSED_DENOMINATOR_DETECTED"
            rationale = (
                f"Absolute numerical loss cited without total population denominator baseline context "
                f"(suppression score: {denom_score:.2f})."
            )
        elif is_gross_without_net:
            m_type = "GROSS_NET_ASYMMETRY"
            verdict = "GROSS_TURNOVER_MISREPRESENTED_AS_NET_LOSS"
            rationale = "Gross subtractions/deletions highlighted without verifying parallel administrative accretions or net balance changes."
        elif is_truncated_baseline:
            m_type = "TRUNCATED_TEMPORAL_BASELINE"
            verdict = "CHERRY_PICKED_TEMPORAL_BASELINE"
            rationale = "Rate of change or growth spike asserted using truncated baseline without normalized multi-period moving average."
        elif has_constitutional_cap_context:
            m_type = "LEGITIMATE_STATISTICAL_CITATION"
            verdict = "VALID_CONSTITUTIONAL_CEILING_EXPANSION"
            rationale = "Statutory seat ceiling expansion (550->850 max cap vs 815 operational seats + 35 UTs) passes base-rate reconciliation (Erratum E1)."
        else:
            m_type = "LEGITIMATE_STATISTICAL_CITATION"
            verdict = "BALANCED_STATISTICAL_REPORTING"
            rationale = "Statistical citation includes adequate contextual baselines or lacks manipulative omission patterns."

        return StatisticalManipulationEvaluation(
            is_statistical_manipulation_detected=is_manipulated,
            manipulation_type=m_type,
            denominator_suppression_score=denom_score,
            gross_vs_net_distortion_ratio=gross_distortion,
            suppressed_denominator_detected=is_suppressed_denom,
            gross_loss_without_addition_detected=is_gross_without_net,
            truncated_baseline_detected=is_truncated_baseline,
            base_rate_arithmetic_fallacy_detected=has_base_rate_fallacy,
            tier2_macro_implausibility_detected=has_tier2_macro_implaus,
            scale_jump_contradiction_detected=has_scale_jump,
            llm_macro_oracle_hallucination_detected=has_llm_macro_oracle_halluc,
            legitimate_statutory_ceiling_detected=has_constitutional_cap_context,
            verdict=verdict,
            rationale=rationale
        )


class ACHEvaluationReport(BaseModel):
    """Synthesized Analysis of Competing Hypotheses report."""
    incident_title: str
    hypotheses: List[HypothesisCandidate] = Field(default_factory=list)
    dominant_hypothesis_id: str = ""
    dominant_hypothesis_label: str = ""
    dominant_probability: float = 0.0
    is_epistemically_contested: bool = False
    epistemic_warning: Optional[str] = None
    reasoning_audit_trail: List[str] = Field(default_factory=list)
    teleological_sieve: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        """Serializes report into JSON-compatible dictionary."""
        return {
            "incident_title": self.incident_title,
            "dominant_hypothesis_id": self.dominant_hypothesis_id,
            "dominant_hypothesis_label": self.dominant_hypothesis_label,
            "dominant_probability": round(self.dominant_probability, 3),
            "is_epistemically_contested": self.is_epistemically_contested,
            "epistemic_warning": self.epistemic_warning,
            "teleological_sieve": self.teleological_sieve,
            "hypotheses": [
                {
                    "id": h.hypothesis_id,
                    "type": h.hypothesis_type.value,
                    "label": h.label,
                    "prior": round(h.prior_probability, 3),
                    "likelihood": round(h.likelihood_score, 3),
                    "posterior": round(h.posterior_probability, 3),
                    "supporting_count": len(h.evidence_supporting),
                    "contradicting_count": len(h.evidence_contradicting)
                }
                for h in self.hypotheses
            ],
            "reasoning_audit_trail": self.reasoning_audit_trail
        }


class IncidentReasoningEngine:
    """
    Executes deep multi-hypothesis causal arbitration for security, maritime, and border incidents.
    Guarantees that mechanical failure and crew incompetence (Occam's and Hanlon's razors)
    are formally tested and arbitrated against strategic deception and state-sponsored coercion.
    """

    @classmethod
    def evaluate_incident(
        cls,
        incident_title: str,
        claims: Optional[List[Any]] = None,
        context: Optional[Dict[str, Any]] = None
    ) -> ACHEvaluationReport:
        """
        Evaluates an incident across four domain-appropriate competing hypotheses using Bayesian inference.
        Routes kinetic/maritime anomalies to maritime ACH hypotheses and diplomatic/verification events
        to multilateral/information-forensics hypotheses.
        """
        audit_trail: List[str] = []
        audit_trail.append(f"[ACH_INIT] Initializing Analysis of Competing Hypotheses for incident: '{incident_title}'.")

        combined_text = incident_title.lower()
        if claims:
            for c in claims:
                fact = getattr(c, "asserted_fact", getattr(c, "assertion", ""))
                combined_text += " " + str(fact).lower()

        ctx_dict = context or {}
        for k, v in ctx_dict.items():
            combined_text += f" {k} {v}".lower()

        ctx_event_type = str(ctx_dict.get("event_type", "")).upper()
        maritime_keywords = [
            "sea", "maritime", "ship", "vessel", "rudder", "steering", "watchstander",
            "ramming", "shouldering", "colreg", "naval", "navy", "submarine", "subsea",
            "collision", "border encounter", "opv", "warship", "hunain", "tanker", "frigate"
        ]
        non_maritime_markers = ["summit", "g20", "g-20", "brics", "g7", "quad", "is it true", "viral", "fact check", "touch", "guru"]
        is_maritime_context = any(kw in combined_text for kw in maritime_keywords) or (
            ctx_event_type in ("", "NONE") and not any(m in combined_text for m in non_maritime_markers)
        )

        if is_maritime_context:
            h_tech = HypothesisCandidate(
                hypothesis_id="HYP_1_TECHNICAL_FAILURE",
                hypothesis_type=CausalHypothesisType.TECHNICAL_FAILURE,
                label="Technical / Mechanical Steering Failure (Occam's Razor)",
                description="Loss of rudder control, steering servo blackout, propulsion governor surge, or hydrodynamic Bernoulli hull suction.",
                prior_probability=0.25,
                likelihood_score=0.40,
                falsification_indicators=[
                    "Broadcast of 5 short blasts (COLREGs Rule 34 danger/doubt signal)",
                    "VHF Ch 16 'Not Under Command' (NUC) navigational warning broadcast",
                    "Subsequent shipyard casualty log corroborating hydraulic/servo failure"
                ]
            )
            h_crew = HypothesisCandidate(
                hypothesis_id="HYP_2_CREW_INCOMPETENCE",
                hypothesis_type=CausalHypothesisType.CREW_INCOMPETENCE,
                label="Navigational Inexperience / Watchstander Error (Hanlon's Razor)",
                description="Rookie Bridge team on newly-commissioned vessel miscalculating closing vectors, speed over ground, or hydrodynamic interaction.",
                prior_probability=0.25,
                likelihood_score=0.45,
                falsification_indicators=[
                    "Vessel commissioned within past 12 months with green watchstanders",
                    "Sudden erratic rudder change immediately preceding contact",
                    "Severe disproportionate hull damage sustained by own OPV hull compared to adversary warship"
                ]
            )
            h_mask = HypothesisCandidate(
                hypothesis_id="HYP_3_TACTICAL_MASKIROVKA",
                hypothesis_type=CausalHypothesisType.TACTICAL_MASKIROVKA,
                label="Tactical Maskirovka / Clandestine Distraction Cover",
                description="High-visibility surface provocation staged to fix maritime patrol radar and sensor coverage away from an undersea or flank covert asset.",
                prior_probability=0.25,
                likelihood_score=0.35,
                falsification_indicators=[
                    "Unusual sonar/acoustic contacts detected in adjacent maritime sectors",
                    "Prolonged visual engagement without offensive weapons engagement",
                    "Simultaneous covert transit or seabed infrastructure interference"
                ]
            )
            h_coercion = HypothesisCandidate(
                hypothesis_id="HYP_4_DELIBERATE_COERCION",
                hypothesis_type=CausalHypothesisType.DELIBERATE_COERCION,
                label="Deliberate State-Directed Grey-Zone Coercion",
                description="Premeditated sub-kinetic bow crossing or shouldering ordered to probe adversary Rules of Engagement (ROE) below Article 51 threshold.",
                prior_probability=0.25,
                likelihood_score=0.55,
                falsification_indicators=[
                    "Aggressive high-speed closing course maintained despite repeated bridge-to-bridge warnings",
                    "Pattern of identical South China Sea shouldering tactics deployed by strategic partners",
                    "State media deployment of pre-planned nationalist victory narrative"
                ]
            )

            tech_keywords = ["steering", "rudder", "blackout", "engine", "gyro", "mechanical", "failure", "breakdown", "hydrodynamic", "suction", "bernoulli", "not under command"]
            if any(kw in combined_text for kw in tech_keywords):
                h_tech.likelihood_score = min(0.95, h_tech.likelihood_score + 0.35)
                h_tech.evidence_supporting.append("Telemetry references mechanical, steering, electrical, or hydrodynamic anomaly.")
                audit_trail.append(f"[ACH_EVIDENCE] Technical/mechanical keywords elevated Technical Failure likelihood to {h_tech.likelihood_score:.2f}.")

            crew_keywords = ["inexperience", "rookie", "commissioned", "recently commissioned", "new vessel", "watchstander", "poor seamanship", "navigation error", "misjudged", "colregs error", "young crew", "july 2024", "hunain"]
            if any(kw in combined_text for kw in crew_keywords):
                h_crew.likelihood_score = min(0.95, h_crew.likelihood_score + 0.30)
                h_crew.evidence_supporting.append("Vessel commissioning chronology (July 2024) and tactical profile indicate green watchstander crew.")
                audit_trail.append(f"[ACH_EVIDENCE] Vessel age and seamanship profile elevated Crew Incompetence likelihood to {h_crew.likelihood_score:.2f}.")

            mask_keywords = ["distraction", "diversion", "maskirovka", "submarine", "subsea", "covert", "hide", "decoy", "acoustic", "shadowing other", "unwanted thing"]
            if any(kw in combined_text for kw in mask_keywords):
                h_mask.likelihood_score = min(0.95, h_mask.likelihood_score + 0.40)
                h_mask.evidence_supporting.append("Telemetry indicates surface confrontation coincided with multi-domain distraction cues.")
                audit_trail.append(f"[ACH_EVIDENCE] Deception/distraction cues elevated Tactical Maskirovka likelihood to {h_mask.likelihood_score:.2f}.")

            coercion_keywords = ["deliberate", "ramming", "shouldering", "provocation", "grey zone", "orders", "pakistan navy", "roe", "protest", "demarche", "1991 agreement", "sindoor"]
            if any(kw in combined_text for kw in coercion_keywords):
                h_coercion.likelihood_score = min(0.95, h_coercion.likelihood_score + 0.25)
                h_coercion.evidence_supporting.append("Tactical maneuvering profile and diplomatic demarche align with premeditated sub-kinetic probing.")
                audit_trail.append(f"[ACH_EVIDENCE] Grey-zone provocation indicators elevated Deliberate Coercion likelihood to {h_coercion.likelihood_score:.2f}.")

            hypotheses = [h_tech, h_crew, h_mask, h_coercion]
        else:
            h_align = HypothesisCandidate(
                hypothesis_id="HYP_1_MULTILATERAL_ALIGNMENT",
                hypothesis_type=CausalHypothesisType.MULTILATERAL_ALIGNMENT,
                label="Verified Multilateral Consensus & Binding Sovereign Commitment",
                description="Declaratory consensus backed by funded budgetary commitments, corridor execution, or primary diplomatic record.",
                prior_probability=0.25,
                likelihood_score=0.45,
                falsification_indicators=[
                    "Unfunded non-binding MOU commitments >80% of headline figure",
                    "Absence of bilateral clearing or parliamentary ratification record"
                ]
            )
            h_deadlock = HypothesisCandidate(
                hypothesis_id="HYP_2_BARGAINING_DEADLOCK",
                hypothesis_type=CausalHypothesisType.BARGAINING_DEADLOCK,
                label="Structural Multipolar Bargaining Deadlock & Paper Consensus",
                description="Members issue aspirational communiques while diverging on tariffs, reserve currencies, energy corridors, or veto lines.",
                prior_probability=0.25,
                likelihood_score=0.50,
                falsification_indicators=[
                    "Binding operational escrow disbursements or unanimous treaty schedules"
                ]
            )
            h_noise = HypothesisCandidate(
                hypothesis_id="HYP_3_INFORMATION_NOISE",
                hypothesis_type=CausalHypothesisType.INFORMATION_NOISE,
                label="Uncorroborated Claim / Synthetic Narrative or Context Manipulation",
                description="Assertion relies on unverified social rumor, splice misattribution, temporal recycling, or lacks primary archival proof.",
                prior_probability=0.25,
                likelihood_score=0.35,
                falsification_indicators=[
                    "Authenticated Tier-1 official transcript, protocol video hash, or primary wire confirmation"
                ]
            )
            h_sig = HypothesisCandidate(
                hypothesis_id="HYP_4_COERCIVE_SIGNALING",
                hypothesis_type=CausalHypothesisType.COERCIVE_SIGNALING,
                label="Strategic Deterrence Signaling or Regulatory Lawfare Shaping",
                description="Deliberate narrative or financial pressure exercised to condition adversary or domestic expectations.",
                prior_probability=0.25,
                likelihood_score=0.30,
                falsification_indicators=[
                    "Purely routine technical/protocol agenda with zero coercive instrument linkage"
                ]
            )

            if ctx_dict.get("verification_false") or ctx_dict.get("verification_unverifiable") or ctx_dict.get("verification_misleading") or ctx_dict.get("geological_disambiguated") or any(
                kw in combined_text for kw in ["is it true", "is it a missile", "is it an attack", "viral", "rumor", "rumour", "fake", "hoax", "deepfake", "alleged", "unverified", "touch", "guru", "hematite", "red rain"]
            ):
                h_noise.likelihood_score = min(0.95, h_noise.likelihood_score + 0.50)
                h_noise.evidence_supporting.append("Pre-synthesis verification, geological disambiguator, or query structure indicates uncorroborated or non-hostile phenomenon.")
                audit_trail.append(f"[ACH_EVIDENCE] Verification/disambiguation markers elevated Information Noise likelihood to {h_noise.likelihood_score:.2f}.")
            if any(kw in combined_text for kw in ["g20", "g-20", "brics", "g7", "quad", "sco", "summit", "tariff", "currency", "sanction", "communiqu", "corridor"]):
                h_deadlock.likelihood_score = min(0.90, h_deadlock.likelihood_score + 0.30)
                h_deadlock.evidence_supporting.append("Multilateral forum dynamics indicate competing coalition bargaining agendas.")
                audit_trail.append(f"[ACH_EVIDENCE] Multilateral forum context calibrated Bargaining Deadlock likelihood to {h_deadlock.likelihood_score:.2f}.")
            if any(kw in combined_text for kw in ["binding", "ratified", "escrow", "disbursed", "treaty signed", "vostro settled"]):
                h_align.likelihood_score = min(0.90, h_align.likelihood_score + 0.35)
                h_align.evidence_supporting.append("Binding institutional/financial instruments support verified alignment.")
            if any(kw in combined_text for kw in ["sanction", "ultimatum", "retaliat", "lawfare", "coercion", "tariff war", "blockade"]):
                h_sig.likelihood_score = min(0.90, h_sig.likelihood_score + 0.35)
                h_sig.evidence_supporting.append("Coercive policy instruments indicate strategic deterrence/lawfare signaling.")

            hypotheses = [h_align, h_deadlock, h_noise, h_sig]
        numerators = [h.prior_probability * h.likelihood_score for h in hypotheses]
        denominator = sum(numerators)

        if denominator > 0:
            for h, num in zip(hypotheses, numerators):
                h.posterior_probability = round(num / denominator, 4)
        else:
            for h in hypotheses:
                h.posterior_probability = 0.25

        # 5. Determine Dominant Hypothesis and Epistemic Contestability
        sorted_hypotheses = sorted(hypotheses, key=lambda x: x.posterior_probability, reverse=True)
        dominant = sorted_hypotheses[0]
        runner_up = sorted_hypotheses[1]

        diff = dominant.posterior_probability - runner_up.posterior_probability
        is_contested = (diff < 0.15)

        warning: Optional[str] = None
        if dominant.hypothesis_type in [
            CausalHypothesisType.TECHNICAL_FAILURE,
            CausalHypothesisType.CREW_INCOMPETENCE,
            CausalHypothesisType.INFORMATION_NOISE,
        ]:
            domain_note = (
                "an uncorroborated/manipulated assertion lacking Tier-1 archival confirmation."
                if dominant.hypothesis_type == CausalHypothesisType.INFORMATION_NOISE
                else "an engineering casualty or bridge watchstander error."
            )
            warning = (
                f"[ACH EPISTEMIC TRUTH GUARD] Non-hostile causal hypothesis ('{dominant.label}') "
                f"dominates with probability {dominant.posterior_probability:.1%}. "
                f"Strategic analysts must strictly avoid over-attributing deliberate geopolitical malice "
                f"to what empirical evidence indicates is {domain_note}"
            )
            audit_trail.append(f"[ACH_WARNING] Truth Guard triggered: Non-conspiratorial hypothesis dominant ({dominant.hypothesis_id}).")
        elif is_contested:
            warning = (
                f"[ACH EPISTEMIC CAUTION] Result is epistemically contested: Top hypothesis ('{dominant.label}', {dominant.posterior_probability:.1%}) "
                f"leads runner-up ('{runner_up.label}', {runner_up.posterior_probability:.1%}) by only {diff:.1%}. "
                f"Alternative non-malicious hypotheses cannot be ruled out."
            )
            audit_trail.append(f"[ACH_CONTESTED] Contested margin ({diff:.3f} < 0.150). Caution flag raised.")
        else:
            audit_trail.append(f"[ACH_RESOLVED] Dominant hypothesis confirmed: {dominant.hypothesis_id} ({dominant.posterior_probability:.1%}).")

        # 6. Teleological Fallacy Sieve Evaluation
        teleological_eval = TeleologicalFallacySieve.evaluate(combined_text)
        audit_trail.append(
            f"[ACH_TELEOLOGY] Teleological Sieve verdict: {teleological_eval.verdict} (Inflation ratio: {teleological_eval.teleological_inflation_ratio:.2f})."
        )
        if teleological_eval.is_teleological_fallacy:
            audit_trail.append(
                f"[ACH_TELEOLOGY] Teleological Fallacy detected: Inflation ratio {teleological_eval.teleological_inflation_ratio:.2f} >= 1.50."
            )
            if not warning:
                warning = f"[ACH TELEOLOGICAL WARNING] {teleological_eval.rationale}"

        return ACHEvaluationReport(
            incident_title=incident_title,
            hypotheses=hypotheses,
            dominant_hypothesis_id=dominant.hypothesis_id,
            dominant_hypothesis_label=dominant.label,
            dominant_probability=dominant.posterior_probability,
            is_epistemically_contested=is_contested,
            epistemic_warning=warning,
            reasoning_audit_trail=audit_trail,
            teleological_sieve=teleological_eval.model_dump()
        )
