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
