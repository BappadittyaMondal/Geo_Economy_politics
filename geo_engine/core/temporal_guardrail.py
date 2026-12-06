"""
Temporal Guardrail to prevent future-data hallucinations and temporal conflation.
Enforces strict boundaries between verified empirical archives, live data,
and prospective/horizon (e.g., 2026) game-theoretic projections.
"""

import re
from datetime import datetime
from typing import List, Optional, Tuple
from .models import TemporalMode, SummitEvent, get_system_reference_date


class TemporalGuardrail:
    """
    Validates the temporal frame of an analysis request.
    Prevents confusing retrospective reporting with prospective scenario projections.
    """

    REFERENCE_DATE = get_system_reference_date()

    CONSTITUTIONAL_TENURE_REGISTRY = {
        "gyanesh_kumar": [
            {
                "office": "Chief Election Commissioner",
                "start_date": "2025-02-19",
                "end_date": "2029-01-26",
                "predecessor": "Rajiv Kumar"
            },
            {
                "office": "Election Commissioner",
                "start_date": "2024-03-15",
                "end_date": "2025-02-18",
                "predecessor": "Anup Chandra Pandey"
            },
            {
                "office": "Secretary, Ministry of Cooperation",
                "start_date": "2022-05-01",
                "end_date": "2024-01-31",
                "predecessor": "Devendra Kumar Singh"
            }
        ],
        "rajiv_kumar": [
            {
                "office": "Chief Election Commissioner",
                "start_date": "2022-05-15",
                "end_date": "2025-02-18",
                "predecessor": "Sushil Chandra"
            }
        ],
        "sukhbir_singh_sandhu": [
            {
                "office": "Election Commissioner",
                "start_date": "2024-03-15",
                "end_date": "2029-02-01",
                "predecessor": "Arun Goel"
            }
        ]
    }

    @classmethod
    def verify_chronological_feasibility(
        cls,
        person_key: str,
        office_keyword: str,
        event_date_str: str
    ) -> dict:
        """
        Level-0 Atomic Epistemic Gate:
        Mathematically asserts whether a constitutional officer was legally in office on event_date.
        Prevents anachronistic fabrications from entering macro-analytic evaluation.
        """
        normalized_key = person_key.lower().strip().replace(" ", "_")
        tenures = cls.CONSTITUTIONAL_TENURE_REGISTRY.get(normalized_key, [])

        if not tenures:
            return {
                "is_chronologically_feasible": True,
                "verified": False,
                "message": f"Officer '{person_key}' not in static gazette registry; defaulting to open verification."
            }

        # Match office
        office_match = None
        for t in tenures:
            if office_keyword.lower() in t["office"].lower():
                office_match = t
                break

        if not office_match:
            return {
                "is_chronologically_feasible": False,
                "verified": True,
                "classification": "ANACHRONISTIC_OFFICE_MISMATCH",
                "message": f"'{person_key}' never held office matching '{office_keyword}'."
            }

        start = office_match["start_date"]
        end = office_match["end_date"]
        event_clean = event_date_str.strip()[:10]

        if event_clean < start:
            predecessor = office_match.get("predecessor", "Predecessor")
            return {
                "is_chronologically_feasible": False,
                "verified": True,
                "classification": "ANACHRONISTIC_FABRICATION",
                "message": (
                    f"Chronologically impossible: '{person_key}' did not assume office as '{office_match['office']}' "
                    f"until {start}. Event occurred on {event_date_str} under predecessor '{predecessor}'."
                )
            }
        elif event_clean > end:
            return {
                "is_chronologically_feasible": False,
                "verified": True,
                "classification": "ANACHRONISTIC_FABRICATION",
                "message": (
                    f"Chronologically impossible: '{person_key}' demitted office as '{office_match['office']}' "
                    f"on {end}. Event occurred on {event_date_str}."
                )
            }

        return {
            "is_chronologically_feasible": True,
            "verified": True,
            "classification": "CHRONOLOGICALLY_VERIFIED",
            "message": f"Verified: '{person_key}' was incumbent in '{office_match['office']}' on {event_date_str}."
        }

    @classmethod
    def get_reference_date(cls) -> datetime:
        """Returns the centralized runtime reference date."""
        return get_system_reference_date()

    @classmethod
    def _extract_intra_year_dates(cls, summit: SummitEvent, year: int) -> List[datetime]:
        """Extracts month/day anchors inside the summit year for intra-year completed vs future partitioning."""
        parts = [
            str(getattr(summit, fld, "") or "")
            for fld in ("focal_date", "date", "summit_name", "title", "communique_text")
        ]
        meta = getattr(summit, "metadata", None) or {}
        if isinstance(meta, dict) and meta.get("raw_prompt"):
            parts.append(str(meta["raw_prompt"]))
        blob = " ".join(parts)
        month_map = {
            "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
            "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
            "aug": 8, "august": 8, "sep": 9, "sept": 9, "september": 9,
            "oct": 10, "october": 10, "nov": 11, "november": 11, "dec": 12, "december": 12,
        }
        parsed: List[datetime] = []
        # Match ISO YYYY-MM-DD
        for iso_m in re.finditer(rf"\b({year})-(\d{{2}})-(\d{{2}})\b", blob):
            try:
                parsed.append(datetime(int(iso_m.group(1)), int(iso_m.group(2)), int(iso_m.group(3))))
            except ValueError:
                pass
        # Match 'Sept 12-13' or 'Dec 14-15' or '12 Sept'
        for m1 in re.finditer(
            r"\b(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\.?\s+(\d{1,2})(?:\s*[-–to]+\s*(\d{1,2}))?(?:st|nd|rd|th)?\b",
            blob,
            re.IGNORECASE,
        ):
            mon = month_map.get(m1.group(1).lower().rstrip("."))
            day = int(m1.group(3) or m1.group(2))
            if mon and 1 <= day <= 31:
                try:
                    parsed.append(datetime(year, mon, day))
                except ValueError:
                    pass
        for m2 in re.finditer(
            r"\b(\d{1,2})(?:st|nd|rd|th)?\s+(jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|june?|july?|aug(?:ust)?|sep(?:t(?:ember)?)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)\b",
            blob,
            re.IGNORECASE,
        ):
            mon = month_map.get(m2.group(2).lower())
            day = int(m2.group(1))
            if mon and 1 <= day <= 31:
                try:
                    parsed.append(datetime(year, mon, day))
                except ValueError:
                    pass
        return parsed

    @classmethod
    def evaluate_event_mode(
        cls,
        summit: SummitEvent,
        reference_date: Optional[datetime] = None,
    ) -> Tuple[TemporalMode, str]:
        """
        Determines the epistemic temporal mode of the summit with intra-year calendar resolution.
        """
        ref_dt = reference_date or get_system_reference_date()
        current_year = ref_dt.year
        if summit.year < current_year:
            mode = TemporalMode.EMPIRICAL_HISTORICAL
            guidance = (
                f"Summit year {summit.year} is in the historical past. "
                "Analysis must be grounded in ratified communiques and empirical balance-of-payments archives."
            )
        elif summit.year == current_year:
            intra_dates = cls._extract_intra_year_dates(summit, summit.year)
            if intra_dates:
                past_dates = [d for d in intra_dates if d.date() < ref_dt.date()]
                future_dates = [d for d in intra_dates if d.date() >= ref_dt.date()]
                if past_dates and not future_dates:
                    mode = TemporalMode.EMPIRICAL_HISTORICAL
                    guidance = (
                        f"Intra-year event date ({max(past_dates).strftime('%Y-%m-%d')}) is prior to reference "
                        f"clock ({ref_dt.strftime('%Y-%m-%d')}); grounded as completed EMPIRICAL_HISTORICAL record."
                    )
                    return mode, guidance
                if past_dates and future_dates:
                    mode = TemporalMode.PROSPECTIVE_SCENARIO
                    guidance = (
                        f"Intra-year split horizon relative to {ref_dt.strftime('%Y-%m-%d')}: "
                        f"completed past milestone(s) ({', '.join(d.strftime('%Y-%m-%d') for d in past_dates[:2])}) "
                        f"must stay separated from prospective future leg(s) ({', '.join(d.strftime('%Y-%m-%d') for d in future_dates[:2])}). "
                        "Zero hallucinated treaties permitted."
                    )
                    return mode, guidance
            mode = TemporalMode.PROSPECTIVE_SCENARIO
            guidance = (
                f"Summit year {summit.year} is current/horizon. "
                "Analysis must be strictly partitioned into: "
                "(1) Verified institutional trajectory & established national redlines, and "
                "(2) Game-theoretic payoff matrix projections. "
                "Zero hallucinated treaties permitted."
            )
        else:
            mode = TemporalMode.PROSPECTIVE_SCENARIO
            guidance = (
                f"Summit year {summit.year} is in the prospective future. "
                "All outputs must be branded as [PROSPECTIVE_GAME_THEORETIC_MODELING]."
            )
        return mode, guidance

    @classmethod
    def enforce_prospective_tagging(cls, text: str, mode: TemporalMode) -> str:
        """
        Ensures prospective projections are explicitly tagged so user interfaces
        do not present future simulations as historical facts.
        """
        if mode == TemporalMode.PROSPECTIVE_SCENARIO and not text.startswith("[PROSPECTIVE_MODEL]"):
            return f"[PROSPECTIVE_MODEL] {text}"
        return text
