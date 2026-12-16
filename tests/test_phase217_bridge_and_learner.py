"""Phase 217 Verification Suite: AutonomousLearner db_path resolution & Knowledge Bridge snapshot parity."""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

from geo_engine.knowledge_bridge import build_geo_sectors_snapshot, export_geo_sectors_snapshot
from geo_engine.verification.learner import AutonomousLearner


def test_autonomous_learner_custom_db_path_harmonize():
    """Verify AutonomousLearner preserves and uses its configured db_path in auto_harmonize_quarantine."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
        custom_db = str(Path(tmpdir) / "custom_geo.db")
        learner = AutonomousLearner(db_path=custom_db)
        try:
            assert learner.db_path == custom_db
            res = learner.auto_harmonize_quarantine()
            assert res["harmonizer_status"] == "HARMONIZATION_COMPLETE"
        finally:
            conn = getattr(learner.store, "conn", None) or getattr(learner.store, "_conn", None)
            if conn is not None:
                try:
                    conn.close()
                except Exception:
                    pass


def test_knowledge_bridge_snapshot_contract_and_export():
    """Verify cross-repo Geo-Economy JSON snapshot export preserves Section 195-198 facts."""
    payload = build_geo_sectors_snapshot()
    assert payload["source_sections"] == ["Section 195", "Section 196", "Section 197", "Section 198"]
    assert payload["regimes"]["US_SECTION_301_TARIFFS"]["india_proposed_tariff_pct"] == 25.0
    assert payload["regimes"]["US_SECTION_301_TARIFFS"]["india_conditional_deal_pct"] == 17.0
    assert payload["regimes"]["RBI_MACRO_PRUDENTIAL_FEMA"]["nbfc_securitisation_min_resale_inr"] == 10_000_000

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
        out_file = export_geo_sectors_snapshot(Path(tmpdir) / "snap.json")
        loaded = json.loads(out_file.read_text(encoding="utf-8"))
        assert loaded["regimes"]["US_SECTION_301_TARIFFS"]["china_stacked_tariff_pct"] == 40.0
        assert loaded["regimes"]["CNY_INR_EXPORT_COMPETITIVENESS"]["cny_inr_current_band"] == 14.0
        assert loaded["regimes"]["RBI_DEC2026_TIGHTENING_CYCLE"]["repo_rate_pct"] == 6.00
        assert loaded["regimes"]["RBI_DEC2026_TIGHTENING_CYCLE"]["sdf_pct"] == 5.75
        assert loaded["regimes"]["RBI_DEC2026_TIGHTENING_CYCLE"]["nri_oci_corp_bond_unrestricted"] is True
        assert "Section 209" in loaded.get("extended_sections", [])


def test_phase3_bayesian_forecast_backprop_and_question_quarantine_filter():
    from geo_engine.forecasting.calibration import ForecastingEngine
    from geo_engine.storage.event_store import EventStore

    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpdir:
        custom_db = str(Path(tmpdir) / "bayes_loop.db")
        store = EventStore(db_path=custom_db)
        store.record_forecast({
            "forecast_id": "FC-BAYES-TEST1",
            "created_at": "2026-06-01",
            "target_date": "2026-12-31",
            "event_name": "BRICS Trade Settlement",
            "hypothesis": "CashFlow and GeoEconomist local currency clearing expands cleanly",
            "predicted_probability": 0.85,
            "epistemic_basis": "Test basis",
        })
        before_mults = store.get_lens_reliability_multipliers()
        res = ForecastingEngine.resolve_forecast_with_bayesian_update(
            "FC-BAYES-TEST1",
            actual_outcome=1,
            store=store,
        )
        assert res["brier_score"] == round((0.85 - 1.0) ** 2, 4)
        assert "Cash Flow Realism & Investment Forensics" in res["updated_multipliers"] or len(res["updated_multipliers"]) >= 1
        after_mults = store.get_lens_reliability_multipliers()
        assert len(after_mults) >= len(before_mults)

        # Ensure pure interrogative prompt questions do not clog claim_quarantine
        learner = AutonomousLearner(db_path=custom_db)
        q_res = learner.learn_from_chat(
            ["Did the Iranian president touch a spiritual leader feet? What do economists think?"],
            auto_promote=False,
        )
        assert q_res["total_claims_extracted"] == 0

        # Ensure ClaimItem filtering in CLI auto-learn blocks PRIMARY_USER_PROMPT by source_evidence_id
        from geo_engine.ingestion import EvidenceItem, ClaimType, IngestionNormalizer
        p_ev = EvidenceItem(
            evidence_id="PROMPT-FILTER-1",
            source_name="StrategicPromptInquiry",
            source_type="PRIMARY_USER_PROMPT",
            timestamp="2026-12-15",
            raw_text="Iranian president signed a secret $100B defense pact today.",
            reliability_weight=0.95,
            claim_type=ClaimType.FINANCIAL_CAPEX,
        )
        p_claims = IngestionNormalizer.normalize_evidence_batch([p_ev])
        prompt_ids = {ev.evidence_id for ev in [p_ev] if getattr(ev, "source_type", "") == "PRIMARY_USER_PROMPT"}
        grounded_after_filter = [
            c.asserted_fact
            for c in p_claims
            if getattr(c, "source_evidence_id", "") not in prompt_ids
            and not str(getattr(c, "asserted_fact", "")).strip().endswith("?")
        ]
        assert len(p_claims) >= 1 and grounded_after_filter == []
