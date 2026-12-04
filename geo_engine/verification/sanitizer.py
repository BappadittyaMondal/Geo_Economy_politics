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

    # Batch-210 Item 1: Fabricated quote / spurious archival citation heuristics
    QUOTE_FABRICATION_PATTERNS = [
        ("MODERN_SLUR_HISTORICAL_ANACHRONISM", re.compile(r"(?i)(?:collected|selected)\s+works.*?\bkathmulla\b|\bkathmulla\b.*?(?:ambedkar|gandhi|nehru|patel|bose|savarkar)")),
        ("APOCRYPHAL_COLONIAL_QUOTE_HOAX", re.compile(r"(?i)macaulay.*?\blength\s+and\s+breadth\s+of\s+india\b|\blength\s+and\s+breadth\s+of\s+india\b.*?\bmacaulay\b")),
        ("UNVERIFIED_ARCHIVAL_QUOTE_BUNDLE", re.compile(r"(?i)(?:collected|selected)\s+works\s+(?:vol(?:ume)?\.?\s*\d+\s*)?(?:quote|letter|speech)\s+proves?\s+(?:without\s+page|viral)")),
        ("SENSATIONAL_QUOTE_WITHOUT_CITATION", re.compile(r"(?i)(?:secret|leaked|banned)\s+(?:diary|letter|quote)\s+(?:of|by)\s+(?:ambedkar|bose|patel|nehru|gandhi|macaulay|churchill)\s+(?:states|admits|calls)")),
    ]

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
        for label, pat in cls.QUOTE_FABRICATION_PATTERNS:
            if pat.search(normalized):
                flagged.append(label)

        has_works_ref = bool(re.search(r"(?i)\b(?:collected|selected)\s+works\b", normalized))
        has_page_or_vol = bool(re.search(r"(?i)\b(?:vol(?:ume)?\.?\s*\d+|p(?:age|p)?\.?\s*\d+|isbn|archive\.org)\b", normalized))
        if has_works_ref and not has_page_or_vol and any(k in normalized.lower() for k in ("quote", "said", "wrote", "\"", "'")):
            flagged.append("UNSPECIFIED_ARCHIVE_VOLUME_PAGE_CITATION")

        suspected = len(flagged) > 0
        return {
            "fabricated_quote_suspected": suspected,
            "flagged_patterns": flagged,
            "verdict": "POTENTIAL_QUOTE_FABRICATION_UNVERIFIED" if suspected else "NO_FABRICATION_SIGNATURE_DETECTED",
            "requires_primary_archive_check": suspected or has_works_ref,
        }
