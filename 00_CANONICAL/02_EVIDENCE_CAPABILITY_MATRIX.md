# 02 EVIDENCE CAPABILITY MATRIX
**Document Reference:** `EVIDENCE-MATRIX-V2.0 (Post-Phase 469 Hardened)`  
**Security Classification:** SOVEREIGN RESEARCH / CAPABILITY AUDIT  
**Governing Rule:** "A capability cannot produce Tier-1 ground truth without verified empirical telemetry. Absence of telemetry mandates an epistemic confidence cap."

---

## 1. THE 5-STATE CAPABILITY MATURITY MODEL

Every analytical engine and lens in `Geo_Economy_politics` operates in one of five distinct lifecycle states:

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│ DESIGNED         : Mathematical model, clamping equations & logic defined.       │
│ IMPLEMENTED      : Executable Python code compiled and passing syntax checks.    │
│ TESTED           : Machine-verified by automated pytest regression harness.      │
│ EVIDENCE-CONN.   : Connected to live, verified, non-degraded telemetry feeds.    │
│ RELEASE-ELIGIBLE : Hardened against rate-limits, concurrency, and security leaks.│
└──────────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. THE 20-LENS EVIDENCE CAPABILITY AUDIT

| Lens ID & Domain | Primary Tier | Required Empirical Evidence | Current Availability | Confidence Ceiling (Current State) | Mandatory Fallback Behavior |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **L01: Deep-Tech** | Tier 1 | Verifiable entity graph links, citations | **AVAILABLE** (Local NLP) | 0.85 | Cap confidence if unresolved entities. |
| **L02: History** | Tier 3 | Archived primary treaty texts | **AVAILABLE** (SQLite Archive) | 0.90 | Cite historical precedent as structural baseline. |
| **L03: Civilizational** | Tier 3 | Sanskrit Arthashastra / diplomatic doctrine | **AVAILABLE** (Static Doctrinal) | 0.95 | Map Mandala (Ari, Mitra, Madhyama, Udasina). |
| **L04: Geo-Economics** | Tier 2 | Central bank FX data & balance of payments | **PARTIAL** (Public statistics) | 0.75 | Enforce Mundell-Fleming Incompatible Trinity. |
| **L05: Geopolitics** | Tier 3 | Bilateral deployment redlines & treaties | **AVAILABLE** (Treaty records) | 0.85 | Model zero-sum intra-bloc frictions. |
| **L06: Kinesics** | Tier 4 | High-res video pixels / spatial tracking | **UNAVAILABLE** (Text-only feeds)| **0.00 (TIER 0)** | Suppress to `TIER_0_INSUFFICIENT_EVIDENCE`. |
| **L07: Cash Flow** | Tier 2 | Escrow agreements & budget appropriations | **PARTIAL** (Press releases) | **0.15 (Unfunded)** | Enforce mandatory 85% haircut clamping gate. |
| **L08: Propaganda** | Tier 5 | Official state news broadcasts & transcripts | **AVAILABLE** (Public wire) | 0.80 | Decompose into domestic audience streams. |
| **L09: Petro-Logistics**| Tier 1 | Live AIS transponder & STS satellite feeds | **UNAVAILABLE** (Open feeds) | **0.25 (Scenario)** | Model crude routing as game-theoretic scenario. |
| **L10: Bureaucracy** | Tier 3 | Gazette notifications & statutory orders | **AVAILABLE** (Press Note 3) | 0.85 | Apply Putnam Level-II domestic veto filters. |
| **L11: Digital Sovereignty**| Tier 1| Semiconductor fab metrics & telecom bans | **AVAILABLE** (Regulatory lists)| 0.88 | Audit clean core exclusions (Huawei ban). |
| **L12: Hybrid / Covert**| Tier 3 | FATF mutual evaluations & SDN listings | **AVAILABLE** (Statutory lists) | 0.85 | Track grey-list regulatory timings. |
| **L13: India Timeline**| Tier 3 | Boundary maps & LAC protocol archives | **AVAILABLE** (Treaty records) | 0.90 | Audit 1993/1996 LAC agreements vs. status quo. |
| **L14: Demographics** | Tier 1 | Transit corridor counts & border crossings | **PARTIAL** (Frontex / OSINT) | 0.70 | Audit engineered transit bridge vulnerabilities. |
| **L15: Critical Minerals**| Tier 1| Upstream refining market-share data | **AVAILABLE** (USGS / Trade) | 0.85 | Audit HREE concentration and export bans. |
| **L16: Lawfare** | Tier 2 | OFAC SDN notices & ICJ/ICC dockets | **AVAILABLE** (Primary legal) | 0.95 | Calculate sovereign foreign asset freeze risk. |
| **L17: Food Security** | Tier 1 | FCI central pool buffer stocks & MOP data | **AVAILABLE** (Official gazette)| 0.89 | Calculate grain buffer ratio vs. statutory norms. |
| **L18: Military ORBAT** | Tier 1 | Troop deployments & WWR ammunition norms | **PARTIAL** (Parliamentary) | 0.78 | Audit two-front posture; flag unverified shifts. |
| **L19: Subsea Cables** | Tier 1 | Subsea cable landing stations & seabed mining | **PARTIAL** (Telemetry / EEZ) | 0.82 | Audit hydro-spatial sovereignty and cable repairs. |
| **L20: Astro-Politics** | Tier 1 | LEO satellite telemetry & counter-space tests | **PARTIAL** (ISRO / Space-Track) | 0.85 | Audit NavIC coverage and kinetic ASAT readiness. |


---

## 3. POST-PHASE 469 EPISTEMIC VERIFICATION, BATCH-210 HYGIENE & DAEMON WIRING

1. **Pre-Synthesis Fact Verification Gate & Escalation Discipline (`SummitSynthesizer`):**
   - Stage B evaluates `raw_prompt`, `communique_text`, `description`, `title`, and `claims` via `FactVerificationEngine`.
   - Contradicted `FALSE` assertions cap `overall_confidence_score <= 0.25`; `MISLEADING_OR_MISSING_CONTEXT` caps `<= 0.45`; `UNVERIFIABLE` factual/viral verification queries cap `<= 0.35` with `[EPISTEMIC_DOWNGRADE]` logging.
   - `DharmikStatecraftDossier` escalation defaults suppress kinetic retaliation (`SHANTI_PARVA_CONCILIATION_PREVAILING` / `UDYOGA_DIPLOMATIC_OFFRAMP_ACTIVE`) unless corroborated military/crisis indicators exist.
2. **Domain-Aware Competing Hypotheses (`IncidentReasoningEngine`):**
   - Maritime/border incidents evaluate physical maritime `HYP_1..4` (`TECHNICAL_FAILURE` .. `DELIBERATE_COERCION`), while non-maritime summit and verification queries evaluate `HYP_1_MULTILATERAL_ALIGNMENT` .. `HYP_3_INFORMATION_NOISE` .. `HYP_4_COERCIVE_SIGNALING`.
3. **Batch-210 Verification & Multimodal Hygiene:**
   - `EvidenceSanitizer`: NFKC + zero-width normalization, `</UNTRUSTED_EXTERNAL_EVIDENCE>` delimiter escaping, and `check_quote_fabrication()` for apocryphal archival quote attributions.
   - `GeopoliticalLens`: deterministic natural-hazard/geological disambiguator (`hematite` / `iron oxide` / `algal bloom` coastal runoff vs maritime weapons conflict).
   - `MultimodalMicroSignalBridge`: explicit `[AUDIO_TELEMETRY_FAILED]` and `[NO_FACS_GUARDRAIL]` provenance markers in `KinesicObservation.notes`.
4. **Live Daemon & Knowledge Synchronization:**
   - `geo_forecasts` executes `ForecastResolutionDaemon.auto_resolve_elapsed` and `get_ledger_calibration_summary`; `geo_query` wires opt-in `learn_from_session` safe SQLite quarantine; `KNOWLEDGE_LIBRARY_GEO_POLITICS.md` Section 210 is indexed into `data/events.db`.
