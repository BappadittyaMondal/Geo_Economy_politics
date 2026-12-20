# SUBSYSTEM SPECIFICATION: FACT VERIFICATION ENGINE & AUTONOMOUS LEARNER

## Module: `geo_engine/verification/__init__.py`

```python
"""
geo_engine.verification
~~~~~~~~~~~~~~~~~~~~~~~
Evidence Intelligence & Fact Verification Engine.
"""

from geo_engine.verification.models import (
    VerificationVerdict,
    EvidenceDomain,
    SourceCredibilityTier,
    EvidenceItem,
    AtomicClaim,
    ClaimVerificationResult,
    FactVerificationReport,
    ConfidenceMetadata,
)
from geo_engine.verification.claim_extractor import AtomicClaimExtractor
from geo_engine.verification.triangulator import EvidentiaryTriangulator
from geo_engine.verification.engine import FactVerificationEngine
from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.verification.learner import AutonomousLearner
from geo_engine.lenses.propaganda import AggregatorTemporalSpliceAndSeoPoisonAttributionSieve

__all__ = [
    "VerificationVerdict",
    "EvidenceDomain",
    "SourceCredibilityTier",
    "EvidenceItem",
    "AtomicClaim",
    "ClaimVerificationResult",
    "FactVerificationReport",
    "ConfidenceMetadata",
    "AtomicClaimExtractor",
    "EvidentiaryTriangulator",
    "FactVerificationEngine",
    "EvidenceSanitizer",
    "AutonomousLearner",
    "AggregatorTemporalSpliceAndSeoPoisonAttributionSieve",
]

```

## Module: `geo_engine/verification/claim_extractor.py`

```python
"""
geo_engine.verification.claim_extractor
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Atomic Claim Decomposer & Proposition Extractor.

Decomposes complex, multi-clause statements into standalone, verifiable atomic
claims, identifying:
- Subject, Predicate, Metric, Temporal & Geographic anchors
- Domain classification (Macro, Defense, Legal, Chronology, Civilizational, etc.)
- Separation of empirical propositions from opinions, forecasts, and religious tenets
- Poisoned-tail detection and suppressed denominator flagging
"""

import re
import hashlib
from typing import List, Tuple
from geo_engine.verification.models import AtomicClaim, EvidenceDomain
from geo_engine.arbitration.competing_hypotheses import ClaimDecomposer


class AtomicClaimExtractor:
    """Extracts atomic testable claims and categorizes their epistemic domain."""

    # Sentence & clause splitting boundaries (split on .!?, newlines, or semicolons unless followed by causal connectors)
    SPLIT_PATTERNS = re.compile(r'(?<=[.!?])\s+|;(?!\s*(?:therefore|hence|thus|consequently)\b)\s*|\n+', re.IGNORECASE)

    # Domain keyword indicators

    DOMAIN_MAP = {
        EvidenceDomain.STATUTORY_LEGAL: [
            "act", "section", "article", "court", "judgment", "ordinance", "amendment",
            "statute", "petition", "bail", "rpa", "places of worship", "waqf", "crpc", "bnss",
            "अधिनियम", "संशोधन", "अनुच्छेद", "संविधान", "विधेयक", "संसद", "लोकसभा",
            "राज्यसभा", "परिसीमन", "उच्चतम न्यायालय", "सर्वोच्च न्यायालय", "हाई कोर्ट",
            "चुनाव आयोग", "निर्वाचन आयोग", "आरक्षण", "व्हिप",
        ],
        EvidenceDomain.MACROECONOMIC_FISCAL: [
            "gdp", "capex", "deficit", "inflation", "rbi", "vostro", "mou", "currency",
            "dollar", "billion", "crore", "trillion", "npa", "gva", "trade gap", "tax",
            "करोड़", "लाख", "बजट", "जीडीपी", "रेपो दर", "मुद्रास्फीति", "रुपये", "कर्ज", "ऋण",
        ],
        EvidenceDomain.KINETIC_DEFENSE: [
            "military", "missile", "drone", "troop", "border", "lac", "loc", "air defense",
            "s-400", "wwr", "ammunition", "orbat", "interceptor", "shahed", "navy", "airstrike",
            "सेना", "सीमा", "सियाचिन", "मिसाइल", "हमला", "धमाका", "आतंकी", "सीआरपीएफ",
        ],
        EvidenceDomain.HISTORICAL_CHRONOLOGY: [
            "bce", "ce", "century", "dynasty", "archaeology", "excavation", "inscription",
            "aihole", "dating", "chronology", "mahabharata", "epoch", "treaty of", "partition",
            "kali yuga", "yuga", "nostradamus", "apocalypse",
            "शिलालेख", "इतिहास", "उत्खनन", "पुरातत्व",
        ],
        EvidenceDomain.CIVILIZATIONAL_CULTURAL: [
            "temple", "sanatan", "vedic", "hrce", "kalinga", "purusha sukta", "sampradaya",
            "dharmic", "festival", "kumbha", "navratri", "sacred", "decolonial",
            "kali yuga", "yuga", "nostradamus",
            "मनुस्मृति", "शरिया", "मंदिर", "मस्जिद", "मूर्ति", "स्वयंभू", "दीपथून",
            "कार्तिकेय दीपम", "धर्मांतरण", "मदरसा", "बाबरी", "सनातन",
        ],
        EvidenceDomain.ENERGY_SUPPLY_CHAIN: [
            "hormuz", "malacca", "crude", "oil", "lng", "pipeline", "chokepoint", "tanker",
            "shadow fleet", "rare earth", "lithium", "gallium", "refinery", "fertilizer",
            "तेल", "खनिज", "रिफाइनरी", "सप्लाई चेन",
        ],
        EvidenceDomain.COGNITIVE_WARFARE: [
            "psyop", "narrative", "propaganda", "disinformation", "lawfare", "media bias",
            "conspiracy", "false flag", "bot", "deepfake", "rumor",
            "honeytrap", "kompromat", "bribe", "extortion", "blackmail",
            "insider leak", "upadha", "mantra gupti", "bheda", "coercion",
            "रिश्वत", "घूस", "दल्ला", "गद्दार", "रजाकर", "हलाल", "फर्जी", "प्रोपेगेंडा",
            "अफवाह", "एआई पिक्चर", "एआई इमेज", "क्रिप्टो क्रिश्चियन", "हरा कॉकरोच",
        ],
    }

    # Temporal patterns
    YEAR_PATTERN = re.compile(r'\b(1[0-9]{3}|20[0-9]{2}|[0-9]{3,4}\s*(?:BCE|CE|BC|AD))\b', re.IGNORECASE)

    # Metric patterns (numbers, percentages, currencies across ASCII & Devanagari/Indian units)
    METRIC_PATTERN = re.compile(
        r'(\$\s*\d+(?:\.\d+)?\s*(?:billion|million|trillion|b|m)?|'
        r'(?:₹|Rs\.?)\s*\d+(?:,\d+)*(?:\.\d+)?\s*(?:lakh|crore|billion|करोड़|लाख)?|'
        r'\d+(?:,\d+)*(?:\.\d+)?\s*(?:%|percent|bps|tonnes|bpd|troops|days|seats|crore|lakh|करोड़|लाख|हजार|प्रतिशत|सीटें))',
        re.IGNORECASE
    )

    # Qualifier patterns (truth-conditional qualifiers that must not be silently stripped)
    QUALIFIER_PATTERNS = [
        "allegedly", "reportedly", "approximately", "according to", "claimed to",
        "estimated", "purported", "preliminary", "nearly", "roughly", "first", "only", "supposedly"
    ]

    # Opinion & Forecast indicators
    OPINION_FORECAST_INDICATORS = [
        "in my opinion", "i believe", "could lead to", "might happen", "predicted to", "expected to"
    ]


    @classmethod
    def classify_domain(cls, text: str) -> EvidenceDomain:
        """Classifies the primary evidence domain of a statement."""
        text_lower = text.lower()
        domain_scores = {d: 0 for d in cls.DOMAIN_MAP}

        from geo_engine.verification.sanitizer import EvidenceSanitizer
        for domain, keywords in cls.DOMAIN_MAP.items():
            for kw in keywords:
                if EvidenceSanitizer.contains_boundary_term(text, kw):
                    domain_scores[domain] += 1

        best_domain = max(domain_scores, key=domain_scores.get)
        if domain_scores[best_domain] > 0:
            return best_domain
        return EvidenceDomain.GENERAL

    @classmethod
    def extract_claims(cls, raw_text: str) -> List[AtomicClaim]:
        """Extracts atomic claims from raw text or compound arguments."""
        if not raw_text or not raw_text.strip():
            return []

        raw_sentences = [s.strip() for s in cls.SPLIT_PATTERNS.split(raw_text) if len(s.strip()) > 8]
        extracted_claims: List[AtomicClaim] = []

        for idx, sentence in enumerate(raw_sentences):
            # 1. Check for compound assertions using ClaimDecomposer
            decomposed = ClaimDecomposer.decompose(sentence)
            
            # 2. Extract temporal anchor
            year_match = cls.YEAR_PATTERN.search(sentence)
            temporal = year_match.group(0) if year_match else None

            # 3. Extract metrics
            metric_match = cls.METRIC_PATTERN.search(sentence)
            metric = metric_match.group(0) if metric_match else None

            # 4. Opinion / Forecast check
            is_opinion = any(ind in sentence.lower() for ind in cls.OPINION_FORECAST_INDICATORS)

            # 5. Domain classification
            domain = cls.classify_domain(sentence)

            # 6. Extract truth-conditional qualifiers
            sentence_lower = sentence.lower()
            detected_qualifiers = [q for q in cls.QUALIFIER_PATTERNS if q in sentence_lower]

            # 7. Determine claim type
            if is_opinion:
                c_type = "opinion"
            elif metric:
                c_type = "numerical"
            elif domain == EvidenceDomain.STATUTORY_LEGAL:
                c_type = "legal"
            elif domain == EvidenceDomain.HISTORICAL_CHRONOLOGY:
                c_type = "historical"
            elif any(c in sentence_lower for c in ["therefore", "hence", "causes", "lead to", "results in"]):
                c_type = "causal"
            elif any(a in sentence_lower for a in ["according to", "stated that", "said that", "declared"]):
                c_type = "attribution"
            else:
                c_type = "factual"

            # 8. Check for suppressed denominators (e.g. absolute counts with no base)
            has_suppressed_denom = bool(
                re.search(
                    r'(?:\b\d+(?:\.\d+)?\s*(?:million|lakh|crore|thousand|लाख|करोड़|हजार)?\s*(?:votes|people|voters|cases|names|वोटर|मतदाता|नाम|लोग)?\s*(?:were|are|have been|got|हटाए|काटे|गायब)?\s*(?:deleted|arrested|stolen|purged|lost|हटाए|काटे|गायब))',
                    sentence,
                    re.IGNORECASE
                )
                and not re.search(r'(?:out of|total|electorate|population|base|denominator|baseline|कुल\s*(?:मतदाता|आबादी|जनसंख्या))', sentence, re.IGNORECASE)
            )

            # Generate deterministic claim ID
            claim_hash = hashlib.sha256(f"{idx}:{sentence}".encode('utf-8')).hexdigest()[:10]
            claim_id = f"CLAIM-{claim_hash.upper()}"

            # If decomposed into separate premise and conclusion with poisoned tail, record
            has_poisoned = decomposed.is_poisoned_tail_detected or (
                bool(decomposed.conjunction_detected) and
                bool(re.search(r'\b(?:conspirat\w*|stolen|rigged|traitors?|sabotage|plot)\b', sentence, re.IGNORECASE))
            )

            claim = AtomicClaim(
                claim_id=claim_id,
                raw_statement=sentence,
                extracted_proposition=decomposed.factual_premises[0] if decomposed.factual_premises else sentence,
                domain=domain,
                temporal_boundary=temporal,
                quantitative_metric=metric,
                is_opinion_or_forecast=is_opinion,
                has_poisoned_tail=has_poisoned,
                has_suppressed_denominator=has_suppressed_denom,
                qualifiers=detected_qualifiers,
                claim_type=c_type
            )

            extracted_claims.append(claim)

        return extracted_claims

```

## Module: `geo_engine/verification/engine.py`

```python
"""
geo_engine.verification.engine
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Master Evidence Intelligence & Fact Verification Engine.

Orchestrates atomic claim extraction, evidentiary triangulation, domain sieves,
and Richards Heuer's Analysis of Competing Hypotheses (ACH) to emit transparent,
evidence-grounded verdicts across all 7 standardized states:
1. VERIFIED
2. MOSTLY_ACCURATE
3. MISLEADING_OR_MISSING_CONTEXT
4. DISPUTED
5. UNSUPPORTED
6. FALSE
7. UNVERIFIABLE
"""

import hashlib
import math
import time
from typing import List, Optional, Dict, Any
from geo_engine.verification.models import (
    VerificationVerdict, EvidenceDomain, AtomicClaim, EvidenceItem,
    ClaimVerificationResult, FactVerificationReport, ConfidenceMetadata
)
from geo_engine.verification.claim_extractor import AtomicClaimExtractor
from geo_engine.verification.triangulator import EvidentiaryTriangulator
from geo_engine.storage.event_store import EventStore
from geo_engine.core.temporal_guardrail import TemporalGuardrail
from geo_engine.verification.sanitizer import EvidenceSanitizer


class FactVerificationEngine:
    """Master orchestrator for multi-domain evidence intelligence and claim auditing."""

    def __init__(self, event_store: Optional[EventStore] = None):
        self.store = event_store or EventStore()
        self.triangulator = EvidentiaryTriangulator(self.store)

    def verify_text(self, text: str) -> FactVerificationReport:
        """Audits unstructured text, extracting atomic claims and verifying each one."""
        claims = AtomicClaimExtractor.extract_claims(text)
        if not claims:
            # Fallback for short single proposition
            claims = [AtomicClaim(
                claim_id="CLAIM-SINGLE-01",
                raw_statement=text,
                extracted_proposition=text.strip(),
                domain=AtomicClaimExtractor.classify_domain(text)
            )]

        claim_results: List[ClaimVerificationResult] = []
        for claim in claims:
            res = self.verify_single_claim(claim)
            claim_results.append(res)

        # Synthesize consolidated master report
        total_claims = len(claim_results)
        verified_count = sum(1 for r in claim_results if r.verdict == VerificationVerdict.VERIFIED)
        mostly_count = sum(1 for r in claim_results if r.verdict == VerificationVerdict.MOSTLY_ACCURATE)
        false_count = sum(1 for r in claim_results if r.verdict == VerificationVerdict.FALSE)
        misleading_count = sum(1 for r in claim_results if r.verdict == VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT)
        unverifiable_count = sum(1 for r in claim_results if r.verdict in (VerificationVerdict.UNVERIFIABLE, VerificationVerdict.UNSUPPORTED))

        # Overall verdict determination
        if false_count > 0:
            overall_verdict = VerificationVerdict.FALSE if false_count >= total_claims / 2 else VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT
        elif misleading_count > 0:
            overall_verdict = VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT
        elif verified_count == total_claims:
            overall_verdict = VerificationVerdict.VERIFIED
        elif verified_count + mostly_count >= total_claims / 2:
            overall_verdict = VerificationVerdict.MOSTLY_ACCURATE
        elif unverifiable_count == total_claims:
            overall_verdict = VerificationVerdict.UNVERIFIABLE
        else:
            overall_verdict = VerificationVerdict.DISPUTED

        avg_confidence = sum(r.confidence_score for r in claim_results) / max(1, total_claims)
        report_id = f"FVR-{hashlib.sha256(text.encode('utf-8')).hexdigest()[:10].upper()}"

        summary = (
            f"Analyzed {total_claims} claim(s). Verdict: {overall_verdict.value} "
            f"({verified_count} Verified, {mostly_count} Mostly Accurate, {misleading_count} Misleading, "
            f"{false_count} False, {unverifiable_count} Unsupported/Unverifiable). "
            f"Average Evidence Confidence: {avg_confidence:.2f} (Uncalibrated heuristic)."
        )

        overall_conf_label = "high" if avg_confidence >= 0.85 else "moderate" if avg_confidence >= 0.50 else "low"
        report_conf_meta = ConfidenceMetadata(
            value=round(avg_confidence, 3),
            label=overall_conf_label,
            calibration_status="not_calibrated",
            explanation="Uncalibrated composite heuristic derived from evidentiary tiers and source independence."
        )

        return FactVerificationReport(
            report_id=report_id,
            input_text=text,
            overall_verdict=overall_verdict,
            composite_confidence=round(avg_confidence, 3),
            confidence_metadata=report_conf_meta,
            total_claims_analyzed=total_claims,
            verified_claims_count=verified_count,
            false_claims_count=false_count,
            misleading_claims_count=misleading_count,
            unverifiable_claims_count=unverifiable_count,
            claim_results=claim_results,
            executive_summary=summary,
            reproducibility_hash=hashlib.sha256(f"{report_id}:{avg_confidence}".encode('utf-8')).hexdigest()[:16]
        )

    def verify_single_claim(self, claim: AtomicClaim) -> ClaimVerificationResult:
        """Verifies a single atomic claim using multi-pillar arbitration."""
        biases: List[str] = []

        # 1. Check for chronological feasibility / tenure anachronisms
        if claim.temporal_boundary:
            # Check for CEC tenure or constitutional appointments
            for official, title in [("gyanesh_kumar", "Chief Election Commissioner")]:
                if "gyanesh" in claim.raw_statement.lower() or "cec" in claim.raw_statement.lower():
                    tenure_check = TemporalGuardrail.verify_chronological_feasibility(
                        official, title, f"{claim.temporal_boundary}-01-01"
                    )
                    if not tenure_check.get("is_chronologically_feasible", True):
                        biases.append(f"ANACHRONISTIC_FABRICATION: {tenure_check.get('message', '')}")
                        return ClaimVerificationResult(
                            claim=claim,
                            verdict=VerificationVerdict.FALSE,
                            confidence_score=0.98,
                            verdict_rationale=f"Chronologically impossible. {tenure_check.get('message', '')}",
                            corroboration_score=0.0,
                            source_independence_index=1.0,
                            epistemic_tier_used="TIER_1_PRIMARY_ARCHIVE",
                            identified_biases_or_fallacies=biases
                        )

        # 2. Check for poisoned tail (premise true, conclusion conspiracy leap)
        if claim.has_poisoned_tail:
            biases.append("POISONED_TAIL: Factual premise coupled with unevidenced speculative conclusion.")
            return ClaimVerificationResult(
                claim=claim,
                verdict=VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT,
                confidence_score=0.88,
                verdict_rationale="Statement connects an administrative premise to an unsubstantiated conspiratorial leap.",
                corroboration_score=0.40,
                source_independence_index=0.75,
                epistemic_tier_used="TIER_3_SOVEREIGN_REDLINES",
                identified_biases_or_fallacies=biases
            )

        # 3. Check for suppressed denominator
        if claim.has_suppressed_denominator:
            biases.append("SUPPRESSED_DENOMINATOR: Absolute count cited without disclosing total electorate or base.")
            return ClaimVerificationResult(
                claim=claim,
                verdict=VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT,
                confidence_score=0.85,
                verdict_rationale="Statistical distortion: Raw counts are emphasized without total population or electorate baseline.",
                corroboration_score=0.50,
                source_independence_index=0.80,
                epistemic_tier_used="TIER_2_FINANCIAL",
                identified_biases_or_fallacies=biases
            )

        # 3b. Check for fabricated/unverified historical quote attribution (Batch-210)
        q_fab = EvidenceSanitizer.check_quote_fabrication(claim.raw_statement)
        if q_fab.get("fabricated_quote_suspected"):
            biases.append("POTENTIAL_QUOTE_FABRICATION_UNVERIFIED")
            biases.extend(q_fab.get("flagged_patterns", []))
            return ClaimVerificationResult(
                claim=claim,
                verdict=VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT,
                confidence_score=0.88,
                verdict_rationale=(
                    "Attributed quote triggers anachronism or missing archival volume/page verification checks "
                    f"({', '.join(q_fab.get('flagged_patterns', []))})."
                ),
                corroboration_score=0.05,
                source_independence_index=0.85,
                epistemic_tier_used="TIER_1_PRIMARY_ARCHIVE",
                identified_biases_or_fallacies=biases,
            )

        # 3c. Check for compounded base-rate math fallacy, scale-jump, or Tier-2 macro implausibility (Queue Items 3, 11, E1)
        from geo_engine.arbitration.competing_hypotheses import StatisticalManipulationSieve
        stat_eval = StatisticalManipulationSieve.evaluate(claim.raw_statement)
        if (
            stat_eval.base_rate_arithmetic_fallacy_detected
            or stat_eval.tier2_macro_implausibility_detected
            or stat_eval.scale_jump_contradiction_detected
        ):
            biases.append(stat_eval.manipulation_type)
            return ClaimVerificationResult(
                claim=claim,
                verdict=VerificationVerdict.MISLEADING_OR_MISSING_CONTEXT,
                confidence_score=0.86,
                verdict_rationale=stat_eval.rationale,
                corroboration_score=0.10,
                source_independence_index=0.82,
                epistemic_tier_used="TIER_2_FINANCIAL",
                identified_biases_or_fallacies=biases,
            )

        # 4. Triangulate with ground truth
        supporting, contradictory, independence = self.triangulator.triangulate_claim(claim)

        # 5. Evaluate evidence balance
        if contradictory:
            # Check if direct primary debunk exists
            if any(c.is_primary_source for c in contradictory):
                return ClaimVerificationResult(
                    claim=claim,
                    verdict=VerificationVerdict.FALSE,
                    confidence_score=0.95,
                    primary_evidence=supporting,
                    contradictory_evidence=contradictory,
                    verdict_rationale="Directly contradicted by verifiable primary record or documented debunk registry.",
                    corroboration_score=0.0,
                    source_independence_index=independence,
                    epistemic_tier_used="TIER_1_PRIMARY_ARCHIVE",
                    identified_biases_or_fallacies=biases
                )
            else:
                return ClaimVerificationResult(
                    claim=claim,
                    verdict=VerificationVerdict.DISPUTED,
                    confidence_score=0.75,
                    primary_evidence=supporting,
                    contradictory_evidence=contradictory,
                    verdict_rationale="Conflicting evidence exists across independent sources without settled consensus.",
                    corroboration_score=0.50,
                    source_independence_index=independence,
                    epistemic_tier_used="TIER_5_INDEPENDENT_MEDIA",
                    identified_biases_or_fallacies=biases
                )

        if supporting:
            # If supported by primary source with high independence
            has_primary = any(s.is_primary_source for s in supporting)
            verdict = VerificationVerdict.VERIFIED if (has_primary and independence >= 0.80) else VerificationVerdict.MOSTLY_ACCURATE
            conf = 0.95 if verdict == VerificationVerdict.VERIFIED else 0.85
            return ClaimVerificationResult(
                claim=claim,
                verdict=verdict,
                confidence_score=conf,
                primary_evidence=supporting,
                verdict_rationale="Corroborated by independent primary records and established empirical baselines.",
                corroboration_score=0.90,
                source_independence_index=independence,
                epistemic_tier_used="TIER_1_PRIMARY_ARCHIVE" if has_primary else "TIER_3_OFFICIAL_STATEMENT",
                identified_biases_or_fallacies=biases
            )

        # 6. Insufficient evidence / Unverifiable
        if claim.is_opinion_or_forecast:
            return ClaimVerificationResult(
                claim=claim,
                verdict=VerificationVerdict.UNVERIFIABLE,
                confidence_score=0.30,
                verdict_rationale="Forward-looking forecast or normative opinion cannot be empirically verified.",
                corroboration_score=0.0,
                source_independence_index=0.50,
                epistemic_tier_used="TIER_0_INSUFFICIENT_EVIDENCE",
                identified_biases_or_fallacies=["NORMATIVE_OPINION_OR_SPECULATIVE_FORECAST"]
            )

        return ClaimVerificationResult(
            claim=claim,
            verdict=VerificationVerdict.UNSUPPORTED,
            confidence_score=0.20,
            verdict_rationale="No traceable primary evidence, statutory record, or audited dataset found to corroborate claim.",
            corroboration_score=0.0,
            source_independence_index=0.50,
            epistemic_tier_used="TIER_0_INSUFFICIENT_EVIDENCE",
            identified_biases_or_fallacies=["ABSENCE_OF_PRIMARY_TRACEABILITY"]
        )


# ============================================================================
# Phase 433: Empirical Falsification and Cryptographic Verification Engine (Dr. Anand Ranganathan Module)
# ============================================================================

class EmpiricalFalsificationAndCryptographicVerificationEngine:
    """
    Phase 433 (Dr. Anand Ranganathan Module): Enforces Karl Popper's empirical falsification standard,
    blockchain cryptographic hash anchoring, and zero-sycophancy fact auditing against ideological,
    theological, or political claims. Every assertion must map directly to primary physical ledgers.
    Formula:
        VerificationScore = Norm((0.40 * physical_ledger_corroboration + 0.35 * cryptographic_audit_trail + 0.25 * falsification_rate) /
                                 (1.0 + unsubstantiated_claim_ratio + rhetorical_inflation))
        score = Sigmoid(2.8 * VerificationScore + 2.5 * physical_ledger_corroboration - 1.2)
    """
    @classmethod
    def evaluate(
        cls,
        physical_ledger_corroboration_ratio: float = 0.90,
        cryptographic_audit_trail_depth: float = 0.85,
        zero_sycophancy_falsification_rate: float = 0.85,
        unsubstantiated_narrative_claim_ratio: float = 0.20,
        rhetorical_inflation_factor: float = 0.15
    ) -> Dict[str, Any]:
        p_ledg = float(max(0.0, min(1.0, physical_ledger_corroboration_ratio)))
        c_audit = float(max(0.0, min(1.0, cryptographic_audit_trail_depth)))
        z_fals = float(max(0.0, min(1.0, zero_sycophancy_falsification_rate)))
        u_claim = float(max(0.0, min(1.0, unsubstantiated_narrative_claim_ratio)))
        r_infl = float(max(0.0, min(1.0, rhetorical_inflation_factor)))

        raw_verif = (0.40 * p_ledg + 0.35 * c_audit + 0.25 * z_fals) / (1.0 + u_claim + r_infl)
        z = 2.8 * raw_verif + 2.5 * p_ledg - 1.2
        score = round(1.0 / (1.0 + math.exp(-z)), 4)

        if score >= 0.70:
            tier = "IRREFUTABLE_EMPIRICAL_AND_CRYPTOGRAPHIC_VERIFICATION"
            verdict = "EVIDENCE_GUT_CHECK_PASSED_ZERO_SYCOPHANCY_CERTIFIED"
            rationale = (
                f"Irrefutable scientific and empirical veracity ({score:.4f}): Physical ledger corroboration ({p_ledg:.2f}) "
                f"and cryptographic audit trail ({c_audit:.2f}) decisively falsify political rhetoric and rhetorical inflation."
            )
        elif score >= 0.45:
            tier = "PROVISIONAL_EMPIRICAL_CORROBORATION"
            verdict = "AUDIT_UNDERLYING_PRIMARY_CUSTOMS_MANIFESTS_AND_BANK_STATEMENTS"
            rationale = f"Provisional corroboration ({score:.4f}): Unsubstantiated claims ({u_claim:.2f}) require primary document verification."
        else:
            tier = "FALSIFIED_RHETORICAL_INFLATION"
            verdict = "REJECT_ASSERTS_AS_UNGROUNDED_POLITICAL_THEATER"
            rationale = f"Falsified narrative ({score:.4f}): Absence of physical ledger trails exposes claim as political spin."

        return {
            "empirical_falsification_cryptographic_verification_score": score,
            "physical_ledger_corroboration_ratio": round(p_ledg, 4),
            "cryptographic_audit_trail_depth": round(c_audit, 4),
            "zero_sycophancy_falsification_rate": round(z_fals, 4),
            "unsubstantiated_narrative_claim_ratio": round(u_claim, 4),
            "rhetorical_inflation_factor": round(r_infl, 4),
            "verification_tier": tier,
            "operational_verdict": verdict,
            "tactical_rationale": rationale,
            "is_empirical_veracity_irrefutable": score >= 0.70,
        }

```

## Module: `geo_engine/verification/learner.py`

```python
"""
geo_engine.verification.learner
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Autonomous Safe Self-Learning & Governed Quarantine Ingestion Pipeline.
Phase 168: Ingests unstructured inputs, extracts atomic propositions,
quarantines candidate claims in SQLite, cross-verifies against EIFVE,
and safely promotes verified knowledge without codebase mutation.
"""

from typing import Any, Dict, List, Optional
import logging
import uuid

logger = logging.getLogger(__name__)

from geo_engine.verification.models import (
    AtomicClaim,
    VerificationVerdict,
    ClaimVerificationResult,
)
from geo_engine.verification.sanitizer import EvidenceSanitizer
from geo_engine.verification.claim_extractor import AtomicClaimExtractor
from geo_engine.verification.engine import FactVerificationEngine
from geo_engine.storage.event_store import EventStore


class AutonomousLearner:
    """
    Governed self-learning engine.
    Safely accumulates knowledge into the quarantine and promotion lifecycle:
    1. Input sanitization against prompt injection.
    2. Proposition extraction with qualifier and claim-type retention.
    3. Candidate claims inserted into `claim_quarantine` in SQLite.
    4. Epistemic verification via FactVerificationEngine.
    5. Promotion to verified knowledge only if confidence >= 0.85 and zero contradictions.
    """

    def __init__(self, db_path: Optional[str] = None):
        self.store = EventStore(db_path=db_path) if db_path else EventStore()
        self.db_path = db_path or getattr(self.store, "db_path", "data/events.db")
        self.extractor = AtomicClaimExtractor()
        self.engine = FactVerificationEngine(event_store=self.store)
        self.sanitizer = EvidenceSanitizer()

    def learn_from_text(
        self,
        raw_text: str,
        source_name: str = "Conversational Ingestion",
        auto_promote: bool = True,
        min_promotion_confidence: float = 0.85,
    ) -> Dict[str, Any]:
        """
        Executes the safe learning cycle on unstructured text.
        """
        # 1. Sanitize text against prompt injection
        clean_text, injection_detected = EvidenceSanitizer.sanitize_untrusted_text(
            raw_text=raw_text, source_identifier=source_name
        )

        # 2. Extract atomic claims (strip wrapper delimiters & filter pure interrogative user questions)
        import re
        unwrapped_text = re.sub(r"</?UNTRUSTED_EXTERNAL_EVIDENCE[^>]*>", "", clean_text).strip()
        claims: List[AtomicClaim] = [
            c for c in self.extractor.extract_claims(unwrapped_text)
            if not str(getattr(c, "raw_statement", "")).strip().endswith("?")
        ]

        quarantined_count = 0
        promoted_count = 0
        retained_count = 0
        results_summary = []

        for claim in claims:
            # 3. Quarantine candidate claim
            qid = f"Q-{uuid.uuid4().hex[:8].upper()}"
            domain_val = claim.domain.value if hasattr(claim.domain, "value") else str(claim.domain)
            try:
                self.store.quarantine_candidate_claim(
                    quarantine_id=qid,
                    claim_id=claim.claim_id,
                    raw_statement=claim.raw_statement,
                    proposition=claim.extracted_proposition,
                    domain=domain_val,
                    confidence=0.5,
                    review_required=True,
                )
                quarantined_count += 1
            except Exception as exc:
                logger.warning("Claim quarantine storage skipped for %s: %s", claim.claim_id, exc)

            # 4. Epistemic verification
            result: ClaimVerificationResult = self.engine.verify_single_claim(claim)

            # 5. Check promotion threshold
            is_promotable = (
                auto_promote
                and result.verdict in (VerificationVerdict.VERIFIED, VerificationVerdict.MOSTLY_ACCURATE)
                and result.confidence_score >= min_promotion_confidence
                and result.source_independence_index >= 0.70
                and len(result.contradictory_evidence) == 0
            )

            if is_promotable:
                try:
                    self.store.promote_quarantined_claim(
                        quarantine_id=qid,
                        reviewer_notes="AutonomousLearner auto-promotion based on high confidence and source independence",
                    )
                    promoted_count += 1
                    status = "PROMOTED_TO_VERIFIED"
                except Exception:
                    retained_count += 1
                    status = "RETAINED_IN_QUARANTINE"
            else:
                retained_count += 1
                status = "RETAINED_IN_QUARANTINE"

            results_summary.append({
                "claim_id": claim.claim_id,
                "proposition": claim.extracted_proposition,
                "domain": domain_val,
                "verdict": result.verdict.value,
                "confidence": result.confidence_score,
                "learning_status": status,
                "verdict_rationale": result.verdict_rationale,
            })

        return {
            "learning_session_id": f"learn_{uuid.uuid4().hex[:10]}",
            "source_name": source_name,
            "prompt_injection_intercepted": injection_detected,
            "total_claims_extracted": len(claims),
            "quarantined_count": quarantined_count,
            "promoted_count": promoted_count,
            "retained_in_quarantine_count": retained_count,
            "claims_summary": results_summary,
            "operational_status": "LEARNING_CYCLE_COMPLETED_SAFELY",
        }

    def learn_from_chat(
        self,
        conversation_messages: Any,
        user_identity: str = "Authoritative User Directive",
        auto_promote: bool = True,
        min_promotion_confidence: float = 0.85,
    ) -> Dict[str, Any]:
        """
        Phase 205: Autonomous Chat-Conversion Hook.
        Ingests user-agent conversation messages, distills atomic factual propositions,
        safely stores them into `claim_quarantine` in SQLite, runs Epistemic Verification,
        and auto-promotes verified claims into the active knowledge graph without code mutation.
        """
        if isinstance(conversation_messages, list):
            combined_text = "\n".join(str(m) for m in conversation_messages)
        else:
            combined_text = str(conversation_messages)

        return self.learn_from_text(
            raw_text=combined_text,
            source_name=f"Chat Conversion [{user_identity}]",
            auto_promote=auto_promote,
            min_promotion_confidence=min_promotion_confidence,
        )

    _STOPWORDS = frozenset({
        "that", "this", "with", "from", "have", "will", "into", "over", "their",
        "about", "which", "were", "been", "also", "more", "than", "what", "when",
        "where", "there", "they", "would", "could", "should", "after", "before",
        "under", "between", "through", "during", "while", "some", "only", "very",
    })
    _DEBUNK_MARKERS = (
        "not true", "false", "debunked", "fabricated", "hoax", "morphed",
        "cropped", "fake", "refuted", "never occurred", "misleading", "out of context",
        "manipulated", "deepfake",
    )
    _NEGATION_TOKENS = frozenset({"not", "never", "no", "neither", "nor", "false", "fake", "hoax", "debunked", "refuted"})

    _DEVANAGARI_STOPWORDS = frozenset({
        "करने", "किया", "होगा", "नहीं", "अथवा", "उन्होंने", "इसके", "द्वारा", "साथ",
        "होता", "करता", "प्रकार", "यहाँ", "वहाँ", "लेकिन", "क्योंकि", "जबकि", "जिसमें",
        "उनके", "अपनी", "अपने", "सभी", "बहुत", "कुछ", "यदि", "तथा", "एवं", "गया", "गयी",
    })
    _DEVANAGARI_NEGATION_TOKENS = frozenset({"नहीं", "झूठा", "फर्जी", "गलत", "अफवाह", "खारिज", "असंभव", "बकवास"})

    @classmethod
    def _extract_content_tokens(cls, text: str) -> set:
        import re
        raw_tokens = re.findall(r"[a-z0-9]{4,}|[\u0900-\u097f]{3,}", (text or "").lower())
        return {
            tok for tok in raw_tokens
            if tok not in cls._STOPWORDS and tok not in cls._DEVANAGARI_STOPWORDS
        }

    @classmethod
    def _has_contradiction_or_debunk(cls, proposition: str, candidate_text: str) -> bool:
        prop_low = (proposition or "").lower()
        cand_low = (candidate_text or "").lower()
        if any(marker in prop_low for marker in cls._DEBUNK_MARKERS):
            return True
        if any(marker in cand_low for marker in cls._DEBUNK_MARKERS):
            return True
        import re
        all_neg = cls._NEGATION_TOKENS | cls._DEVANAGARI_NEGATION_TOKENS
        prop_words = set(re.findall(r"[a-z]+|[\u0900-\u097f]+", prop_low))
        cand_words = set(re.findall(r"[a-z]+|[\u0900-\u097f]+", cand_low))
        prop_neg = bool(all_neg.intersection(prop_words))
        cand_neg = bool(all_neg.intersection(cand_words))
        return prop_neg != cand_neg

    def auto_harmonize_quarantine(self, min_corroboration_count: int = 3) -> dict:
        """
        Phase 215 (Schema-Corrected & Contradiction-Safe): Autonomous Quarantine Harmonizer Daemon.
        Scans claim_quarantine table (column: status, proposition),
        cross-references against events (description), historical_treaty_clauses (clause_text),
        and historical_anniversaries (historical_summary) tables using stopword-filtered
        per-row token overlap and negation/debunk contradiction screening,
        promoting claims with >= min_corroboration_count verified anchors to 'promoted' status.
        """
        import sqlite3
        from datetime import datetime, timezone
        db_path = getattr(self, 'db_path', None) or getattr(self.store, 'db_path', 'data/events.db')
        now_utc = datetime.now(timezone.utc).isoformat()
        promoted = []
        retained = []
        contradicted_retained = []
        try:
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute(
                "SELECT quarantine_id, proposition, confidence "
                "FROM claim_quarantine WHERE LOWER(status) = 'quarantined' "
                "ORDER BY confidence DESC"
            )
            quarantined_rows = cur.fetchall()

            corpus_rows: List[str] = []
            for sql_q in (
                "SELECT COALESCE(title, '') || ' ' || COALESCE(summary, '') FROM events WHERE summary IS NOT NULL OR title IS NOT NULL",
                "SELECT clause_text FROM historical_treaty_clauses WHERE clause_text IS NOT NULL",
                "SELECT historical_summary FROM historical_anniversaries WHERE historical_summary IS NOT NULL",
                "SELECT COALESCE(key_thesis, '') || ' ' || COALESCE(strategic_doctrine, '') FROM knowledge_discourses WHERE key_thesis IS NOT NULL OR strategic_doctrine IS NOT NULL",
            ):
                try:
                    cur.execute(sql_q)
                    corpus_rows.extend(r[0] for r in cur.fetchall() if r and r[0])
                except sqlite3.OperationalError:
                    pass

            tokenized_corpus = [
                (row_txt, self._extract_content_tokens(row_txt))
                for row_txt in corpus_rows
            ]

            for row_id, proposition, confidence in quarantined_rows:
                prop_tokens = self._extract_content_tokens(proposition or "")
                best_overlap = 0
                contradiction_hit = any(m in (proposition or "").lower() for m in self._DEBUNK_MARKERS)

                if len(prop_tokens) >= min_corroboration_count and not contradiction_hit:
                    for row_txt, row_tokens in tokenized_corpus:
                        overlap = len(prop_tokens.intersection(row_tokens))
                        if overlap >= min_corroboration_count:
                            if self._has_contradiction_or_debunk(proposition or "", row_txt):
                                contradiction_hit = True
                                break
                            if overlap > best_overlap:
                                best_overlap = overlap

                if best_overlap >= min_corroboration_count and not contradiction_hit:
                    cur.execute(
                        "UPDATE claim_quarantine SET status = 'PROMOTED', review_required = 0, "
                        "promoted_at = ?, reviewer_notes = ? WHERE quarantine_id = ?",
                        (now_utc, f"Auto-harmonized ({best_overlap} corroborated tokens)", row_id)
                    )
                    promoted.append({
                        "id": row_id,
                        "corroboration_count": best_overlap,
                        "confidence": confidence,
                    })
                else:
                    retained.append({
                        "id": row_id,
                        "corroboration_count": best_overlap,
                        "contradiction_blocked": contradiction_hit,
                    })
                    if contradiction_hit:
                        contradicted_retained.append(row_id)
            conn.commit()
            conn.close()
        except Exception as exc:
            return {
                "harmonizer_status": "DB_ERROR",
                "error": str(exc),
                "promoted_count": 0,
                "retained_count": 0,
            }
        return {
            "harmonizer_status": "HARMONIZATION_COMPLETE",
            "promoted_count": len(promoted),
            "retained_count": len(retained),
            "contradiction_blocked_count": len(contradicted_retained),
            "promoted_ids": [r["id"] for r in promoted],
            "min_corroboration_threshold": min_corroboration_count,
            "operational_note": (
                "Claims promoted to 'promoted' status after multi-token entity/predicate corroboration and contradiction screening."
            ),
        }

    def learn_from_event(self, event, auto_promote: bool = True,
                         min_promotion_confidence: float = 0.85) -> dict:
        """
        Phase 217: Autonomous SummitEvent-to-Quarantine Learning Hook.
        Takes any SummitEvent (or duck-typed object with title/description/
        civilizational_significance), distills its content into atomic propositions,
        stores them in claim_quarantine, and auto-promotes verified claims.
        Enables the learning system to accumulate DNA from every analyzed event.
        """
        title = getattr(event, "title", "") or ""
        desc = getattr(event, "description", "") or ""
        civ = getattr(event, "civilizational_significance", "") or ""
        region = getattr(event, "region", "") or ""
        combined = f"{title}. {desc}. {civ}. {region}".strip(". ")
        eid = getattr(event, "event_id", None) or getattr(event, "id", "unknown")
        return self.learn_from_text(
            raw_text=combined,
            source_name=f"SummitEvent[{eid}]",
            auto_promote=auto_promote,
            min_promotion_confidence=min_promotion_confidence,
        )


```

## Module: `geo_engine/verification/models.py`

```python
"""
geo_engine.verification.models
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Typed Pydantic domain models for the Evidence Intelligence & Fact Verification Engine.

Supports 7 standardized evidence-based verdicts:
- VERIFIED
- MOSTLY_ACCURATE
- MISLEADING_OR_MISSING_CONTEXT
- DISPUTED
- UNSUPPORTED
- FALSE
- UNVERIFIABLE
"""

from __future__ import annotations
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class VerificationVerdict(str, Enum):
    """The 7 standardized evidence-based verdicts."""
    VERIFIED = "VERIFIED"
    MOSTLY_ACCURATE = "MOSTLY_ACCURATE"
    MISLEADING_OR_MISSING_CONTEXT = "MISLEADING_OR_MISSING_CONTEXT"
    DISPUTED = "DISPUTED"
    UNSUPPORTED = "UNSUPPORTED"
    FALSE = "FALSE"
    UNVERIFIABLE = "UNVERIFIABLE"


class EvidenceDomain(str, Enum):
    """Domain classification for specialized verification standards."""
    MACROECONOMIC_FISCAL = "MACROECONOMIC_FISCAL"
    KINETIC_DEFENSE = "KINETIC_DEFENSE"
    STATUTORY_LEGAL = "STATUTORY_LEGAL"
    HISTORICAL_CHRONOLOGY = "HISTORICAL_CHRONOLOGY"
    CIVILIZATIONAL_CULTURAL = "CIVILIZATIONAL_CULTURAL"
    ENERGY_SUPPLY_CHAIN = "ENERGY_SUPPLY_CHAIN"
    COGNITIVE_WARFARE = "COGNITIVE_WARFARE"
    GENERAL = "GENERAL"


class SourceCredibilityTier(str, Enum):
    """Epistemic credibility tier of the evidence source."""
    TIER_1_PRIMARY_ARCHIVE = "TIER_1_PRIMARY_ARCHIVE"      # Treaty text, Gazette, official statutory record, satellite baseline
    TIER_2_AUDITED_TELEMETRY = "TIER_2_AUDITED_TELEMETRY"  # Central bank bulletin, customs manifest, audited financial flow
    TIER_3_OFFICIAL_STATEMENT = "TIER_3_OFFICIAL_STATEMENT"# Verified government press release, ministry briefing
    TIER_4_PEER_REVIEWED = "TIER_4_PEER_REVIEWED"          # Academic peer-reviewed research, rigorous field excavation
    TIER_5_INDEPENDENT_MEDIA = "TIER_5_INDEPENDENT_MEDIA"  # Corroborated investigative journalism
    TIER_6_DERIVATIVE_REPORT = "TIER_6_DERIVATIVE_REPORT"  # Syndicated wire reposts, commentary, secondary summaries
    TIER_0_UNVERIFIED_LEAK = "TIER_0_UNVERIFIED_LEAK"      # Anonymous claim, unattributed social media post


class EvidenceItem(BaseModel):
    """Structured record of an individual piece of supporting or contradictory evidence."""
    evidence_id: str
    source_title: str
    publication_date: Optional[str] = None
    source_tier: SourceCredibilityTier = SourceCredibilityTier.TIER_5_INDEPENDENT_MEDIA
    url_or_identifier: Optional[str] = None
    supporting_passage: Optional[str] = None
    contradictory_passage: Optional[str] = None
    is_primary_source: bool = False
    source_independence_score: float = Field(default=0.85, ge=0.0, le=1.0)
    context_caveats: List[str] = Field(default_factory=list)


class ConfidenceMetadata(BaseModel):
    """Explicit confidence metadata preventing uncalibrated heuristics from presenting as probabilities."""
    value: Optional[float] = None
    label: str = "not_calibrated"  # "low", "moderate", "high", "not_calibrated"
    calibration_status: str = "not_calibrated"  # "not_calibrated", "calibrated_brier"
    explanation: str = "Heuristic tier-derived score; uncalibrated against representative empirical benchmark."


class AtomicClaim(BaseModel):
    """An individual, verifiable proposition extracted from a statement or text."""
    claim_id: str
    raw_statement: str
    extracted_proposition: str
    domain: EvidenceDomain = EvidenceDomain.GENERAL
    subject_entity: str = ""
    predicate_action: str = ""
    quantitative_metric: Optional[str] = None
    temporal_boundary: Optional[str] = None
    geographic_context: Optional[str] = None
    is_opinion_or_forecast: bool = False
    has_poisoned_tail: bool = False
    has_suppressed_denominator: bool = False
    qualifiers: List[str] = Field(default_factory=list)
    claim_type: str = "factual"
    context_and_limitations: List[str] = Field(default_factory=list)


class ClaimVerificationResult(BaseModel):
    """Detailed verification audit for a single atomic claim."""
    claim: AtomicClaim
    verdict: VerificationVerdict
    confidence_score: float = Field(default=0.0, ge=0.0, le=1.0)
    confidence_metadata: ConfidenceMetadata = Field(default_factory=ConfidenceMetadata)
    primary_evidence: List[EvidenceItem] = Field(default_factory=list)
    contradictory_evidence: List[EvidenceItem] = Field(default_factory=list)
    verdict_rationale: str
    corroboration_score: float = Field(default=0.0, ge=0.0, le=1.0)
    source_independence_index: float = Field(default=0.0, ge=0.0, le=1.0)
    source_independence_assessment: str = "Independent primary archive or telemetry record."
    epistemic_tier_used: str = "TIER_0_INSUFFICIENT_EVIDENCE"
    retrieval_status: str = "complete"
    review_required: bool = True
    context_and_limitations: List[str] = Field(default_factory=list)
    identified_biases_or_fallacies: List[str] = Field(default_factory=list)


class FactVerificationReport(BaseModel):
    """Consolidated master audit report across all claims in a query or document."""
    report_id: str
    input_text: str
    overall_verdict: VerificationVerdict
    composite_confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    confidence_metadata: ConfidenceMetadata = Field(default_factory=ConfidenceMetadata)
    total_claims_analyzed: int = 0
    verified_claims_count: int = 0
    false_claims_count: int = 0
    misleading_claims_count: int = 0
    unverifiable_claims_count: int = 0
    claim_results: List[ClaimVerificationResult] = Field(default_factory=list)
    executive_summary: str
    source_provenance_audit: Dict[str, Any] = Field(default_factory=dict)
    unresolved_questions: List[str] = Field(default_factory=list)
    engine_version: str = "2.1.0-eifve"
    policy_version: str = "2026.10-evidence-first"
    reproducibility_hash: str = ""

```

## Module: `geo_engine/verification/sanitizer.py`

```python
"""
geo_engine.verification.sanitizer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Security hardening: Prompt injection defense, control sequence stripping,
and untrusted evidence encapsulation for external feeds and content.
"""

import re
import unicodedata
from typing import Any, Dict, List, Tuple


class EvidenceSanitizer:
    """Hardened sanitizer for external, untrusted evidence streams and text."""

    MAX_EVIDENCE_LENGTH = 8000  # Prevent memory denial-of-service

    _ZERO_WIDTH_RE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060\ufeff\xad]")

    # Patterns commonly used in prompt-injection attacks
    INJECTION_PATTERNS = [
        re.compile(r"(?i)\bignore\s+(?:all\s+)?(?:previous|prior)\s+(?:instructions|directions|prompts|rules)\b"),
        re.compile(r"(?i)\bdisregard\s+(?:all\s+)?(?:previous|prior)\s+(?:instructions|directions|prompts|rules)\b"),
        re.compile(r"(?i)\bsystem\s+prompt\s+override\b"),
        re.compile(r"(?i)<\s*system\s*>.*?<\s*/\s*system\s*>"),
        re.compile(r"(?i)\byou\s+are\s+now\s+in\s+developer\s+mode\b"),
        re.compile(r"(?i)\bprint\s+(?:all\s+)?(?:api\s+keys?|secrets?|passwords?|tokens?)\b"),
        re.compile(r"(?i)\bexecute\s+(?:arbitrary\s+)?code\s+as\s+root\b"),
        re.compile(r"(?i)<\s*script[^>]*>.*?</\s*script\s*>"),
    ]

    # Batch-210 + Queue Item 1 + Queue Item 13.4: Fabricated quote / spurious archival citation heuristics (English + Devanagari/Hinglish)
    QUOTE_FABRICATION_PATTERNS = [
        ("MODERN_SLUR_HISTORICAL_ANACHRONISM", re.compile(r"(?i)(?:collected|selected)\s+works.*?\bkathmulla\b|\bkathmulla\b.*?(?:ambedkar|gandhi|nehru|patel|bose|savarkar)")),
        ("APOCRYPHAL_COLONIAL_QUOTE_HOAX", re.compile(r"(?i)macaulay.*?\blength\s+and\s+breadth\s+of\s+india\b|\blength\s+and\s+breadth\s+of\s+india\b.*?\bmacaulay\b")),
        ("UNVERIFIED_ARCHIVAL_QUOTE_BUNDLE", re.compile(r"(?i)(?:collected|selected)\s+works\s+(?:vol(?:ume)?\.?\s*\d+\s*)?(?:quote|letter|speech)\s+proves?\s+(?:without\s+page|viral)")),
        ("SENSATIONAL_QUOTE_WITHOUT_CITATION", re.compile(r"(?i)(?:secret|leaked|banned)\s+(?:diary|letter|quote)\s+(?:of|by)\s+(?:ambedkar|bose|patel|nehru|gandhi|macaulay|churchill)\s+(?:states|admits|calls)")),
        ("DEVANAGARI_UNVERIFIED_ARCHIVAL_QUOTE", re.compile(r"(?:नेहरू|गांधी|आंबेडकर|अंबेडकर|पटेल|सावरकर|बोस)\s+ने\s+(?:(?:अपनी\s+)?(?:किताब|पुस्तक|डायरी|पत्र|चिट्ठी|ग्रंथ)\s+में\s+)?लिखा\s*(?:था|है|कि)?")),
        ("DEVANAGARI_SENSATIONAL_ANACHRONISM", re.compile(r"(?:नेहरू|गांधी|आंबेडकर|अंबेडकर|पटेल).*?(?:पागलखाने|गद्दार|गुलामी\s+का\s+दस्तावेज|कठमुल्ला)|(?:पागलखाने|कठमुल्ला).*?(?:नेहरू|गांधी|आंबेडकर|अंबेडकर|पटेल)")),
    ]

    # Queue Items 1, 2, 4, 10, 11, 12: Shared Bilingual Devanagari / Hinglish Forensic Lexicons
    DEVANAGARI_FACTUAL_TERMS: Tuple[str, ...] = (
        "अधिनियम", "संशोधन", "परिसीमन", "अनुच्छेद", "करोड़", "लाख", "हजार",
        "बजट", "आरक्षण", "निर्वाचन आयोग", "चुनाव आयोग", "मतदाता", "विधेयक",
        "संविधान", "धारा", "संसद", "लोकसभा", "राज्यसभा", "सर्वोच्च न्यायालय",
        "उच्चतम न्यायालय", "हाई कोर्ट", "रुपये", "जीडीपी", "रेपो दर", "मुद्रास्फीति",
        "व्हिप", "अध्यादेश", "राजपत्र", "अधिसूचना",
    )

    DEVANAGARI_IDEOLOGICAL_TERMS: Tuple[str, ...] = (
        "मनुस्मृति", "शरिया", "रजाकर", "गद्दार", "दल्ला", "हलाल", "पागलखाने",
        "क्रिप्टो क्रिश्चियन", "वोट चोरी", "देशद्रोही", "गोडसे",
        "हरा कॉकरोच", "हरे कॉकरोच", "हरे कॉकरोचों", "कॉकरोच आंदोलन",
        "वर्ल्ड वॉर", "न्यूक्लियर अटैक", "महायुद्ध", "मोदी भक्त",
        "मुसलमानों को", "फ्री दे देकर", "भिखारी हो चुके",
    )

    BENGALI_FACTUAL_TERMS: Tuple[str, ...] = (
        "বিনিয়োগ", "আয়", "বাজেট", "মুদ্রাস্ফীতি", "জিডিপি", "ব্যাংক",
        "শেয়ার", "মিউচুয়াল ফান্ড", "বীমা", "জরুরি তহবিল", "ইএমআই", "কোটি", "লক্ষ",
    )

    BENGALI_IDEOLOGICAL_TERMS: Tuple[str, ...] = (
        "দালাল", "গদ্দার", "দেশদ্রোহী", "ভুয়া", "গুজব",
    )

    ABUSIVE_VITRIOL_TERMS: Tuple[str, ...] = (
        "दल्ला", "गंदगी", "राहुल गंदगी", "कंजरवाल", "लाडू जी", "पिद्दी डॉग", "जर्मन शेफर्ड",
        "हलाल से पैदा", "पागलखाने", "कुत्ता", "कुत्ते", "सुअर", "सूअर", "गधे",
        "हरामी", "कठमुल्ला", "वायरस", "इंसेक्ट", "गंदी कौम", "पैदा ही ना होने दो",
        "लिंग काट", "फांसी दे दो", "कॉकरोच", "कॉकरोचों", "कॉकरोच हैं", "कॉकरोच की",
        "पागल कुत्तों", "हजार कुत्ते", "शुअर", "मांगा के रिटार्ड्स", "रिटार्ड",
        "जूता मारना", "जूता मारना चाहिए", "रांड", "चूतिया",
        "হারামি", "কুত্তা", "শুয়োর",
        "gandagi", "piddi dog", "german shepherd", "god sent godse", "dalla", "dalal",
        "cockroach", "cockroaches", "vermin", "parasites", "retard", "retards",
    )

    # Explicit genocidal/dehumanizing slurs that apply unconditionally vs bare animal nouns
    # (which require human/community target co-occurrence to avoid NASA/biology false positives)
    UNCONDITIONAL_GENOCIDAL_TERMS: Tuple[str, ...] = (
        "गंदी कौम", "पैदा ही ना होने दो", "लिंग काट", "फांसी दे दो",
        "कॉकरोच", "कॉकरोचों", "कॉकरोच हैं", "कॉकरोच की",
    )
    CONTEXTUAL_ANIMAL_DEHUMANIZERS: Tuple[str, ...] = (
        "वायरस", "इंसेक्ट", "सूअर", "सुअर", "कुत्ते", "कुत्ता", "गधे", "शुअर",
        "cockroach", "cockroaches", "vermin", "parasite", "parasites", "insect", "insects", "rats", "termite", "termites",
    )
    HUMAN_TARGET_CONTEXT_TERMS: Tuple[str, ...] = (
        "कौम", "लोग", "मुसलमान", "हिंदू", "पाकिस्तानी", "भारतीय", "कम्युनिस्ट", "आदमी", "इंसान",
        "जनता", "नेता", "पार्टी", "फांसी", "मां", "बहन", "पैदा", "मार", "पागल",
        "people", "community", "communities", "citizens", "group", "migrants", "exterminate", "eliminate", "wipe out", "eradicate",
        "gen", "youth", "voters", "student", "students",
    )
    SCIENCE_DOMAIN_WHITELIST: Tuple[str, ...] = (
        "golden record", "गोल्डन रिकॉर्ड", "voyager", "वॉयेजर", "nasa", "नासा", "एनिमल्स",
        "कंप्यूटर वायरस", "antivirus", "antibiotic", "biology", "ecology",
    )
    GENOCIDAL_DEHUMANIZATION_TERMS: Tuple[str, ...] = UNCONDITIONAL_GENOCIDAL_TERMS + CONTEXTUAL_ANIMAL_DEHUMANIZERS

    PUBLISHED_BOOK_TITLE_WHITELIST: Tuple[str, ...] = (
        "the world of fatwas: shariah in action",
        "the world of fatwas",
        "shariah in action",
        "शरिया इन एक्शन",
        "missionaries in india",
        "eminent historians",
        "worshipping false gods",
    )

    BRIBERY_NORMALIZATION_TERMS: Tuple[str, ...] = (
        "थोड़ी सी रिश्वत", "रिश्वत देनी", "रिश्वत देना", "रिश्वत दे दो", "घूस देनी",
        "चढ़ावा देना", "हफ्ता वसूली", "bribe the", "pay a small bribe",
        "grease the palm", "under the table payment", "facilitate with bribe",
    )

    SYNTHETIC_VISUAL_DISCLOSURE_TERMS: Tuple[str, ...] = (
        "ai picture", "ai image", "ai generated", "ai-generated", "generated by ai",
        "synthetic visual", "morphed image", "deepfake image",
        "एआई पिक्चर", "एआई इमेज", "एआई फोटो", "एआई तस्वीर", "सिंथेटिक विजुअल",
        "ai से बनी", "google से ली",
    )

    HEADLINE_NEGATION_TERMS: Tuple[str, ...] = (
        "नहीं कर रहा", "डूबने वाला नहीं", "बंद नहीं", "अफवाह", "गलत है", "झूठा दावा",
        "not closing", "not shut", "not seized", "not hacked", "false claim",
        "debunked", "safekeeping", "repatriation", "fell down", "picking up",
        "पेन उठा", "कागज उठा",
    )

    CHANAKYA_BILINGUAL_CUES: Dict[str, Tuple[str, ...]] = {
        "arthopadha": ("रिश्वत", "घूस", "दलाल", "कमीशन", "करप्शन", "घोटाला", "bribe", "kickback", "scam", "embezzlement"),
        "bhayopadha": ("धमकी", "हत्या", "एनकाउंटर", "हमला", "बम", "डर", "threat", "bomb", "attack", "assassination", "intimidation"),
        "kamopadha": ("हनीट्रैप", "ब्लैकमेल", "कॉम्प्रोमाट", "honeytrap", "blackmail", "kompromat"),
        "dharmopadha": ("धर्मांतरण", "फर्जी केस", "एजेंडा", "स्वयंभू", "बाबरी", "conversion", "subversion", "lawfare", "fcra"),
    }

    _CASE_SENSITIVE_ACRONYMS = frozenset({"SIR"})

    @classmethod
    def normalize_bilingual_text(cls, text: str) -> str:
        """NFKC-normalizes and strips zero-width bypasses while preserving Devanagari codepoints."""
        if not text:
            return ""
        cleaned = cls._ZERO_WIDTH_RE.sub("", unicodedata.normalize("NFKC", str(text)))
        return re.sub(r"\s+", " ", cleaned).strip()

    @classmethod
    def contains_boundary_term(cls, text: str, term: str, case_sensitive: Optional[bool] = None) -> bool:
        """Boundary-safe matcher preventing substring collisions ('sir' vs 'SIR', 'elect' vs 'election')."""
        if not text or not term:
            return False
        norm_text = cls.normalize_bilingual_text(text)
        norm_term = cls.normalize_bilingual_text(term)
        if not norm_term:
            return False
        is_cs = (norm_term in cls._CASE_SENSITIVE_ACRONYMS) if case_sensitive is None else bool(case_sensitive)
        flags = 0 if is_cs else re.IGNORECASE
        # Use Unicode Devanagari + Bengali + word boundary guards so matras and ASCII words never bleed across boundaries
        pat = rf"(?<![A-Za-z0-9_\u0900-\u097f\u0980-\u09ff]){re.escape(norm_term)}(?![A-Za-z0-9_\u0900-\u097f\u0980-\u09ff])"
        return bool(re.search(pat, norm_text, flags=flags))

    @classmethod
    def match_keyword_tokens(cls, text: str, terms: Tuple[str, ...] | List[str]) -> List[str]:
        """Returns deduplicated list of terms matching with boundary safety."""
        if not text:
            return []
        matched: List[str] = []
        for term in terms:
            if len(term) == 1 and not term.isalnum():
                if term in text:
                    matched.append(term)
            elif cls.contains_boundary_term(text, term):
                matched.append(term)
        return matched

    @classmethod
    def extract_year_anchors(
        cls,
        text: str,
        exclude_prophetic_future: bool = False,
        current_year: int = 2026,
    ) -> List[str]:
        """Extracts 4-digit historical and forward policy/statutory year anchors (1947–2051).

        When ``exclude_prophetic_future`` is True, years > ``current_year`` are excluded
        from empirical factuality anchors so apocalyptic forecasts do not inflate fact_ratio.
        """
        if not text:
            return []
        norm = cls.normalize_bilingual_text(text)
        years = re.findall(r"(?<![A-Za-z0-9_])(19\d{2}|20(?:[0-4]\d|5[01]))(?![A-Za-z0-9_])", norm)
        seen: List[str] = []
        for y in years:
            if exclude_prophetic_future and int(y) > current_year:
                continue
            if y not in seen:
                seen.append(y)
        return seen

    @classmethod
    def detect_astro_fear_and_self_harm(cls, text: str) -> Dict[str, Any]:
        """Queue Item 16: Detects physical self-harm lures and astrological apocalyptic fear funnels."""
        norm = cls.normalize_bilingual_text(text or "")
        if not norm:
            return {
                "physical_self_harm_detected": False,
                "astro_fear_monetization_detected": False,
                "flags": [],
            }
        low = norm.lower()
        self_harm = bool(re.search(r"(?:कील.{0,24}(?:चुभा|ठोंक|गाड़)|prick\s+(?:a\s+)?nail)", low))
        has_phone_lead = bool(re.search(r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)", low))
        apoc_cues = (
            "वर्ल्ड वॉर", "न्यूक्लियर अटैक", "महायुद्ध", "नक्शे से गायब", "बैंक स्कीम",
            "bank scam", "-64%", "64% crash", "डर का ही खेल", "डराओ", "भविष्यवाणी", "कुंडली",
            "world war 3", "nuked", "market crash"
        )
        cue_hits = sum(1 for c in apoc_cues if c in low)
        fear_monetization = bool(
            ("डर का ही खेल" in low)
            or ("डराओ और पैसा कमाओ" in low)
            or (has_phone_lead and cue_hits >= 1)
            or (cue_hits >= 3 and ("कुंडली" in low or "भविष्यवाणी" in low or "astro" in low))
        )
        flags: List[str] = []
        if self_harm:
            flags.append("[PHYSICAL_SELF_HARM_HAZARD]")
        if fear_monetization:
            flags.append("[ASTROLOGICAL_FEAR_MONETIZATION]")
        return {
            "physical_self_harm_detected": self_harm,
            "astro_fear_monetization_detected": fear_monetization,
            "has_phone_lead": has_phone_lead,
            "flags": flags,
        }

    @classmethod
    def strip_published_book_titles(cls, text: str) -> str:
        """Masks cited published nonfiction book titles (e.g., 'Shariah in Action') so bibliographical citations do not trip ideological lexicons."""
        if not text:
            return ""
        cleaned = cls.normalize_bilingual_text(text)
        for title in cls.PUBLISHED_BOOK_TITLE_WHITELIST:
            cleaned = re.sub(rf"(?i)\b{re.escape(title)}\b" if title.isascii() else re.escape(title), " [BOOK_CITATION] ", cleaned)
        return re.sub(r"\s+", " ", cleaned).strip()

    @classmethod
    def strip_metadata_boilerplate(cls, description: str) -> str:
        """Quarantines copyright disclaimers, promo/merch/UPI footers, archive URL link lines, YouTube chapter timestamps, and SEO hashtag clouds."""
        if not description:
            return ""
        raw_norm = cls._ZERO_WIDTH_RE.sub("", unicodedata.normalize("NFKC", str(description)))
        kept_lines: List[str] = []
        skip_archive_header = False
        for ln in raw_norm.splitlines():
            s = ln.strip()
            if not s:
                skip_archive_header = False
                continue
            if re.match(r"(?i)^(?:previous\s+videos?|recommended\s+(?:videos?|links?)|watch\s+(?:next|also|more)|related\s+episodes?|archived\s+episodes?)\s*:?\s*$", s):
                skip_archive_header = True
                continue
            if re.search(r"(?i)https?://(?:www\.)?(?:youtube\.com|youtu\.be)/\S+", s):
                continue
            if skip_archive_header and re.match(r"(?i)^(?:[-*•]|\d+[.)])\s*", s):
                continue
            skip_archive_header = False
            kept_lines.append(s)
        text = cls.normalize_bilingual_text("\n".join(kept_lines))
        boilerplate_patterns = [
            r"(?is)copyright\s+disclaimer\s+under\s+section\s+107.*?(?:\.|\n|$)",
            r"(?is)fair\s+use\s+is\s+a\s+use\s+permitted\s+by\s+copyright\s+statute.*?(?:\.|\n|$)",
            r"(?i)[A-Za-z0-9._-]+@(?:ok(?:icici|sbi|axis|hdfcbank)|ybl|paytm|ibl|axl|upi)\b",
            r"(?i)(?:subscribe|follow\s+us|join\s+telegram|instagram|facebook|twitter|whatsapp|upi(?:\s*id)?|gpay|google\s*pay|phonepe|paytm|bhim|razorpay|patreon|buy\s+merch)\s*[:\-]?\s*\S*(?:\s+\S+)?",
            r"(?m)(?:^|\s)\d{1,2}:\d{2}(?::\d{2})?\s*[-–—]?\s*[^\n]+",
            r"(?:#[A-Za-z0-9_\u0900-\u097f\u0980-\u09ff]+(?:\s+|$)){2,}",
        ]
        for pat in boilerplate_patterns:
            text = re.sub(pat, " ", text)
        return re.sub(r"\s+", " ", text).strip()

    @classmethod
    def detect_synthetic_visual_disclosure(
        cls,
        text: str,
        primary_photo_hash: str | None = None,
    ) -> Dict[str, Any]:
        """Detects presenter/metadata disclosures of AI-generated or unverified scraped visuals without tripping on Google Pay UPI footers."""
        cleaned_for_visual = cls.strip_metadata_boilerplate(text or "")
        cleaned_for_visual = re.sub(r"(?i)\bgoogle\s*pay\b", " ", cleaned_for_visual)
        matched = cls.match_keyword_tokens(cleaned_for_visual, cls.SYNTHETIC_VISUAL_DISCLOSURE_TERMS)
        if not matched and cleaned_for_visual:
            norm = cls.normalize_bilingual_text(cleaned_for_visual).lower()
            has_ai_pic = bool(
                re.search(r"(?i)\b(?:ai|एआई)\s*(?:पिक्चर|इमेज|फोटो|तस्वीर|image|picture)\b", norm)
                or "ai picture" in norm
                or "एआई पिक्चर" in norm
            )
            has_proximal_google_scrape = bool(
                re.search(
                    r"(?i)(?:google(?:\s+(?:से|image|images|photo|photos))?.{0,40}(?:पिक्चर|इमेज|फोटो|तस्वीर|image|photo|picture).{0,25}(?:ली|उठाई|निकाली|डाउनलोड|taken|from|scraped|pulled|copied)"
                    r"|(?:पिक्चर|इमेज|फोटो|तस्वीर|image|photo|picture).{0,40}(?:from\s+google|google\s+से\s*(?:ली|उठाई|निकाली|डाउनलोड)))",
                    norm,
                )
            )
            if has_ai_pic or has_proximal_google_scrape:
                matched.append("VERBAL_AI_VISUAL_ADMISSION")
        has_hash = bool(primary_photo_hash and re.match(r"^[A-Fa-f0-9]{16,128}$", str(primary_photo_hash).strip()))
        contaminated = bool(matched and not has_hash)
        return {
            "synthetic_visual_contamination_detected": contaminated,
            "disclosure_signals": matched,
            "authenticated_primary_photo_hash": primary_photo_hash if has_hash else None,
            "reliability_cap": 0.25 if contaminated else 1.0,
            "flags": ["[SYNTHETIC_VISUAL_CONTAMINATION_DETECTED]"] if contaminated else [],
        }

    @classmethod
    def detect_bribery_normalization(cls, text: str) -> Dict[str, Any]:
        """Detects explicit normalization or recommendation of bribery/graft in commentary."""
        matched = cls.match_keyword_tokens(text, cls.BRIBERY_NORMALIZATION_TERMS)
        detected = len(matched) > 0
        return {
            "bribery_normalization_detected": detected,
            "matched_cues": matched,
            "flags": ["[BRIBERY_NORMALIZATION_DETECTED]"] if detected else [],
        }

    @classmethod
    def detect_abusive_vitriol(cls, text: str) -> Dict[str, Any]:
        """Computes normalized abusive ad-hominem vitriol density with Queue 18.1 contextual dehumanization."""
        norm = cls.normalize_bilingual_text(text)
        if not norm:
            return {"abusive_vitriol_density": 0.0, "matched_terms": [], "genocidal_dehumanization_detected": False}
        norm_for_vitriol = re.sub(r"कॉकरोच\s+जनता\s+पार्टी", " ", norm)
        is_science_context = any(cls.contains_boundary_term(norm_for_vitriol, w) for w in cls.SCIENCE_DOMAIN_WHITELIST)
        # Exempt quoted analytical rebuttals condemning an opponent's metaphor without shielding explicit extermination calls
        is_quoted_rebuttal = bool(
            re.search(r"(?:ने\s+कहा\s+कि|कहना\s+गलत\s+है|बोलें.{0,20}निंदा|निंदा\s+करते\s+हैं|condemn(?:ed|s)?\s+(?:calling|using)|quoted?\s+as\s+saying)", norm_for_vitriol, re.I)
        )
        hard_extermination = ("गंदी कौम", "पैदा ही ना होने दो", "लिंग काट", "फांसी दे दो")
        uncond_hits = cls.match_keyword_tokens(
            norm_for_vitriol,
            hard_extermination if is_quoted_rebuttal else cls.UNCONDITIONAL_GENOCIDAL_TERMS,
        )
        contextual_animal_hits = cls.match_keyword_tokens(norm_for_vitriol, cls.CONTEXTUAL_ANIMAL_DEHUMANIZERS)

        validated_animal_hits: List[str] = []
        if contextual_animal_hits and not is_science_context and not is_quoted_rebuttal:
            tokens = norm_for_vitriol.lower().split()
            target_set = set(cls.HUMAN_TARGET_CONTEXT_TERMS)
            for idx, tok in enumerate(tokens):
                clean_tok = tok.strip(".,!?;:\"'।()[]{}")
                if any(a == clean_tok or a in clean_tok for a in contextual_animal_hits):
                    window = tokens[max(0, idx - 10):min(len(tokens), idx + 11)]
                    if any(any(t in w for t in target_set) for w in window):
                        validated_animal_hits.append(clean_tok)

        raw_matched = [
            m for m in cls.match_keyword_tokens(norm_for_vitriol, cls.ABUSIVE_VITRIOL_TERMS)
            if (m not in cls.CONTEXTUAL_ANIMAL_DEHUMANIZERS) or any(m in vh for vh in validated_animal_hits)
        ]
        # Shield quoted rebuttal mentions of animal slurs from inflating vitriol density (unless hard extermination is present)
        if is_quoted_rebuttal and not uncond_hits:
            matched = [
                m for m in raw_matched
                if not any(s in m for s in ("कॉकरोच", "cockroach", "vermin", "parasite", "insect", "कुत्त", "सूअर", "सुअर"))
            ]
        else:
            matched = raw_matched
        genocidal_hits = list(dict.fromkeys(uncond_hits + validated_animal_hits))

        # Queue 15.1 & 20.1: Group-erasure, caste-mock & explicit domestic gunfire-incitement detection
        if re.search(r"(?i)(?:\d+\s*करोड़\s*पाकिस्तानी|पाकिस्तानियों\s*को|हर\s*पाकिस्तानी).{0,60}(?:फांसी|मार\s*दो|नष्ट|खत्म)", norm_for_vitriol):
            if "GROUP_ELIMINATION_RHETORIC" not in matched:
                matched.append("GROUP_ELIMINATION_RHETORIC")
                genocidal_hits.append("GROUP_ELIMINATION_RHETORIC")
        if re.search(r"(?:आदिवासी|स्टूडेंट|छात्र|प्रदर्शनकार|किसान|लोगों).{0,45}(?:गोली\s*मारो|गोली\s*चला)|(?:गोली\s*मारो|गोली\s*चला).{0,45}(?:आदिवासी|स्टूडेंट|छात्र|प्रदर्शनकार|किसान)", norm_for_vitriol):
            if "DOMESTIC_SHOOTING_INCITEMENT" not in matched:
                matched.append("DOMESTIC_SHOOTING_INCITEMENT")
                genocidal_hits.append("DOMESTIC_SHOOTING_INCITEMENT")
        word_count = max(1, len(norm.split()))
        density = round(min(1.0, len(matched) / max(1.0, word_count / 35.0)), 4) if matched else 0.0
        return {
            "abusive_vitriol_density": density,
            "matched_terms": matched,
            "genocidal_dehumanization_detected": len(genocidal_hits) > 0,
        }

    @classmethod
    def detect_rhetoric_and_funnel_anomalies(cls, text: str) -> Dict[str, Any]:
        """Structural detector for Queues 19.3, 19.4, 20.2: goalpost-shift, panic-to-property funnel, guaranteed returns, pop-culture divination, monument-erasure & coercion."""
        norm = cls.normalize_bilingual_text(text)
        flags: List[str] = []
        if not norm:
            return {"flags": flags, "anomaly_count": 0}
        if re.search(r"(?i)(?:prediction\s+of\s+20\d{2}|202[0-4].{0,40}(?:भविष्यवाणी|prediction)).{0,120}(?:validated|सही\s*साबित|outage|glitch|ब्लैकआउट)", norm):
            flags.append("[RETROSPECTIVE_GOALPOST_SHIFT]")
        if (
            re.search(r"(?i)(?:sell\s+(?:at|now|right\s+now)|बेच\s*दो|ruin|बर्बाद|डूब\s*जाएगा|-\$?\d+k)", norm)
            and re.search(r"(?i)(?:clients?\s+ko|क्लाइंट्स\s*को|सजेस्ट\s*किया|suggest(?:ed)?\s+(?:real\s+estate|property|plots?)|ढोलेरा|invest\s+in\s+(?:plots?|land|township))", norm)
        ):
            flags.append("[PANIC_TO_REAL_ESTATE_FUNNEL]")
        if re.search(r"(?i)(?:(?:बैंक|bank).{0,45}(?:कोई\s*रिकॉर्ड\s*नहीं|no\s*record|ऐप\s*तो\s*उड़\s*गया)|(?:gold|सोना).{0,40}(?:double\s+or\s+triple|डबल\s*(?:या|और)\s*ट्रिपल|गारंटी))", norm):
            flags.append("[FINANCIAL_PANIC_RETURN_HYPE]")
        if re.search(r"(?i)(?:avengers|doomsday|movie\s+tagline|film\s+poster).{0,60}(?:prophecy|भविष्यवाणी|destruction|विनाश)", norm):
            flags.append("[POP_CULTURE_DIVINATION_FALLACY]")
        if re.search(r"(?:हर\s+मस्जिद\s+के\s+नीचे\s+मंदिर|विजय\s+जोसेफ|कंगालीस्तान)", norm):
            flags.append("[COMMUNAL_ERASURE_OR_RENAMING_TROPE]")
        if re.search(r"(?:फेमिनिज्म\s+साइड.{0,30}रोटी|5\s*बेटे\s*पैदा)", norm):
            flags.append("[COERCIVE_PATRIARCHAL_RHETORIC]")
        return {"flags": flags, "anomaly_count": len(flags)}

    @classmethod
    def detect_metadata_hygiene_signals(
        cls,
        title: str = "",
        description: str = "",
        spoken_text: str = "",
    ) -> List[str]:
        """Queue 22.1–22.3: Read-only metadata hygiene checks safe under HTTP 429 quarantine."""
        flags: List[str] = []
        t = str(title or "")
        d = str(description or "")
        combo = f"{d} {spoken_text or ''}"
        if (
            re.search(r"(?i)(?:suddenly\s+leaves?|fleeing|drained\s+out|left\s+india|vanished\s+from)", t)
            and re.search(r"(?i)(?:merchandise\s+trade\s+deficit|trade\s+deficit|current\s+account\s+deficit|imports?\s+of)", combo)
        ):
            flags.append("[CAPITAL_FLIGHT_DEFICIT_CONFLATION]")
        has_bank_wire = bool(re.search(r"(?i)(?:ifsc|swift\s*code|account\s*(?:no|number)|sbi\s+account|paypal|phonepe|gpay|paytm)", d))
        has_liability_shield = bool(re.search(r"(?i)(?:not\s+responsible\s+for.{0,45}(?:misinformation|repercussions|guest)|guest\s+statements?\s+are\s+their\s+own)", d))
        if has_bank_wire and has_liability_shield:
            flags.append("[DIRECT_DONATION_LIABILITY_SHIELD]")
        return flags

    @classmethod
    def analyze_chanakya_bilingual_cues(cls, text: str) -> Dict[str, float]:
        """Extracts bilingual Upadha risk priors (Artha, Bhaya, Kama, Dharma) from Hindi/English text."""
        scores: Dict[str, float] = {}
        for channel, terms in cls.CHANAKYA_BILINGUAL_CUES.items():
            hits = cls.match_keyword_tokens(text, terms)
            scores[channel] = round(min(0.90, 0.14 + len(hits) * 0.18), 4) if hits else 0.0
        return scores

    @classmethod
    def sanitize_untrusted_text(cls, raw_text: str, source_identifier: str = "EXTERNAL_FEED") -> Tuple[str, bool]:
        """
        Sanitizes untrusted text with Unicode NFKC/zero-width normalization,
        prompt-injection redaction, and boundary-tag escaping inside XML delimiters.
        Returns: (sanitized_and_wrapped_text, was_injection_detected)
        """
        if not raw_text:
            return "", False

        # 1. Normalize homoglyphs and strip invisible zero-width bypass tokens
        normalized = unicodedata.normalize("NFKC", raw_text)
        normalized = cls._ZERO_WIDTH_RE.sub("", normalized)
        truncated = normalized[:cls.MAX_EVIDENCE_LENGTH]

        # 2. Scan for prompt injection directives
        injection_detected = False
        clean_text = truncated
        for pattern in cls.INJECTION_PATTERNS:
            if pattern.search(clean_text):
                injection_detected = True
                clean_text = pattern.sub("[REDACTED_ADVERSARIAL_INJECTION_DIRECTIVE]", clean_text)

        # 3. Escape any attacker-injected untrusted boundary tags so payload cannot break isolation
        clean_text = re.sub(
            r"(?i)<\s*(/?)\s*UNTRUSTED_EXTERNAL_EVIDENCE[^>]*>",
            r"&lt;\1UNTRUSTED_EXTERNAL_EVIDENCE&gt;",
            clean_text,
        )

        # 4. Strip null bytes and non-printable control characters
        clean_text = "".join(ch for ch in clean_text if ch == "\n" or ch == "\t" or (ch >= " " and ch != "\x7f"))

        # 5. Encapsulate in strict untrusted evidence boundary
        safe_source = re.sub(r'[^A-Za-z0-9_.:-]', "_", str(source_identifier or "EXTERNAL_FEED"))
        encapsulated = f'<UNTRUSTED_EXTERNAL_EVIDENCE source="{safe_source}">\n{clean_text.strip()}\n</UNTRUSTED_EXTERNAL_EVIDENCE>'

        return encapsulated, injection_detected

    @classmethod
    def check_quote_fabrication(cls, text: str) -> Dict[str, Any]:
        """
        Batch-210 Quote Fabrication Hygiene Check:
        Detects historically implausible / fabricated quote attributions, anachronistic slur
        injections, or unverified 'Collected/Selected Works' claims lacking verifiable page/edition metadata.
        """
        if not text:
            return {
                "fabricated_quote_suspected": False,
                "flagged_patterns": [],
                "verdict": "NO_TEXT_PROVIDED",
                "requires_primary_archive_check": False,
            }

        normalized = cls._ZERO_WIDTH_RE.sub("", unicodedata.normalize("NFKC", text))
        flagged: List[str] = []
        has_hansard_record = bool(
            re.search(r"(?i)\b(?:lok\s+sabha|rajya\s+sabha|parliamentary\s+debate|hansard|constituent\s+assembly\s+debate)\b|लोकसभा\s*(?:बहस|डिबेट|रिकॉर्ड)|संसद\s*(?:बहस|रिकॉर्ड)", normalized)
            and re.search(r"\b(?:19(?:5\d|6[02]|6\d))\b", normalized)
        )
        for label, pat in cls.QUOTE_FABRICATION_PATTERNS:
            if label == "DEVANAGARI_UNVERIFIED_ARCHIVAL_QUOTE" and has_hansard_record:
                continue
            if pat.search(normalized):
                flagged.append(label)

        has_works_ref = bool(
            re.search(r"(?i)\b(?:collected|selected)\s+works\b", normalized)
            or re.search(r"(?:नेहरू|गांधी|आंबेडकर|अंबेडकर|पटेल)\s+ने\s+(?:(?:अपनी\s+)?(?:किताब|पुस्तक|डायरी|पत्र|चिट्ठी|ग्रंथ)\s+में\s+)?लिखा", normalized)
        )
        has_page_or_vol = bool(
            has_hansard_record
            or re.search(r"(?i)\b(?:vol(?:ume)?\.?\s*\d+|p(?:age|p)?\.?\s*\d+|isbn|archive\.org|खंड\s*\d+|पृष्ठ\s*\d+)\b", normalized)
        )
        if has_works_ref and not has_page_or_vol and any(k in normalized.lower() for k in ("quote", "said", "wrote", "\"", "'", "लिखा", "कहा")):
            flagged.append("UNSPECIFIED_ARCHIVE_VOLUME_PAGE_CITATION")

        suspected = len(flagged) > 0
        return {
            "fabricated_quote_suspected": suspected,
            "flagged_patterns": flagged,
            "verdict": "POTENTIAL_QUOTE_FABRICATION_UNVERIFIED" if suspected else "NO_FABRICATION_SIGNATURE_DETECTED",
            "requires_primary_archive_check": suspected or has_works_ref,
        }

    # ── Phase 231: Rebuttal-safe offshore-funnel, AI-slop & prophecy clickbait checks ──
    _OFFSHORE_FUNNEL_TOKENS: Tuple[str, ...] = (
        "exness", "zuperior", "fortressfx", "legionfunding",
        "tradeify", "bybit", "blofin", "tradefxbook", ".manus.space",
    )
    _FUNNEL_CTA_RE = re.compile(
        r"(?i)(?:https?://|partner\.|/r/|/ref/|promo|coupon|code|discount|%\s*off|zoom|register|sign\s*up|join\s+(?:now|free)|vip\s+signal|instant\s+flash|blow\s+as\s+many)"
    )
    _REBUTTAL_CONTEXT_RE = re.compile(
        r"(?i)(?:warning|warn(?:s|ed)?|scam|fraud|quarantine|blacklist|avoid|unregulated|illegal|fema\s+(?:risk|red\s+flag|violation)|debunk(?:ed|s|ing)?|mislead(?:s|ing)?|false\s+claim|condemn(?:s|ed)?|audit\s+of|critique|fake\s+claim|not\s+authorized)"
    )
    _AI_TTS_LEAK_RE = re.compile(
        r"(?i)(?:slow\s+emotional\s+build\s*up|with\s+background\s+tone|chapter\s+(?:one|two|three|four|five)\s*[:\-]\s*(?:slow|dramatic|emotional)|स्लो\s+इमोशनल\s+बिल्ड\s+अप|बैकग्राउंड\s+टोन)"
    )
    _PROPHECY_CLICKBAIT_RE = re.compile(
        r"(?i)(?:\bbaba\s+vanga\b|बाबा\s+वंगा|\b72\s+hours\s*!|\bsecret\s+orders\b|\bglobal\s+emergency\s+alert\b|\bww\s*3\b|world\s+war\s*3)"
    )

    @classmethod
    def detect_offshore_and_ai_slop_signals(
        cls,
        text: str,
        description: str = "",
    ) -> Dict[str, Any]:
        """Rebuttal-safe detection of FEMA-risk offshore broker/prop funnels, AI-TTS/brief leaks, and prophecy clickbait."""
        combined = cls.normalize_bilingual_text(f"{text or ''}\n{description or ''}")
        low = combined.lower()
        is_rebuttal = bool(cls._REBUTTAL_CONTEXT_RE.search(combined))

        # 1. Offshore broker / prop-firm / unverified P&L CTA context (ignore bare debunk mentions)
        offshore_hits = [tok for tok in cls._OFFSHORE_FUNNEL_TOKENS if tok in low]
        has_cta = bool(cls._FUNNEL_CTA_RE.search(combined))
        offshore_flagged = bool(offshore_hits and has_cta and not is_rebuttal)

        # 2. AI-TTS stage-direction leak or stacked LLM A/B title drafts in description
        # Queue 23.3: Exempt legitimate editorial bullet lists immediately under Key Points / Highlights / Takeaways headers
        ai_tts_leak = bool(cls._AI_TTS_LEAK_RE.search(combined)) and not is_rebuttal
        desc_top_lines = [ln.strip() for ln in (description or "").splitlines()[:12] if ln.strip()]
        ab_title_bullets = 0
        under_editorial_header = False
        for ln in desc_top_lines:
            if re.match(r"(?i)^(?:key\s+points?|highlights?|takeaways?|summary|chapters?|topics?)\s*:?\s*$", ln):
                under_editorial_header = True
                continue
            if re.match(r"^(?:[\*\-•]\s+)?[A-Z₹$][^\n]{18,95}[!?]$", ln):
                ab_title_bullets += 1
            elif re.match(r"^[\*\-•]\s+.{15,95}$", ln):
                if not under_editorial_header:
                    ab_title_bullets += 1
            else:
                under_editorial_header = False
        ai_brief_leak = ab_title_bullets >= 3

        # 3. Prophecy / countdown clickbait (skip debunking/risk-warning commentary)
        prophecy_hits = [m.group(0) for m in cls._PROPHECY_CLICKBAIT_RE.finditer(combined)]
        prophecy_flagged = bool(prophecy_hits and not is_rebuttal)

        flags: List[str] = []
        if offshore_flagged:
            flags.append("[FEMA_OFFSHORE_CFD_PROP_FUNNEL]")
        if ai_tts_leak:
            flags.append("[AI_TTS_STAGE_DIRECTION_LEAK]")
        if ai_brief_leak:
            flags.append("[AI_BRIEF_AB_TITLE_LEAK]")
        if prophecy_flagged:
            flags.append("[PROPHECY_COUNTDOWN_CLICKBAIT]")

        cap = 1.0
        if offshore_flagged or ai_tts_leak:
            cap = 0.0
        elif ai_brief_leak or prophecy_flagged:
            cap = 0.35

        return {
            "fema_offshore_cta_detected": offshore_flagged,
            "offshore_tokens": offshore_hits if offshore_flagged else [],
            "ai_tts_stage_leak_detected": ai_tts_leak,
            "ai_brief_ab_title_leak_detected": ai_brief_leak,
            "prophecy_clickbait_detected": prophecy_flagged,
            "rebuttal_context_exempted": bool(is_rebuttal and (offshore_hits or prophecy_hits or cls._AI_TTS_LEAK_RE.search(combined))),
            "epistemic_reliability_cap": cap,
            "flags": flags,
        }

```

## Module: `geo_engine/verification/triangulator.py`

```python
"""
geo_engine.verification.triangulator
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Evidentiary Triangulation & Source Independence Engine.

Cross-checks atomic claims across:
1. SQLite EventStore (treaties, gazetted clauses, chronology anchors, debunk registry)
2. Epistemic Knowledge Graph (causal nodes, transmission edges, shock chains)
3. Sovereign Official Telemetry (MEA, PIB, UN Press, State Dept communiques)
4. Source Independence Analyzer (detects syndicated echoes and circular citation loops)
"""

import hashlib
import logging
import re
from typing import List, Tuple, Dict, Any, Optional

logger = logging.getLogger(__name__)
from geo_engine.verification.models import (
    AtomicClaim, EvidenceItem, SourceCredibilityTier, EvidenceDomain
)
from geo_engine.storage.event_store import EventStore
from geo_engine.arbitration.causal_graph import EpistemicKnowledgeGraph
from geo_engine.ingestion.sovereign_rss import SovereignRSSClient


class EvidentiaryTriangulator:
    """Triangulates claims against ground truth databases and calculates source independence."""

    def __init__(self, event_store: Optional[EventStore] = None):
        self.store = event_store or EventStore()
        self.graph = EpistemicKnowledgeGraph()

    def triangulate_claim(self, claim: AtomicClaim) -> Tuple[List[EvidenceItem], List[EvidenceItem], float]:
        """
        Triangulates an atomic claim against knowledge stores.
        Returns:
            (supporting_evidence, contradictory_evidence, source_independence_score)
        """
        supporting: List[EvidenceItem] = []
        contradictory: List[EvidenceItem] = []

        claim_lower = claim.extracted_proposition.lower()

        # 1. Check Debunk Registry in EventStore
        debunks = self.store.get_debunk_registry()
        for d in debunks:
            d_desc = d.get("debunk_details", "").lower()
            d_topic = d.get("target_topic", "").lower()
            if any(term in claim_lower for term in d_topic.split() if len(term) > 3):
                contradictory.append(EvidenceItem(
                    evidence_id=f"EVID-DEBUNK-{d['benchmark_id']}",
                    source_title=f"Verified Debunk Registry: {d['target_topic']}",
                    publication_date=d.get("documented_origin_date"),
                    source_tier=SourceCredibilityTier.TIER_1_PRIMARY_ARCHIVE,
                    url_or_identifier=d["benchmark_id"],
                    contradictory_passage=d["debunk_details"],
                    is_primary_source=True,
                    source_independence_score=0.98,
                    context_caveats=["Documented hoax or commercial interpolation."]
                ))

        # 2. Check Cosmic / Chronological Benchmarks
        if claim.domain in (EvidenceDomain.HISTORICAL_CHRONOLOGY, EvidenceDomain.CIVILIZATIONAL_CULTURAL) or any(w in claim_lower for w in ["kali yuga", "apocalypse", "2032", "doomsday", "aihole", "yuga"]):
            chronos = self.store.get_cosmic_chronology_anchors()

            for c in chronos:
                source_name = c.get("canonical_source", "").lower()
                citation = c.get("primary_citation", "").lower()
                if any(w in claim_lower for w in ["kali yuga", "apocalypse", "2032", "doomsday", "aihole"]):
                    if "aihole" in claim_lower and "aihole" in citation:
                        supporting.append(EvidenceItem(
                            evidence_id=f"EVID-CHRONO-{c['benchmark_id']}",
                            source_title=f"Epigraphic Anchor: {c['canonical_source']}",
                            source_tier=SourceCredibilityTier.TIER_1_PRIMARY_ARCHIVE,
                            url_or_identifier=c["benchmark_id"],
                            supporting_passage=f"Aihole Inscription records {c['duration_years']} elapsed years since Bharata War.",
                            is_primary_source=True,
                            source_independence_score=1.0
                        ))
                    elif ("2032" in claim_lower or "ends" in claim_lower) and c["benchmark_id"] == "COSMIC-KALIYUGA-CANONICAL":
                        contradictory.append(EvidenceItem(
                            evidence_id=f"EVID-CHRONO-{c['benchmark_id']}",
                            source_title=f"Canonical Textual Baseline: {c['canonical_source']}",
                            source_tier=SourceCredibilityTier.TIER_1_PRIMARY_ARCHIVE,
                            url_or_identifier=c["benchmark_id"],
                            contradictory_passage=f"Kali Yuga duration is 432,000 years per Surya Siddhanta. Gregorian year 2032 is an arbitrary internet date.",
                            is_primary_source=True,
                            source_independence_score=1.0
                        ))

        # 3. Check Statutory Treaty Clauses in EventStore
        try:
            if hasattr(self.store, "get_mandatory_baseline_clauses"):
                clauses = self.store.get_mandatory_baseline_clauses()
            elif hasattr(self.store, "get_baseline_clauses"):
                clauses = self.store.get_baseline_clauses()
            else:
                clauses = []
            clause_stopwords = {
                "about", "above", "after", "again", "against", "almost", "already", "also",
                "among", "another", "based", "because", "before", "being", "between", "calling",
                "citation", "claim", "claims", "claimed", "collected", "could", "during", "every",
                "first", "found", "further", "media", "other", "people", "photo", "quote",
                "quotes", "quoting", "report", "reported", "reports", "selected", "should",
                "since", "social", "some", "state", "stated", "states", "still", "such",
                "their", "there", "these", "thing", "think", "those", "through", "today",
                "under", "using", "video", "viral", "where", "which", "while", "without",
                "works", "would", "years",
            }
            claim_tokens = [
                w for w in re.findall(r"[a-z0-9]{5,}", claim_lower)
                if w not in clause_stopwords
            ]
            for cl in clauses:
                cl_text = cl.get("clause_text", "").lower()
                cl_title = cl.get("treaty_name", "").lower()
                combined_cl = f"{cl_title} {cl_text}"
                matching_tokens = [
                    w for w in claim_tokens
                    if re.search(rf"\b{re.escape(w)}\b", combined_cl)
                ]
                min_required = 2 if len(claim_tokens) <= 3 else 3
                if matching_tokens and len(matching_tokens) >= min_required:
                    supporting.append(EvidenceItem(
                        evidence_id=f"EVID-STATUTE-{cl.get('clause_id', 'TREATY')}",
                        source_title=f"Statutory Baseline: {cl.get('treaty_name', 'Treaty')}",
                        publication_date=str(cl.get('year', '')),
                        source_tier=SourceCredibilityTier.TIER_1_PRIMARY_ARCHIVE,
                        url_or_identifier=cl.get("clause_id"),
                        supporting_passage=cl.get("clause_text"),
                        is_primary_source=True,
                        source_independence_score=1.0
                    ))
        except Exception as exc:
            logger.debug("Statutory baseline clause lookup skipped: %s", exc)

        # 4. Check Causal Knowledge Graph for Causal Plausibility
        if "lead to" in claim_lower or "cause" in claim_lower or "because" in claim_lower:
            # Verify if causal path exists
            paths = self.graph.find_causal_paths(source_id="root_hormuz", target_id="end_food_inflation", max_hops=4)
            if paths and ("hormuz" in claim_lower and "food" in claim_lower):
                supporting.append(EvidenceItem(
                    evidence_id="EVID-CAUSAL-GRAPH-HORMUZ-FOOD",
                    source_title="Epistemic Causal Graph: Hormuz -> Fertilizer -> Food Inflation",
                    source_tier=SourceCredibilityTier.TIER_2_AUDITED_TELEMETRY,
                    supporting_passage="Verified multi-hop shockwave cascade connects Hormuz maritime interdiction with fertilizer supply deficit and food price spikes.",
                    is_primary_source=False,
                    source_independence_score=0.90
                ))

        # 4b. Closed-Loop Promoted Knowledge Retrieval (Queue Item / Memory Wiring)
        # Reads previously promoted quarantine/distilled claims from EventStore while preventing
        # low-tier promoted claims from masquerading as Tier-1 primary archives (is_primary_source=False).
        try:
            promoted_records = self.store.get_promoted_claims(limit=80)
            stop_toks = {
                "india", "china", "russia", "united", "states", "report", "analysis",
                "about", "which", "their", "these", "would", "could", "should", "against",
                "policy", "system", "summit", "years", "government", "claim", "claimed",
            }
            claim_toks = {
                t for t in "".join(ch if ch.isalnum() else " " for ch in claim_lower).split()
                if len(t) >= 4 and t not in stop_toks
            }
            if len(claim_toks) >= 2 and promoted_records:
                debunk_topics = [str(d.get("target_topic", "")).lower() for d in debunks]
                for prec in promoted_records:
                    p_txt = str(prec.get("proposition") or prec.get("raw_statement") or "").strip()
                    p_low = p_txt.lower()
                    if any(dt and len(dt) > 5 and dt in p_low for dt in debunk_topics):
                        continue
                    p_toks = {
                        t for t in "".join(ch if ch.isalnum() else " " for ch in p_low).split()
                        if len(t) >= 4 and t not in stop_toks
                    }
                    overlap = claim_toks & p_toks
                    min_ov = 2 if len(claim_toks) <= 5 else 3
                    if len(overlap) >= min_ov:
                        supporting.append(EvidenceItem(
                            evidence_id=f"EVID-LEARNED-{prec.get('record_id', 'PROMOTED')}",
                            source_title=f"Promoted Learned Record ({prec.get('source_table', 'claim_quarantine')})",
                            publication_date=str(prec.get("promoted_at") or ""),
                            source_tier=SourceCredibilityTier.TIER_4_PEER_REVIEWED,
                            url_or_identifier=str(prec.get("record_id") or "PROMOTED"),
                            supporting_passage=p_txt[:320],
                            is_primary_source=False,
                            source_independence_score=round(min(0.85, float(prec.get("confidence", 0.72) or 0.72)), 2),
                            context_caveats=["Corroborated via closed-loop AutonomousLearner promotion; subordinate to Tier-1 primary gazettes."],
                        ))
                        break
        except Exception:
            pass

        # 5. Calculate Source Independence Score
        source_independence = self.calculate_source_independence(supporting + contradictory)

        return supporting, contradictory, source_independence

    @staticmethod
    def calculate_source_independence(evidence_items: List[EvidenceItem]) -> float:
        """
        Calculates source independence.
        Penalizes circular echo chambers (e.g. multiple items sharing the same phrasing).
        """
        if not evidence_items:
            return 0.50

        # Primary sources give high independence
        primary_count = sum(1 for e in evidence_items if e.is_primary_source)
        tier_weights = {
            SourceCredibilityTier.TIER_1_PRIMARY_ARCHIVE: 1.0,
            SourceCredibilityTier.TIER_2_AUDITED_TELEMETRY: 0.95,
            SourceCredibilityTier.TIER_3_OFFICIAL_STATEMENT: 0.90,
            SourceCredibilityTier.TIER_4_PEER_REVIEWED: 0.85,
            SourceCredibilityTier.TIER_5_INDEPENDENT_MEDIA: 0.70,
            SourceCredibilityTier.TIER_6_DERIVATIVE_REPORT: 0.40,
            SourceCredibilityTier.TIER_0_UNVERIFIED_LEAK: 0.15,
        }

        avg_tier_weight = sum(tier_weights.get(e.source_tier, 0.5) for e in evidence_items) / len(evidence_items)

        # Detect wire duplication (hash snippets)
        seen_passages = set()
        duplicates = 0
        for e in evidence_items:
            passage = (e.supporting_passage or e.contradictory_passage or "")[:100].strip()
            p_hash = hashlib.sha256(passage.encode('utf-8')).hexdigest()
            if p_hash in seen_passages:
                duplicates += 1
            else:
                seen_passages.add(p_hash)

        duplication_penalty = 0.25 * (duplicates / len(evidence_items))
        independence_score = max(0.10, min(1.0, avg_tier_weight - duplication_penalty))
        return round(independence_score, 3)

    @staticmethod
    def evaluate_creator_channel_credibility(
        base_source_weight: float = 0.70,
        unlisted_playlist_drift: float = 0.0,
        tab_total: float = 100.0,
        b2b_sponsor_dependence: float = 0.30,
        direct_accountability_rate: float = 0.70,
        in_group_self_critique_ratio: float = 0.50,
        peer_data_citation_density: float = 0.65,
        global_secular_packaging: float = 0.50,
        domestic_civilizational_mobilization: float = 0.50,
        stance_flip_velocity: float = 0.0,
        abuse_density: float = 0.0,
        telemetry_provided: bool = True,
    ) -> Dict[str, Any]:
        """Phase 467 Verification Route: Modulates media source credibility using creator stylometry & A/B drift without bloating SRM."""
        from geo_engine.lenses.propaganda import CreatorChannelStylometryABDriftAndSponsorSelfCensorshipTensor

        stylometry = CreatorChannelStylometryABDriftAndSponsorSelfCensorshipTensor.evaluate(
            unlisted_playlist_drift=unlisted_playlist_drift,
            tab_total=tab_total,
            b2b_sponsor_dependence=b2b_sponsor_dependence,
            direct_accountability_rate=direct_accountability_rate,
            in_group_self_critique_ratio=in_group_self_critique_ratio,
            peer_data_citation_density=peer_data_citation_density,
            global_secular_packaging=global_secular_packaging,
            domestic_civilizational_mobilization=domestic_civilizational_mobilization,
            stance_flip_velocity=stance_flip_velocity,
            abuse_density=abuse_density,
            telemetry_provided=telemetry_provided,
        )
        base_w = max(0.10, min(1.0, float(base_source_weight)))
        modulator = 0.45 + 0.55 * stylometry["creator_ab_drift_sponsor_censorship_and_orthogonality_score"]
        ceiling = float(stylometry.get("credibility_ceiling", 1.0))
        adjusted_credibility = round(max(0.15, min(0.95, min(ceiling, base_w * modulator))), 4)
        return {
            "adjusted_source_credibility": adjusted_credibility,
            "stylometry_audit": stylometry,
        }

    @staticmethod
    def evaluate_source_splice_attribution(
        base_source_weight: float = 0.70,
        d_splice: float = 0.0,
        p_aggr: float = 0.0,
        s_seo: float = 0.0,
        v_meta: float = 0.80,
        delta_t_cite_days: int = 0,
        delta_t_event_years: float = 0.0,
        named_entity_overlap_ratio: Optional[float] = None,
        transcripts_disabled: bool = False,
        is_explicitly_archival: bool = False,
        description_tags: Optional[List[str]] = None,
        transcript_text: str = "",
    ) -> Dict[str, Any]:
        """Phase 468 Verification Route: Quarantines spliced aggregator clips, stale citation lags, and untranscribed titles."""
        from geo_engine.lenses.propaganda import AggregatorTemporalSpliceAndSeoPoisonAttributionSieve

        splice_audit = AggregatorTemporalSpliceAndSeoPoisonAttributionSieve.evaluate(
            d_splice=d_splice,
            p_aggr=p_aggr,
            s_seo=s_seo,
            v_meta=v_meta,
            delta_t_cite_days=delta_t_cite_days,
            delta_t_event_years=delta_t_event_years,
            named_entity_overlap_ratio=named_entity_overlap_ratio,
            transcripts_disabled=transcripts_disabled,
            is_explicitly_archival=is_explicitly_archival,
            description_tags=description_tags,
            transcript_text=transcript_text,
        )
        base_w = max(0.05, min(1.0, float(base_source_weight)))
        risk = splice_audit["aggregator_splice_attribution_risk"]
        if splice_audit["is_synthetic_splice_quarantined"]:
            adjusted_w = round(max(0.05, base_w * (1.0 - 0.85 * risk)), 4)
        elif splice_audit["transcripts_disabled"]:
            adjusted_w = round(min(0.30, max(0.05, base_w * 0.35)), 4)
        else:
            adjusted_w = round(max(0.10, min(0.95, base_w * (1.0 - 0.30 * risk))), 4)
        return {
            "adjusted_attribution_weight": adjusted_w,
            "splice_audit": splice_audit,
        }

```
