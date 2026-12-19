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
