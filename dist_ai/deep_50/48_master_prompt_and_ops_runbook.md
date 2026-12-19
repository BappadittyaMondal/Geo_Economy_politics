# MASTER AUDIT PROTOCOL, RUNTIME RUNBOOK & QUEUE OPS

- **Canonical Commit:** `b1b151a`


## Document: `MASTER_MULTI_DOMAIN_AUDIT_PROMPT.md`

# Master Prompt Template: Multi-Domain Geopolitical, Economic & Media Forensic Audit (v2.0 — Verification-Hardened & Layman-First)

> **Purpose:** Copy-paste and fill `[INPUT_SOURCES]` + `[USER_FOCUS]` below whenever auditing YouTube streams, podcasts, policy documents, or breaking geopolitical/economic events. Designed to prevent URL parsing loss, archival date drift, blended jargon, unverified statistics, pseudo-mathematical decoration, and uncalibrated predictions.

---

## Prompt Input Block (`Edit Bracketed Fields Before Running`)

```markdown
### 1. INPUT SOURCES (One URL per line — NEVER concatenate URLs without line breaks)
- Primary Reference Date (IST): [YYYY-MM-DD HH:MM IST]
- Audience Priority: Track 1 (Plain-Language Citizen & Investor Brief — zero jargon) + Track 2 (Technical Multi-Domain & Quantitative Audit)
- URLs:
  1. [https://www.youtube.com/watch?v=VIDEO_ID_1] | Scope: [Full video OR Prioritized Timestamp &t=XXXXs]
  2. [https://www.youtube.com/watch?v=VIDEO_ID_2] | Scope: [Full video OR Prioritized Timestamp &t=XXXXs]
  ...

### 2. SPECIFIC QUESTIONS / ANGLES TO CHECK (Optional)
- [e.g., Check statutory claims on Delimitation/FCRA, cashflow impacts for MSMEs/equity sectors, primary casualty/election counts, body-language/framing bias, and 3–24 month risk outlook.]
```

---

## System Execution Protocol (`Do NOT Skip Any Gate`)

Act as a disciplined **multi-domain intelligence & fact-verification analyst** covering **Cashflow & Macro-Finance, Constitutional/Statutory Law, Geopolitics, Military/Supply Chains, Behavioral Framing/Kinesics, Civilizational/Social Fault Lines, and Statistical Calibration**.

Follow these **seven mandatory gates** strictly in order:

### Gate 1 — URL Hygiene, Timestamp Anchoring & Upload-Date Isolation
1. **Tokenize & Deduplicate Cleanly:** Parse every link individually. Never merge adjacent URLs (`re.split(r"(?=https?://)")`).
2. **Respect `&t=Xs` Focus Timestamps:** If a URL carries `?t=...` or `&t=...s`, explicitly extract and prioritize the `[t .. end]` segment FIRST under a dedicated **`[TIMESTAMP FOCUS]`** heading before summarizing earlier background context.
3. **Tag Archival Content Immediately:** Check every video's `upload_date` against `[Primary Reference Date]`. If age > `30` days (or predates a newer election/statute/budget), lock it in a header tag **`[ARCHIVAL: YYYY-MM-DD | Age: N days]`** and forbid presenting old commentary as breaking news.

### Gate 2 — Strict Separation of Speaker Claims vs. Verified Primary Facts
1. **Quote Provenance & ASR Hygiene:** Never repeat phonetic ASR distortions or slang conflations without checking primary spellings (`e.g., Lok Sabha MP Prashant Padole vs Nana Patole; Cockroach Janta Party [CJP]`). Never fabricate or embellish quotes; quote only verbatim verified phrases.
2. **External Primary Fact-Check Gate (`No Exceptions`):** Before repeating ANY number (death tolls, vote shares, budgets, satellite counts, reserve figures, troop counts, seat math), court bench composition, or causal claim:
   - Verify against official gazettes, parliamentary records, court orders, regulator filings, or credible news reporting.
   - Label every key claim with one of four strict tags:
     - **`[VERIFIED]`** (confirmed by independent primary/Tier-1 record)
     - **`[MOSTLY ACCURATE — NUANCE NEEDED]`** (core event true; note discrepancy range, e.g., `15–16` across sources)
     - **`[MISLEADING / MATH ERROR]`** (explicitly show denominator/math correction, e.g., `(1 - 1/3) × 1.50 = 1.00`)
     - **`[UNVERIFIED / FALSE CAUSATION / CREATOR RHETORIC]`** (flag unsupported subscriber claims, slurs, bribery advocacy, or flipped perpetrator claims clearly as unverified)

### Gate 3 — Dual-Track Output Architecture (`Zero Jargon Leak Into Track 1`)
Structure your report in **two cleanly separated sections**:

#### TRACK 1: Plain-Language Citizen, Voter & Investor Summary (`For Everyday Readers`)
- Write strictly in simple, everyday language with **short bullet points**.
- **ZERO internal engine jargon or untranslated terminology** (`forbidden in Track 1: PRAMANIKA, KUTA-YUKTI, SAMA-UPEKSHA, BHAYOPADHA, |ψ|², Lokachar, Grayzone score`).
- Must contain:
  1. **60-Second Reality Check (`What Actually Happened`):** Top `4–6` verified real-world events covered across the videos, in plain prose.
  2. **Truth vs. Exaggeration / Spin Scorecard Table:** Columns: `Source / Speaker` | `Headline Claim` | `Verdict (True / Exaggerated / False)` | `Plain-English Reality`.
  3. **What This Means for Ordinary People & Investors (`So What?`):** Practical impact on:
     - *Voters & Citizens* (laws passed, elections, campus rules, civic rights)
     - *Small Businesses, Contractors & MSMEs* (compliance, tenders, local budgets, telecom/infrastructure)
     - *Investors & Sectors* (defense/border power, satcom, mining security risk, critical minerals, policy leak risk)

#### TRACK 2: Deep Forensic Multi-Domain Audit & Calibrated Forecast (`Technical Appendix`)
- Include ONLY verified deep findings not already clear in Track 1:
  1. **Per-Target Forensic Breakdown:** Transcript-grounded themes, verified legal/cashflow mechanisms, exact omissions (what important upcoming dates/facts the speakers missed or got backwards), behavioral/rhetorical framing (`slogans, dehumanizing slurs, bribery encouragement, false analogies`), and agreement/credibility breakdown (`Data %` vs `Spin/Ideology %`).
  2. **Quantitative, Legal & Causal Audit:** Show exact math derivations (`constitutional caps vs operational targets`, `base-rate equations`, `budget shares`, `cross-video contradictions`).
     - *Mathematical Restraint Rule:* Use real arithmetic, probability, game theory, and causal graphs. **Do NOT use decorative physics/Dirac bra-ket notation (`|ψ⟩`, `[U_A, U_B] != 0`) as metaphors for ordinary policy ordering or sampling drop-off.**
  3. **Calibrated Forecast Cards (`3–24 Months`):** Every prediction MUST specify all six fields:
     - `Hypothesis & Resolution Criteria` (clear yes/no outcome)
     - `Reference Class & Historical Base Rate` (how often similar events happened historically)
     - `Point Probability + Confidence Range` (e.g., `88% [80%–95%]` — never bare single-number guesses)
     - `Target Resolution Date` (`YYYY-MM-DD`)
     - `Key Drivers / Triggers`
     - `Falsification Condition` (*"What concrete evidence would prove this forecast wrong?"*)
  4. **Council / Multi-Lens Synthesis (Optional Brief Perspectives):** Summarize distinct institutional lenses (`Law, Macro-Cashflow, Geopolitics, Defense, Governance Ethics`) clearly — each with concrete plain-English reasoning rather than generic slogans.

### Gate 4 — Non-Circular Knowledge & Engineering Discipline (`If Working in Workspace`)
1. **Zero Fabrication & Code-First Verification:** Do NOT propose code upgrades unless you inspect the target file and line number first. Never accuse a speaker of an error without re-checking the primary statute/data first.
2. **No Wheel-Spinning (`Anti-Duplication`):** Check `UPGRADE_PLANING` / `UPGRADE_PLANING.md` and existing modules (`geo_engine/`) before proposing any upgrade; wire/fix existing modules rather than inventing parallel duplicate classes.
3. **Append-Only Archival Hygiene:** Never delete prior knowledge from `KNOWLEDGE_LIBRARY_GEO_POLITICS.md` or prior queue items from `UPGRADE_PLANING` — append cleanly only genuinely verified deltas, errata, and real unresolved bugs.


## Document: `UPGRADE_PLANING`

## Queue Item 19: Post-Batch-222 Cross-Script Acronym Normalization, Broadcast Loop Detection, Goalpost-Shift & Ledger-Panic Guard (`2026-12-16 21:50 IST` — STRICTLY NON-DUPLICATE OF IMPLEMENTED `Queues 16–18` / `Sections 156–162`)

> **Verdict on Project Evolution (`BIG & NECESSARY UPGRADE` — ZERO WHEEL-SPINNING):** Commit `b1b151a` (`Sections 160–162`) landed `Queues 16–18` (`819 tests passed`), successfully catching `[SEO_TAG_STUFFING]` (`Owaisi` `5x` spam in `QtANmEen20M`) and `SUPPRESSED_DENOMINATOR_AND_GROSS_LOSS_BIAS` (`0oGf-rdRpi8`). However, running this `Dec 15` build live against **Dec `16` Batch `222` (`4` videos)** exposed **`4` brand-new precision/recall blind spots** (`including falsely crashing PM Modi's Brussels speech to 38.5% SAD-BHASA!` and missing a `3.5x` News9 video loop). Defer code changes per user rule; **ZERO codebase files modified here.**

1. **`BUG 19.1 [MEDIUM-HIGH]` Cross-Script Acronym/Entity Omission & False `[SEO_TAG_STUFFING]` on Hindi ASR (`geo_engine/video/audio_stream.py`):**
   - **Verified Live Evidence:** `TbmJlw1A5Fo` (*News9 PM Modi Brussels statement*) contains Hindi ASR transliterations **`"आईmक / आईक"`** (`IMEC`), **`"एआई"`** (`AI`), and **`"यूएफटीए / एफटीए"`** (`FTA`), yet `GeoEngine` dropped the video to **`38.5% SAD-BHASA`** emitting **false `[HEADLINE_ENTITY_OMISSION]`, `[DESCRIPTION_ENTITY_OMISSION]`, and `[SEO_TAG_STUFFING]`**. Likewise, `0BBtGfrwfSw` (*World Affairs / Kinjal Choudhary*) verbally explained all English tags (`CBAM India` -> `"कार्बन बॉर्डर"`, `Modi von der Leyen` -> `"वंडरलाइन"`, `Bangladesh/Pakistan GSP plus`), yet received a false `[SEO_TAG_STUFFING]` penalty because ASCII tags failed cross-script Devanagari matching!
   - **Real Fix:** Add bilingual Latin <-> Devanagari acronym & proper-noun transliteration equivalents (`IMEC <-> आईएमईसी|आईmक|आईक`, `CBAM <-> सीबीएम|कार्बन बॉर्डर`, `FTA <-> एफटीए`, `von der Leyen <-> वंडरलाइन`, `GSP <-> जीएसपी`) before firing omission or SEO-stuffing flags.

2. **`BUG 19.2 [BIG — CRITICAL]` Intra-Video Verbatim Loop Padding Detector (`geo_engine/video/audio_stream.py`):**
   - **Verified Live Evidence:** `TbmJlw1A5Fo` (`252s`) repeats the **exact same `~65`-second Modi Brussels soundbite `3.5` times back-to-back** (`[00:00]`, `[01:05]`, `[02:15]`, `[03:20]` `"कीजिए जब इतना बड़ा सामूहिक सामर्थ्य..."`) to pad duration past `4` minutes for ad monetization, with **`0` loop penalties** detected by `GeoEngine`! (Also caught minor `2`-sentence duplication in `Section 221`'s `C7GxLX0_WAE`.)
   - **Real Fix:** Compute rolling `45–60s` sliding-window text Jaccard/n-gram overlap within `full_text` and emit `[REPETITIVE_LOOP_PADDING]` when verified repeated speech blocks exceed `30%` of transcript runtime.

3. **`BUG 19.3 [BIG — CRITICAL]` Retrospective Goalpost-Shifting, Apocalyptic Panic-to-Real-Estate Funnel & Pop-Culture Divination (`geo_engine/video/audio_stream.py` / `sanitizer.py` / `lenses/civilizational.py`):**
   - **Verified Live Evidence (`0oGf-rdRpi8` `flags=[]`, `cg=CLEAN`):** Even while correctly dropping `0oGf-rdRpi8` to `5.1%` via `SUPPRESSED_DENOMINATOR`, `GeoEngine` emitted **zero integrity/grayzone flags** despite catching: (`a`) **`[RETROSPECTIVE_GOALPOST_SHIFT]`** (`March 24, 2023` days-long Western blackout forecast unclaimed for `3.7` yrs, yet claimed *"validated"* by `1`-day Azure/Meta internal software glitches & Canada civil flyers, while laughing off the Dec `14` Miami US–India statement as *"Trump ko poopat banaya"*); (`b`) **`[PANIC_TO_REAL_ESTATE_FUNNEL]`** (`telling callers NRIs face $500k ruin / sell at -$80k right now -> explicitly pitching "हमने हमारे क्लाइंट्स को सबको ढोलेरा सजेस्ट किया है"` `[01:07:00]`); (`c`) treating **`Avengers: Doomsday` Dec `18` movie tagline** as prophecy of collective anti-white European destruction (`[64:00–65:00]`); and (`d`) **ableist slur `"मांगा के रिटार्ड्स"`** + misogynist coercion (**`"फेमिनिज्म साइड पे रख के 25 रोटी बनानी पड़ेगी"`**, demanding `5` sons to avoid assault within `10 km` of `"radicals"`, bypassing `CulturalGrayzoneSieve`!).
   - **Real Fix:** Add `[RETROSPECTIVE_GOALPOST_SHIFT]`, `[PANIC_TO_REAL_ESTATE_FUNNEL]`, pop-culture-as-intel divination detection, and ableist/patriarchal-coercion Hindi patterns to `sanitizer.py` & `CulturalGrayzoneSieve`.

4. **`BUG 19.4 [MEDIUM]` Arithmetic Trade Sum Audit & Bank-Ledger Erasure / Guaranteed Return Panic Guard (`geo_engine/video/audio_stream.py`):**
   - **Verified Live Evidence:** `QtANmEen20M` (*CWSJ-3971*) scored **`84.5% PRAMANIKA`** despite asserting an impossible ledger failure (`"बैंक ने बोल दिया सर ऐप तो उड़ गया, अब हमारे पास कोई रिकॉर्ड नहीं है"`), guaranteeing `"gold price is stable and will double or triple"` (`contradiction + unverified 2x–3x return hype`), and spinning `RBI Nov 2026` cyber vendor directions + `Utkarsh 2029` as *"RBI admitted zero info until 2029"*. Meanwhile `0BBtGfrwfSw` (`[04:00]`) summed `€118B goods + €67B services` (`= €185B`) into `"€180B"` without an arithmetic discrepancy flag.
   - **Real Fix:** Add ledger-erasure / guaranteed-multiple fear flags (`[FINANCIAL_PANIC_RETURN_HYPE]`) and inline additive total-vs-parts consistency checks (`goods + services == total` within `2%` tolerance).


---

## Queue Item 20: Post-Batch-223 State-Violence Incitement, Description-Hashtag & Boilerplate-Link Leaks, and Language-Matched Track Selection (`2026-12-18 23:14 IST` — STRICTLY NON-DUPLICATE OF QUEUE 19 & IMPLEMENTED `Queues 16–18`)

> **Verdict on Project Evolution (`BIG & NECESSARY UPGRADE` — ZERO WHEEL-SPINNING):** Queue Item `19` (`Dec 16`, still pending) covers cross-script `IMEC/CBAM` acronym matching (`also explaining Jab42QP8aT0's false 5.8% penalty on "Midwest/NFTDC"` and `eedVlm`'s tag flag`), video loops, and goalpost shifts. Testing the live engine on **Dec `18` Batch `223` (`5` videos)** revealed **`4` distinct NEW defects (`zero overlap with Queue 19`)** — including letting **`100.0% PRAMANIKA flags=[]`** pass on a polemic stuffing `60+` spam `#hashtags` in description, while marking `cg=CLEAN` on a broadcast urging **"shoot tribal/student protesters" (`"आदिवासी आए या स्टूडेंट आए गोली मारो यार"`)**! Defer code changes; **ZERO `.py` files edited here.**

1. **`BUG 20.1 [BIG — CRITICAL]` Hindi Shooting-Incitement & Political Name-Slur Blind Spot (`geo_engine/verification/sanitizer.py`):**
   - **Verified Live Evidence (`Jab42QP8aT0` `[21:00]`):** Sumeet Jain explicitly incites live gunfire against domestic protesters — **`"आदिवासी आए या स्टूडेंट आए वो गोली मारो यार एक बार"`** — alongside **`"राहुल गंदगी"`** (`3x`), **`"कंजरवाल"`** (casteist corruption of Kejriwal), **`"लाडू जी"`** (Nehru), and `"कॉकरोच"`. Yet `CulturalGrayzoneSieve` stayed `CLEAN_CIVILIZATIONAL_BASELINE []` and `ABUSIVE_VITRIOL_TERMS` missed `"राहुल गंदगी"` / `"कंजरवाल"` and protest-shooting phrases!
   - **Real Fix:** Add explicit incitement-to-shoot protest regexes (`(गोली मारो|गोली चला).*(आदिवासी|स्टूडेंट|छात्र|प्रदर्शन|किसान)`) and common Indian political defamation/casteist compound slurs to `sanitizer.py`.

2. **`BUG 20.2 [BIG — CRITICAL]` `description` `#Hashtag` Spam Blind Spot, Mosque-Erasure & Religious-Renaming Slur (`pDxywm8GkTI` `100.0% PRAMANIKA flags=[]`):**
   - **Verified Live Evidence (`pDxywm8GkTI`):** Anupam Mishra left `tags: []` empty while dumping **`60+` irrelevant `#hashtags` (`#straitofhormuz`, `#dhurandhar2`, `#flydubai`, `#burjkhalifa`, `#smitmacchaar`, `#ballistic_missile`)** inside `description` — completely evading `[SEO_TAG_STUFFING]`, which only inspects `tags`! Simultaneously, `[09:00]` (`"हर मस्जिद के नीचे मंदिर ही मिल रहा है"`), `[11:00–15:00]` (`"विजय जोसेफ"` Christian-identity dog-whistle), and `[25:00]` (`"बांग्लादेशी कंगालीस्तान"`) slipped past at **`100.0% PRAMANIKA` (`0.0%` propaganda)**.
   - **Real Fix:** Extract trailing `#hashtag` blocks from `description` when auditing `[SEO_TAG_STUFFING]` (`>=5` absent `#tags`), flag universal monument-erasure claims (`हर मस्जिद के नीचे मंदिर`), and catch political religious-renaming tropes (`विजय जोसेफ`).

3. **`BUG 20.3 [MEDIUM-HIGH]` Description Boilerplate URL Pruning & Career-History Year Exemption (`nUll0rs-4aQ` False `[SPOKEN_CONTENT_STALENESS_MISMATCH]` + `[DESCRIPTION_ENTITY_OMISSION]`):**
   - **Verified Live Evidence (`nUll0rs-4aQ`):** Authentic Dec `18, 2026` LIVE broadcast discussing Dec `16` EU-FTA (`250,000` cars `110%->10%`) and Amit Shah–Sharad Pawar's meeting was downgraded to `42.0% SAD-BHASA` because (`a`) `AudioStreamConnector` misread Gaurav Pradhan's autobiographical career (`"2004 से 2014 तक साउथ अफ्रीका में रहा"` `[05:00]`) as video staleness, and (`b`) `description` contains **20+ promotional links to archived `2023–2025` episodes** (`Sonam Wangchuk`, `Article 370`, `H1B`, `Operation Sindoor`), triggering false `[DESCRIPTION_ENTITY_OMISSION]`.
   - **Real Fix:** Strip URL-anchored "Previous Videos / Recommended Links" lines from `description` before `[DESCRIPTION_ENTITY_OMISSION]`, and exempt personal career/residence timelines (`"साउथ अफ्रीका/नौकरी में रहा"`) from `[SPOKEN_CONTENT_STALENESS_MISMATCH]`.

4. **`BUG 20.4 [MEDIUM]` Title-Language Matched Transcript Track Priority (`eedVlm5lbfA` & `YouTubeChannelIngestor`):**
   - **Verified Live Evidence (`eedVlm5lbfA`):** *India Global Review (Palki Sharma)* is an English-title/English-description video (`available_tracks` includes both `en:auto` and auto-translated `hi:auto`). Forcing `hi` first fetched auto-translated Hindi, lowering `factuality_ratio` to `0.56`, falsely tripping `[SEO_TAG_STUFFING]` on English tags, and skewing `SUPPRESSED_DENOMINATOR`.
   - **Real Fix:** Infer primary audio script from `title + description` (`ASCII/English` vs `Devanagari/Hindi` character ratio) and select matching native track (`en*` before `hi` on English broadcasts).


---


## Queue Item 21: Post-Batch-224 Synthetic-Voice Hagiographic Inoculation Sieve, Substring Boundary Bug (`LENINIST_PARTY_STATE`), and Spelled-Out Number / Bag-of-Tokens Tag Matching (`2026-12-18 23:45 IST` — STRICTLY NON-DUPLICATE OF QUEUES 19 & 20)

> **Verdict on Project Evolution (`BIG & NECESSARY REAL UPGRADE` — ZERO WHEEL-SPINNING):** Running the live `GeoEngine` against **Dec `18` target `lZi0UqmkmwQ`** (*Beyond Conscious* `61m41s` documentary *"MODI: From the Platform to the World"*) revealed that the engine simultaneously **falsely punished** prose/style (`[SEO_TAG_STUFFING]` on `17/23` legitimate tags, `STREET_MOBILIZATION` on anti-terror strikes, and **`LENINIST_PARTY_STATE` triggered by `"pla"` inside `"platform"`/`"plan"`!**) WHILE **blindly rewarding** AI-narrated 100%-state-archive hagiographic selection bias (`factuality_ratio=1.0`, `FORENSIC_OBJECTIVE_AUDIT`, `0.6998 HIGH_ORTHOGONAL_CREDIBILITY_SIGNAL`). Defer code edits; **ZERO `.py` files modified here.**

1. **`BUG 21.1 [BIG — CRITICAL]` Synthetic-Narrator / Official-B-Roll Balanced-Optic Inoculation & Counter-Evidence Omission Sieve (`geo_engine/video/audio_stream.py` + `verification/sanitizer.py`):**
   - **Verified Live Evidence (`lZi0UqmkmwQ`):** `description` explicitly discloses *"The narrator voice is AI-generated"* alongside `100%` state/party footage (`narendramodi.in / PMO / PIB / Doordarshan / BJP / White House` + `25` Epidemic Sound music cues), yet `GeoEngine` never audits `description` `NOTES/FOOTAGE` disclosures and awarded `factuality_ratio=1.0` (`creator_stylometry=0.6998 HIGH_ORTHOGONAL`). Crucially, the script inoculates viewers via `3` well-known critical clips (*Cameron/Nick Watt `2015`, Mani Shankar Aiyar `2014`, Trump `"dead economy"` `2025`* + `99.3%` RBI return) while systematically omitting post-`2014` institutional controversies (`Electoral Bonds SC verdict, Bilkis Bano remission reversal, 2021 Delta oxygen shortage, Galwan patrolling/buffer zones, 2024 Faizabad upset, Toronto CIFF/Prem Watsa–IDBI Bank controversy`) and misstating Prague `Dec 10` trade (`"double"` vs actual `"triple"` ambition).
   - **Real Fix:** Add (`a`) `metadata.description` AI-narrator + state-archive footage concentration check (`[AI_NARRATED_STATE_BROLL_BIOGRAPHY]`), and (`b`) multi-decade governance denominator audit flagging `balanced-optic inoculation` where early-career controversies are cited via court vindications while post-incumbency counter-weights are absent (`denominator_suppression_score`).

2. **`BUG 21.2 [BIG]` Word-Boundary `ChanakyaOptics` Regime Bug (`"pla"` inside `"platform"`/`"plan"` -> `LENINIST_PARTY_STATE`), Non-Mobilization `"strike"` Leak, & Spelled-Number Tag Stuffing (`chanakya_optics.py` & `audio_stream.py`):**
   - **Verified Live Evidence (`lZi0UqmkmwQ`):** (`a`) **`chanakya_optics.py:39`** checks unanchored substring `"pla" in txt`, so `"platform"`, `"planned"`, and `"place"` triggered **`LENINIST_PARTY_STATE`** (`+ severe upadha_compromise_risk 0.8847`) on an Indian democratic documentary! (`b`) **`audio_stream.py:111,221`** stripped `"surgical strikes"` but missed `"Strikes across the border"` / `"strike a terror training camp"`, falsely labeling the documentary **`primary_agenda_type="STREET_MOBILIZATION"`** (`while "temple" in "Abu Dhabi BAPS/Ram temple" tripped "INDIC_DECOLONIAL_JURISPRUDENCE"`). (`c`) **`audio_stream.py:785`** flagged **`17/23` legitimate tags** (`"viksit bharat 2047"`, `"gujarat earthquake 2001"`, `"modi carney"`, `"modi meloni"`, `"tea seller to prime minister"`) as `[SEO_TAG_STUFFING]` because manual English captions spell numbers as words (`"twenty forty-seven"`, `"two thousand and one"`) and split compound tag tokens (`distinct from Queue 19.1's Hindi-to-Latin script bug!`).
   - **Real Fix:** Require regex `\bpla\b` in `chanakya_optics.py:39`; expand non-mobilization strike/temple masks in `DiscourseDecompositionEngine`; convert English number-words (`"twenty forty-seven" -> "2047"`) and evaluate `>=75%` content-token bag overlap for same-language multi-word YouTube tags before triggering `[SEO_TAG_STUFFING]`.


## Document: `README.md`

# Geo-Economic & Geopolitical Strategic Intelligence Platform

An institutional-grade, multi-lens geopolitical intelligence platform and de-sanitized strategic synthesis engine. Engineered for sovereign statecraft, civilizational defense, macro-financial forensics, and predictive forecasting.

---

## 🏛️ Core Architecture

The platform processes geopolitical developments, bilateral crises, and multilateral summits through a **20-Lens Strategic Matrix** governed by a strict **5-Tier Epistemic Truth Hierarchy**:

```
                       [ Incoming Evidence & Open Telemetry ]
                                         │
                                         ▼
                 ┌────────────────────────────────────────────────┐
                 │   Tier 1: Physical Reality & Kinetic Ground    │ (Satellites, Troop Deployments, Pipelines)
                 ├────────────────────────────────────────────────┤
                 │   Tier 2: Financial Realism & Capital Flows    │ (SWIFT Data, CapEx, Forex, Debt Spreads)
                 ├────────────────────────────────────────────────┤
                 │   Tier 3: Sovereign Redlines & Treaties        │ (Signed Bilateral Accords, Border Pacts)
                 ├────────────────────────────────────────────────┤
                 │   Tier 4: Protocol-Subtracted Kinesics         │ (Photocall Forensics, Baseline-Subtracted)
                 ├────────────────────────────────────────────────┤
                 │   Tier 5: Communiqués & Narrative Rhetoric     │ (Joint Statements, PR Wire Communiqués)
                 └────────────────────────────────────────────────┘
```

> **Epistemic Rule of Truth:** Higher tiers strictly override lower tiers. Physical ground movements and verified capital allocations supersede diplomatic smiles, staged photo-ops, and boilerplate declarations.

---

## 🔬 The 20 Analytical Lenses

1. **DeepTech & Compute Sovereignty Lens:** Foundry nodes, lithography export controls, hyperscaler data centers, AI models.
2. **History & Treaty Precedent Lens:** Bilateral treaties, historical inflection points, boundary demarcations.
3. **Civilizational Lens (Sanatan & World Traditions):** *Rajdharma*, *Kshtra Dharma*, *Raja Mandala*, civilizational friction points.
4. **Geo-Economist Lens:** Trade balances, cross-border settlement mechanisms, tariff barriers, sanctions.
5. **Geopolitical & Balance-of-Power Lens:** Alliances, strategic depth, chokepoints, perimeter security.
6. **Kinesics & Photocall Forensics Lens:** Protocol-subtracted body language, proxemics, tension scores.
7. **Cash Flow Realism & Investment Forensics Lens:** 85% haircut applied to unfinanced MOUs, verified CapEx vs PR announcements.
8. **Propaganda & Narrative Warfare Lens:** State wire framing, domestic vs foreign signaling, disinformation vectors.
9. **Petro-Logistics & Maritime Chokepoints Lens:** Tanker tracking, shadow fleets, crude rerouting, Straits of Malacca/Hormuz/Bab-el-Mandeb.
10. **Deep-State & Bureaucratic Inertia Lens:** Institutional friction, FDI regulatory vetting (Press Note 3), inter-agency continuity.
11. **Digital Sovereignty & Infrastructure Lens:** Submarine cables, telecom stack bifurcation (Huawei/ZTE exclusions), cloud data sovereignty.
12. **Hybrid Warfare & Asymmetric Leverage Lens:** Grey-zone operations, cyber disruptions, regulatory weaponization (FATF/OFAC).
13. **India Civilizational Timeline & Neighborhood Lens:** Perimeter stability, *Yogakshema*, cross-border connectivity accords.
14. **Demographic Infiltration & Weaponized Migration Lens:** Grey-zone border destabilization, Schengen/Iberian/Eastern European border pressures.
15. **Critical Minerals & Supply Chain Logistics Lens:** Heavy Rare Earth (HREE) refining concentration, lithium/cobalt processing bottlenecks.
16. **Institutional Lawfare & Sovereign Jurisdiction Lens:** Extraterritorial sanctions, FATF timing leverage, central bank reserve freezes.
17. **Food Security & Caloric Sovereignty Lens:** Fertilizer import dependencies (MOP, DAP), FCI grain buffer stocks, NFSA/PMGKAY entitlements.
18. **Military Readiness, ORBAT & Escalation Dominance Lens:** Dual-front posture, WWR ammunition reserves, IADS/S-400 air defense.
19. **Subsea Cables & Hydro-Spatial Sovereignty Lens:** Deep-sea fiber-optic cable landing stations, seabed mining, hydrophone monitoring.
20. **Astro-Politics & Counter-Space Deterrence Lens:** LEO mega-constellations, NavIC PNT autonomy, NETRA space domain awareness, ASAT deterrence.

---

## 🎭 5 Strategic Persona Projections

Audit reports and query syntheses can be projected through five distinct strategic doctrine archetypes:

- **Sanjeev Sanyal Tradition (`sanyal`):** Complex Adaptive Systems, empirical data, maritime networks, institutional reform.
- **Ajit Doval Tradition (`doval`):** Hard sovereign realism, deterrence, covert intelligence, internal security matrix.
- **S. Jaishankar Tradition (`jaishankar`):** Strategic multi-alignment, issue-based coalitions, unapologetic national interest.
- **Anand Ranganathan Tradition (`ranganathan`):** Civilizational rationalism, zero-hypocrisy empirical audit, civilizational defense.
- **Dr. Ankit Shah Tradition (`ankit_shah`):** Macro-monetary realism, de-dollarization velocity, physical gold repatriation, sovereign balance-sheet warfare.

---

## 🚀 CLI Usage & Commands

Run the platform interactively via PowerShell or Terminal:

```bash
# Display all 20 Analytical Lenses and active telemetry status
python -m geo_engine.cli lenses

# Run full 5-tier audit on a multilateral summit (e.g. 2026 BRICS Horizon)
python -m geo_engine.cli audit

# Query complex bilateral crisis through a specific strategic persona
python -m geo_engine.cli query "Analyze India-China LAC border disengagement and troop posture 2026" --persona doval

# Query monetary and gold settlement dynamics
python -m geo_engine.cli query "Evaluate de-dollarization and bilateral rupee-ruble settlement" --persona ankit_shah

# Inspect and resolve calibrated forecasts in SQLite ledger
python -m geo_engine.cli forecasts --status ACTIVE

# Run Model Context Protocol (MCP) JSON-RPC 2.0 stdio server
python -m geo_engine.cli mcp

# Run question-first video intelligence on a YouTube video
python -m geo_engine.cli video "https://youtu.be/VIDEO_ID" --query "What were the key bilateral outcomes?"
```

---

## 📡 Morning Intelligence Dispatch (Telegram Bot)

Ingests open sovereign gazettes and news feeds, scores articles across national security and geo-economics, and dispatches structured morning briefings in 4096-character Telegram-compliant chunks:

```bash
# Dry-run verification (outputs formatted markdown to console without API credentials)
python -m morning_digest.bot --dry-run

# Live dispatch (requires TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID in environment)
python -m morning_digest.bot --top 50 --live
```

---

## 🧪 Automated Testing & Verification

The test suite includes **587 comprehensive unit and integration tests** (scaling continuously from 572 comprehensive unit and integration tests, 560 comprehensive unit and integration tests, 522 comprehensive unit and integration tests, 513 comprehensive unit and integration tests, 501 comprehensive unit and integration tests, 253 comprehensive unit and integration tests, 257 comprehensive unit and integration tests, 264 comprehensive unit and integration tests, 271 comprehensive unit and integration tests, 276 comprehensive unit and integration tests, 282 comprehensive unit and integration tests, 288 comprehensive unit and integration tests, 295 comprehensive unit and integration tests, 296 comprehensive unit and integration tests, 306 comprehensive unit and integration tests, 316 comprehensive unit and integration tests, 326 comprehensive unit and integration tests, 336 comprehensive unit and integration tests, 346 comprehensive unit and integration tests, 356 comprehensive unit and integration tests, 362 comprehensive unit and integration tests, 368 comprehensive unit and integration tests, 374 comprehensive unit and integration tests, 380 comprehensive unit and integration tests, 386 comprehensive unit and integration tests, 392 comprehensive unit and integration tests, 394 comprehensive unit and integration tests, 395 comprehensive unit and integration tests, 401 comprehensive unit and integration tests, 406 comprehensive unit and integration tests, 411 comprehensive unit and integration tests, 416 comprehensive unit and integration tests, 421 comprehensive unit and integration tests, 426 comprehensive unit and integration tests, 437 comprehensive unit and integration tests, 448 comprehensive unit and integration tests, 452 comprehensive unit and integration tests, 456 comprehensive unit and integration tests, 460 comprehensive unit and integration tests, 464 comprehensive unit and integration tests, and 468 comprehensive unit and integration tests) verifying all mathematical clamping gates, Brier score calculations, Bayesian likelihood updates, temporal exponential decay ($\lambda$-weighting), pundit credibility deflators, state resistance thresholds ($R_{\text{state}}$), headless audio stream connectors, SQLite WAL concurrency, 20-lens contracts, MCP JSON-RPC protocol (including `geo_ingest_media`, `geo_arbitrate_chronology`, `geo_export_report`, `geo_learn_conversation`, `geo_verify_evidence`, `geo_quantum_evaluation`, `geo_chokepoint_sensitivity`, and `geo_quarantine_learn`), resilient EventStore ranker fallback, double deflation math, cross-session prediction scorecard (record/resolve/Brier), QueryParser-driven video lens routing, 6-domain Bayesian scenario coverage, Teleological Fallacy Sieve, cognitive warfare & behavioral conditioning metrics, dark history knowledge seeds, Multi-Pillar Chronology Arbiter (MPCA) 5-pillar Bayesian synthesis with paleogenomics and Bronze Age Sinauli anchors, astronomical degeneracy penalties, material culture collision detection, Sanatan festival velocity & temple permanence metrics, recycled disinformation filters, IMEC-Hormuz logistics matrices, Eurodollar short-squeeze dynamics, Evidence-Distortion Tensor (ALEDT), Cosmic Chronology Anchors & Debunk Registries in EventStore, 6-Perspective Civilizational Epistemic Council, Automated Video Epistemic Auditing, Strategic Archetypes (including Modi, Sai Deepak, and Dr. Rizwan Ahmed), Level-0 Atomic Chronology Gate, Kinesic Sartorial & Prosodic Telemetry, Domain-Aware Civilizational Council, Sparse Cross-Lens Dynamical Matrix (A), Closed-Loop Empirical Bayes Recalibration, Atomic Claim Decomposition & Poisoned Tail Sieve, Domestic Electoral Jurisprudence (RPA 1950/1951), Longitudinal Diagnostic Memory (Misdiagnosis Risk Tiers), Multimodal Micro-Signal Grounding (FACS Action Units AU4/AU6/AU12/AU24, Prosodic Latency & Sartorial Semiotics), Cultural Grayzone Sieve (Paṇḍit Śruti-Smṛti Stratigraphy & Asymmetric Secular Lawfare), Dynamic Adversary Retaliatory Reaction Elasticity Matrix, Sovereign Dashboard Engine (Phase 72: multi-tab interactive HTML dashboards with offline client-side blob downloaders, markdown audit exporters, and headless vector PDF compilation), Native On-Premise Acoustic DSP Engine (Phase 73: NACF fundamental frequency F0, pitch jitter perturbation, and Short-Term Energy VAD pause latency), Indefinite-Horizon Markov Chain Monte Carlo Wargamer (Phase 74: 6-state stochastic conflict attrition modeling with WWR/FX reserve modulation), Hybrid Colloquial/Hinglish Query Routing (Phase 75), Universal Report & Visualization Output Engine (Phase 76: topic-aware infographic HTML dashboard with master KPI grid, dual deep-dive columns, multilingual Web Speech audio narration in English/Hindi/Bengali, headless PDF compilation, and MCP export tooling), Covert Kinetic Deterrence & Intelligence Asset Fragility Engine (Phase 77: Doval offensive-defense deterrence elasticity, extraterritorial neutralization metrics, hawala disruption squeeze, exponential HUMINT network decay under political leaks, VIP security degradation under SPG withdrawal, foreign sanctuary resilience audits, and 5 seminal historical intelligence seeds), Sub-National Paradiplomacy, Mercenary FPV Tech Proliferation & Statutory Off-Ramp Analytics (Phase 78: CulturalGrayzoneSieve transnational faith covers, mercenary tech diffusion modeling, statutory CrPC 167/188 managed off-ramps, and VanDyke/Chin drone event seeds), Multi-Pillar Chronology Arbiter Paleogenomics Pillar & Bronze Age Media Auditing (Phase 79: Sinauli OCP 2000 BCE chariot anchors, 5-pillar weights, Rakhigarhi aDNA seeds, and automated audio stream chronological auditing), Autonomous Conversational Self-Learning & Claim Distillation Engine (Phase 80: ChatConversationDistiller translating conversational sessions into tiered ClaimItems, SQLite EventStore persistence, and MCP `geo_learn_conversation` tool), Sub-National Geographic Chokepoint & Transnational Hydrological Pincer Sieve (Phase 81: ChokepointKineticSieve closed-form $V_{\text{choke}}$, Siliguri Corridor / Doklam pincer analytics, Teesta hydrological diversion leverage, and 1971 Eastern front seeds), Defense Avionics Electronic Sovereignty & Digital Leash Sieve (Phase 82: AvionicsSovereigntySieve closed-form $\Omega_{\text{autonomy}}$, F-35 ALIS/ODIN cloud telemetry tethering, Luneburg radar reflector masking during Tarang Shakti Jodhpur, Turkish CAATSA expulsion seeds, and automated media claim routing), Longitudinal Encounter Memory Chaining & Misinformation Forensics (Phase 83: cross-session `ENC-...` provenance chains, colloquial query expansions, and proximity-framing temporal juxtaposition sieves), Maritime Sovereign Jurisprudence (Phase 84: Territorial Waters Act 80 of 1976, UNCLOS Articles 17-26/56/58 innocent passage & EEZ constraints, and Anti-Piracy Act 2022 universal jurisdiction), Dynamic Lens-Coupled MCMC Wargaming (Phase 85: `seed_from_lens_evaluations` coupling 20-lens outputs to stochastic conflict trajectories), Longitudinal Brier Ledger Calibration (Phase 86: historical crisis backtesting across resolved SQLite forecasts), Sovereign Knowledge Seed Expansion (Phase 87: 7 maritime/foreign funding turning points & 8 historical forecast benchmarks), Sub-National Sacred Geography & Religious Endowment Sieve (Phase 88: SubNationalEndowmentSieve closed-form $S_{\text{endowment}}$, Waqf Act Section 40 vs HR&CE statutory asymmetry, char-land riverine cadastre vagueness, and Srimanta Sankardev Sattra encroachment protection), Executive Policy Rollback Elasticity Model (Phase 89: BureaucraticRollbackModel closed-form $R_{\text{rollback}}$, quantifying administrative guideline disconnect and half-life under mass sociopolitical mobilization), Sartorial & Semiotic Micro-Signal Forensics (Phase 90: SartorialSemioticSieve closed-form $C_{\text{sartorial}}$, Gamusa/saffron/corporate attire semiotics, diplomatic posture dissonance, and acoustic prosody coupling), Sub-National Legal Grounding Seeds & Query Expansion (Phase 91: IMDT strike-down, Gorukhuti eviction, Assam RPA 8A delimitation, UGC rollback, and Himanta Biswa Sarma parsing), Intra-Civilizational Faultline & Statutory Due Process Sieve (Phase 93: IntraCivilizationalFaultlineSieve closed-form $F_{\text{fracture}}$, Section 18A SC/ST Act statutory asymmetry, meritocratic erosion risk, and caste polarization modeling), Extraterritorial Sovereign Asymmetry Sieve (Phase 94: ExtraterritorialSovereignAsymmetrySieve closed-form $A_{\text{sovereign}}$, foreign mercenary diplomatic immunity vs domestic parity, and Section 188 CrPC jurisdiction), Antithetical Rhetorical Forensics Sieve (Phase 95: AntitheticalRhetoricSieve closed-form $W_{\text{antithesis}}$, oratorical premise activation vs nominal restraint claims, and YouTube media audit integration), Cognitive Warfare Historical Grounding Seeds (Phase 96: 1953 Ambedkar Rajya Sabha warning, 2018 SC/ST Act Section 18A parliamentary override, 2024 Matthew VanDyke quiet deportation, Brier-resolved forecast benchmark, and Neeraj Atri leader query routing), Asymmetric Interception Attrition Sieve (Phase 98: AsymmetricInterceptionSieve closed-form $C_{\text{burnout}}$, SM-2/PAC-3 magazine exhaustion, Red Sea Houthi drone attrition), Diaspora Backlash & Host Vulnerability Sieve (Phase 99: DiasporaBacklashSieve closed-form $V_{\text{diaspora}}$, Texas Hanuman temple nativist polarization amplifier), Diplomatic Counter-Intelligence Sieve & STEM Capital Dilution Sieve (Phase 100: DiplomaticCounterIntelSieve closed-form $L_{\text{intel}}$ tenure leaks and STEMCapitalDilutionSieve closed-form $D_{\text{stem}}$ lab capex dilution), Historical Intelligence Forensics & Query Expansion Seeds (Phase 101: 1963 Nehru MEA directive, 1992 Tehran RAW network compromise, Hamid Ansari/Srijan Pal Singh/J. Sai Deepak parsing, and automated media claim auditing), Word-Boundary Regex Tokenization (Phase 103: `matches_keyword` discrete token lookbehind/lookahead `(?<!\\w)kw(?!\\w)` in QueryParser), Epistemic Knowledge Graph & Multi-Hop Causal Inference Engine (Phase 104: `EpistemicKnowledgeGraph`, `CausalNode`, `CausalEdge`, `CausalPath` with hop attenuation $\alpha=0.85$ and 5 canonical historical/geoeconomic shock chains), Asynchronous Media Audit Worker Queue (Phase 105: `MediaAuditWorkerQueue` decoupled background thread pool with SQLite `media_audit_jobs` state persistence), Multi-Century Historical Ground-Truth Seeds & Brier Ledger Calibration (Phase 106: 1770 EIC saltpetre monopsony, 1871 Criminal Tribes Act, 1991 BoP emergency gold airlift, 14 resolved forecast benchmarks, and $B=0.0256$ Brier calibration), Epistemic Speaker Archetype Registry & Profiling Engine (Phase 108: `EpistemicSpeakerProfiler`, `SpeakerProfile`, `SpeakerArchetype` with 11 canonical profiles including Neeraj Atri, J. Sai Deepak, Dr. B.R. Ambedkar, Srijan Pal Singh, and Hamid Ansari), 4-Vector Discourse Decomposition Engine (Phase 109: `DiscourseVectorDecomposition`, `DiscourseDecompositionEngine` dissecting speech into factuality, ideology, agenda, and negative-space omission penalties), Cultural & Religious Grayzone Sieve (Phase 110: `CulturalReligiousGrayzoneSieve` modeling direct tax grievance, statutory due process asymmetry, and intra-coalition fracturing, plus Canonical Shock Chain 6 in `EpistemicKnowledgeGraph`), Layman Intuitive Synthesis Layer & Causal Graph Shock Propagation (Phase 111: `LaymanSynthesizer` translating multidimensional forensic matrices into plain-language metaphors, coupled to dynamic causal shock cascades in `SummitSynthesizer`), Autonomous Conversational Claim Distillation (Phase 113: `ChatConversationDistiller`, `DistilledClaim`, and `DistillationReport`), High-Concurrency Persistent Storage Hardening (Phase 114: WAL pragmas, 30s busy timeout, `transaction_scope`, and `claim_distillations` table in `EventStore`), Streaming Live Media Ingestion & Real-Time Rolling Auditor (Phase 115: `StreamingChunkAuditor`, `StreamingAudioChunk`, and `StreamingDiscourseAlert` in `audio_stream.py`), Lightweight Dense Semantic Retrieval (Phase 116: `DenseSemanticIndex` TF-IDF sub-word cosine index and `scan_text_for_omissions` in `negative_space.py`), Epistemic Speaker Archetype Expansion (Phase 118: Dr. Kumar Vishwas `INDIC_CULTURAL_RHETORIC` and Dr. Sudhanshu Trivedi `VEDIC_SCIENTIFIC_NATIONALISM` integration into `EpistemicSpeakerProfiler`), Epistemic Knowledge Graph Causal Expansion & Canonical Reference Library Integration (Phase 122–125: `KNOWLEDGE_LIBRARY_GEO_POLITICS.md` canonical reference and 30-node `EpistemicKnowledgeGraph` Section 7 expansion), Epistemic Speaker Council Expansion (Phase 127: Pushpendra Kulshrestha `INDIC_CULTURAL_RHETORIC` integration), Section 8 Causal Knowledge Graph Expansion & Pre-Ahom Riverine Epigraphy Hardening (Phase 128–131: 32-node `EpistemicKnowledgeGraph` and epigraphic claim distillation), Section 9 Aviation Sabotage & Dual-Use Biosecurity Shock Hardening (Phase 132–135: 34-node `EpistemicKnowledgeGraph`, aviation counter-terrorism & pathogen distillation), Section 10 Post-Quantum Cryptography & Sovereign Gold Reserve Repatriation (Phase 136–139: Horizon-Adaptive Equity & Dynamic Discount Rate Engine `investment_horizon.py`, 36-node `EpistemicKnowledgeGraph`, PQC/gold/equity claim distillation), Autonomous Sovereign Video Studio Engine (Phase 140–143: `geo_engine/studio/` multilingual script & scene director in English/Hindi/Bengali/Sanskrit, voice & audio ducking synthesizer, multi-track video assembler), Autonomous Scattered-Story Cinema Pipeline & Character Continuity Engine (Phase 145: `StoryDistiller`, `CharacterContinuityEngine`, 3-act dramatic screenplay distillation, and CLI cinema mode), Local 1080p Frame Renderer & Binary Video Compilation Engine (Phase 146: `LocalFrameRenderer` offline slide synthesis, `VideoAssembler.render_complete_mp4` local FFmpeg binary muxing, CLI `--render` execution flag), Cinematic Ken Burns Camera Motion, Procedural Harmonic Soundscape & EventStore Self-Learning Engine (Phase 147: zoompan push-in/tilt-up/tracking camera dynamics, sub-bass 55Hz/110Hz ambient drone pad ducking, ChatConversationDistiller & EventStore closed-loop claim learning), Multimodal Micro-Signal Telemetry Bridge & Dynamic Causal Knowledge Graph Ingestion (Phase 148: `MultimodalMicroSignalBridge` connecting acoustic DSP to `KinesicsLens`, and `EpistemicKnowledgeGraph.augment_from_distilled_claims`), Studio Typography & Subtitle Multiplexing (Phase 149), Self-Learning Loop Closure & Bundle Synchronization (Phase 150), Statistical Manipulation & Sacred Calendar Provocation Sieves (Phase 151), Autonomous Forecast Resolution Daemon, Infographic Gauges, Multi-Source Sovereign RSS & Shockwave Cascade Engine (Phases 152–155), Evidence Intelligence & Fact Verification Engine (Phases 156–160: 7 standardized evidence-based verdicts, atomic claim extraction, evidentiary triangulation against EventStore & Sovereign RSS, source independence index, and MCP/CLI verification tools), Evidence Sanitization, Qualifier Preservation, Prompt Injection Defense & Knowledge Quarantine (Phases 161–165: explicit ConfidenceMetadata calibration tagging, truth-conditional qualifier retention, EvidenceSanitizer injection strip & untrusted boundary encapsulation, EventStore claim_quarantine governance lifecycle with promotion/rollback, and granular unsupported vs unverifiable arbitration), Quantum Information Statecraft, Basal Energy/Caloric Fertilizer Chokepoint Diagnostics, and Governed Autonomous Safe Learning Pipeline (Phases 166–170: QuantumInformationSieve multi-vector alignment superposition $|\Psi\rangle$, Shannon alignment entropy, kinetic collapse thresholds, observer measurement disturbance $M_{\text{disturb}} = 1 - e^{-\lambda N}$, EnergyFertilizerChokepointSieve closed-form crude passthrough to CAD/CPI/OMC, nutrient chokepoint vulnerability index, and AutonomousLearner safe proposition extraction with zero codebase mutation), Cultural & Religious Grayzone Demographic Vetoes, Juvenile Shield Warfare & Agrarian Water-Cartel Hydrological Sieve (Phases 175–178: CulturalGrayzoneSieve closed-form demographic tipping points Makki <10% vs Madani >=25%, extrajudicial street vetoes, 5th-Gen juvenile shield statutory exploit paralysis, and AgrarianWaterCartelSieve crop-water asymmetry 17.88x, CAG irrigation fiscal leakage 0.99, and Naam Foundation civil society resilience multiplier 8.54x), Judicial Subversion, Tech Sovereignty Spectrum Allocation & Urban Insurrection Risk Sieves (Phases 181–185: JudicialSubversionSieve Albanian Supreme Court arson deterrence under BNS 152, TechSovereigntySieve $30B+ domestic capex insulation vs Starlink administrative spectrum allocation, and UrbanInsurrectionRiskSieve FCRA ₹3,000 daily stipends, camera traps & juvenile vanguard shields), Two Imperial Pipes, Coercion Premium & Protocol-Layer Digital Sovereignty (Phases 186–190: ImperialSubversionPipesSieve telecommunication switchboard sovereignty vs FCRA conduits & 1974 ITT Chile/India precedent, CoercionPremiumSieve asymmetric non-electoral arterial highway/rail blockades & deadweight commuter economic friction, and ProtocolLayerSovereigntySieve DIRV Shakti/Vega RISC-V, BharOS, UPI/ONDC, Bhashini vs China's Clone Trap), Granovetter Crowd Cascade Thresholds, State Machiavellian Inaction Sieve, Corporate Astroturfing Sieve, Inactive Ledger Activation & Calibration Seeding (Phases 193–197), , Critical Refinery Cyber-Kinetic Sabotage & Industrial SCADA Resilience (Phase 274), Domestic HNWI Capital Formation & Tax Competitiveness (Phase 275), Sovereign Gold Repatriation & BIS Vault Immunity (Phase 276), Multi-Agent Group-Chat Consensus & Iterative Arbitration (Phase 277), Paleogenomic Demographic Continuity & aDNA Admixture Validation (Phase 278), Multidisciplinary Epistemic Triangulation & Cross-Domain Consensus (Phase 279), Biosphere Thermodynamic Soil Resilience & Groundwater Depletion (Phase 280), Dharmic Soft Power & Cultural Decolonization (Phase 281), Sectoral Capital Rotation & Grid Constraint Sieve (Phase 282), Island EEZ Maritime Net Security Sieve (Phase 283), Programmable CBDC Surveillance Sieve (Phase 284), Inter-Agency Counter-Subversion Synergy Sieve (Phase 285), Commercial Bank Asset Quality & CRAR Banking Fortress Sieve (Phase 286), Sub-National Bureaucratic Friction Sieve (Phase 287), Indigenous GaN AESA Radar Sovereignty Sieve (Phase 288), Extreme High-Altitude Airlift Logistics Sieve (Phase 289), Big Tech Algorithmic Sovereignty Sieve (Phase 290), Sacred Economy & Religious Tourism Multiplier Sieve (Phase 291), Outward Direct Investment Asset Capture Sieve (Phase 292), Archaeo-Astronomical & Epigraphic Dating Sieve (Phase 293), Deep-State Black Project Intelligence Sieve (Phase 294), and 10 Anti-Drift Quality Gates:


```bash
python -m pytest tests/ -v
```

---

## 🛡️ License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE) for details.
Designed for sovereign policy analysis, strategic intelligence research, and high-stakes geo-economic foresight.
