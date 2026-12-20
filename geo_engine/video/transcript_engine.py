"""
Transcript retrieval engine for YouTube videos.
Supports extraction of timestamped caption segments with resilient fallback for offline/simulated analysis.
"""

from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class TranscriptSegment(BaseModel):
    """A single timestamped caption segment from a video transcript."""
    text: str
    start: float
    duration: float

    @property
    def end(self) -> float:
        return self.start + self.duration

    @property
    def timestamp_str(self) -> str:
        """Formats start time as MM:SS or HH:MM:SS."""
        total_seconds = int(self.start)
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        seconds = total_seconds % 60
        if hours > 0:
            return f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        return f"{minutes:02d}:{seconds:02d}"


class TranscriptResult(BaseModel):
    """Container for parsed video transcript segments."""
    video_id: str
    segments: List[TranscriptSegment] = Field(default_factory=list)
    language: str = "en"
    is_simulated: bool = False
    is_degraded: bool = False
    transcripts_disabled: bool = False
    rate_limited_429: bool = False
    caption_block_reason: str = ""
    fallback_mode: Optional[str] = None

    @property
    def full_text(self) -> str:
        return " ".join(s.text.strip() for s in self.segments if s.text.strip())


class VideoTranscriptEngine:
    """Fetches or simulates timestamped transcripts for YouTube videos."""

    SIMULATED_CORPUS = [
        TranscriptSegment(
            text="Welcome everyone. Today we analyze the shifting dynamics of the Indian Ocean and critical maritime routes.",
            start=0.0,
            duration=12.0
        ),
        TranscriptSegment(
            text="The Malacca Dilemma and the Sunda Strait represent vital chokepoints where energy security meets naval strategy.",
            start=12.0,
            duration=18.0
        ),
        TranscriptSegment(
            text="India's deployment of deep-sea hydrophone arrays and subsea cable protection around the Andaman and Nicobar Islands is pivotal.",
            start=30.0,
            duration=22.0
        ),
        TranscriptSegment(
            text="Looking at the financial ledger, bilateral rupee-dirham settlements and Vostro accounts have insulated petro-imports.",
            start=52.0,
            duration=20.0
        ),
        TranscriptSegment(
            text="Meanwhile, in low Earth orbit, NavIC satellite constellation expansion provides sovereign positioning against external GPS denial.",
            start=72.0,
            duration=24.0
        ),
        TranscriptSegment(
            text="To conclude, strategic autonomy relies not on grand rhetoric, but on hard physical buffers in grain, energy, and subsea cables.",
            start=96.0,
            duration=24.0
        ),
    ]

    @staticmethod
    def infer_preferred_languages(
        title: str = "",
        description: str = "",
        default: Optional[List[str]] = None,
    ) -> List[str]:
        """Infer native caption language order from title + description script ratio."""
        sample = f"{title or ''} {(description or '')[:600]}".strip()
        if not sample:
            return list(default) if default else ["en", "hi"]
        ascii_alpha = sum(1 for ch in sample if ("a" <= ch.lower() <= "z"))
        devanagari = sum(1 for ch in sample if "\u0900" <= ch <= "\u097f")
        bengali = sum(1 for ch in sample if "\u0980" <= ch <= "\u09ff")
        total = ascii_alpha + devanagari + bengali
        if total < 8:
            return list(default) if default else ["en", "hi"]
        if bengali > ascii_alpha and bengali >= devanagari:
            return ["bn", "en", "hi"]
        if devanagari > ascii_alpha * 0.45:
            return ["hi", "en"]
        return ["en", "hi"]

    @staticmethod
    def should_try_secondary_track(
        language_code: str,
        full_text: str,
        duration_seconds: float,
    ) -> Optional[List[str]]:
        """Queue 24.4: Flag low-density regional tracks (<250 chars/min) so callers merge/fallback to hi/en."""
        lang = str(language_code or "").split("-")[0].lower()
        if lang not in ("mr", "bn", "ta", "te", "gu"):
            return None
        dur_min = max(0.0, float(duration_seconds or 0.0)) / 60.0
        if dur_min < 2.0:
            return None
        chars_per_min = len((full_text or "").strip()) / dur_min
        if chars_per_min < 250.0:
            return ["hi", "en"]
        return None

    @classmethod
    def fetch_transcript(
        cls,
        video_id: str,
        custom_segments: Optional[List[Dict[str, Any]]] = None,
        preferred_languages: Optional[List[str]] = None,
        metadata_fallback: Optional[Dict[str, Any]] = None
    ) -> TranscriptResult:
        """
        Retrieves transcript for a video ID.
        If custom_segments are provided, parses and returns them.
        Attempts youtube_transcript_api if installed.
        If captions are unavailable and metadata_fallback is provided, synthesizes degraded segments from metadata.
        Else returns structured simulated transcript marked with explicit simulation and degradation flags.
        """
        if custom_segments:
            segments = [
                TranscriptSegment(
                    text=str(s.get("text", "")),
                    start=float(s.get("start", 0.0)),
                    duration=float(s.get("duration", 0.0))
                )
                for s in custom_segments
            ]
            return TranscriptResult(
                video_id=video_id,
                segments=segments,
                language="en",
                is_simulated=False,
                is_degraded=False,
                fallback_mode=None
            )

        # Attempt dynamic extraction via youtube_transcript_api (modern and legacy interfaces)
        transcripts_disabled_flag = bool((metadata_fallback or {}).get("transcripts_disabled", False))
        rate_limited_429_flag = bool((metadata_fallback or {}).get("rate_limited_429", False))
        caption_block_reason = (
            "HTTP_429_IP_BLOCKED" if rate_limited_429_flag
            else ("TRANSCRIPTS_DISABLED" if transcripts_disabled_flag else "")
        )

        def _classify_exc(exc: Exception) -> None:
            nonlocal transcripts_disabled_flag, rate_limited_429_flag, caption_block_reason
            ename = type(exc).__name__
            emsg = str(exc).lower()
            if "IpBlocked" in ename or "RequestBlocked" in ename or "TooManyRequests" in ename or "429" in emsg or "too many requests" in emsg:
                rate_limited_429_flag = True
                caption_block_reason = "HTTP_429_IP_BLOCKED"
            elif "TranscriptsDisabled" in ename or ("disabled" in emsg and "unavailable" not in emsg):
                transcripts_disabled_flag = True
                if not caption_block_reason:
                    caption_block_reason = "TRANSCRIPTS_DISABLED"
            elif "NoTranscriptFound" in ename:
                transcripts_disabled_flag = True
                if not caption_block_reason:
                    caption_block_reason = "TRANSCRIPTS_DISABLED"

        try:
            from youtube_transcript_api import YouTubeTranscriptApi
            langs = (
                list(preferred_languages)
                if preferred_languages
                else cls.infer_preferred_languages(
                    title=str((metadata_fallback or {}).get("title") or ""),
                    description=str((metadata_fallback or {}).get("description") or ""),
                )
            )
            fetched = None
            detected_lang = langs[0]

            if hasattr(YouTubeTranscriptApi, "get_transcript"):
                # Legacy youtube_transcript_api static method
                fetched = YouTubeTranscriptApi.get_transcript(video_id, languages=langs)
            else:
                # Modern youtube_transcript_api (instance-based or list/fetch)
                api = YouTubeTranscriptApi()
                try:
                    t_list = api.list(video_id)
                    try:
                        transcript_obj = t_list.find_transcript(langs)
                    except Exception:
                        transcript_obj = next(iter(t_list))
                    detected_lang = getattr(transcript_obj, "language_code", langs[0])
                    fetched = transcript_obj.fetch()
                except Exception as inner_exc:
                    _classify_exc(inner_exc)
                    fetched = api.fetch(video_id, languages=langs)

            segments = []
            for item in fetched:
                txt = getattr(item, "text", None) if hasattr(item, "text") else item.get("text", "")
                st = getattr(item, "start", None) if hasattr(item, "start") else item.get("start", 0.0)
                dur = getattr(item, "duration", None) if hasattr(item, "duration") else item.get("duration", 0.0)
                segments.append(
                    TranscriptSegment(
                        text=str(txt),
                        start=float(st or 0.0),
                        duration=float(dur or 0.0)
                    )
                )

            if segments:
                return TranscriptResult(
                    video_id=video_id,
                    segments=segments,
                    language=detected_lang,
                    is_simulated=False,
                    is_degraded=False,
                    transcripts_disabled=False,
                    rate_limited_429=False,
                    caption_block_reason="",
                    fallback_mode=None
                )
        except Exception as outer_exc:
            _classify_exc(outer_exc)

        # Attempt direct web player response caption scraping if API failed
        try:
            import urllib.request
            import json
            import re
            import html
            watch_url = f"https://www.youtube.com/watch?v={video_id}"
            req = urllib.request.Request(
                watch_url,
                headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                page_html = resp.read().decode("utf-8", errors="ignore")

            pr_match = re.search(r'ytInitialPlayerResponse\s*=\s*({.+?});', page_html)
            if not pr_match:
                pr_match = re.search(r'var ytInitialPlayerResponse\s*=\s*({.+?});', page_html)

            if pr_match:
                player_data = json.loads(pr_match.group(1))
                caption_tracks = player_data.get("captions", {}).get("playerCaptionsTracklistRenderer", {}).get("captionTracks", [])
                if caption_tracks:
                    # Select caption track matching inferred/preferred languages instead of blindly grabbing caption_tracks[0]
                    target_langs = (
                        list(preferred_languages)
                        if preferred_languages
                        else cls.infer_preferred_languages(
                            title=str((metadata_fallback or {}).get("title") or ""),
                            description=str((metadata_fallback or {}).get("description") or ""),
                        )
                    )
                    chosen_track = None
                    for tl in target_langs:
                        tl_base = tl.split("-")[0].lower()
                        for tr in caption_tracks:
                            lc = str(tr.get("languageCode") or "").lower()
                            if lc == tl.lower() or lc.startswith(tl_base):
                                chosen_track = tr
                                break
                        if chosen_track is not None:
                            break
                    cap_url = (chosen_track or caption_tracks[0]).get("baseUrl")
                    if cap_url:
                        cap_req = urllib.request.Request(cap_url, headers={"User-Agent": "Mozilla/5.0"})
                        with urllib.request.urlopen(cap_req, timeout=10) as c_resp:
                            cap_xml = c_resp.read().decode("utf-8", errors="ignore")
                        matches = re.findall(r'<text start="([\d\.]+)" dur="([\d\.]+)"[^>]*>(.*?)</text>', cap_xml)
                        if matches:
                            segments = [
                                TranscriptSegment(
                                    text=html.unescape(t).replace("\n", " ").strip(),
                                    start=float(s),
                                    duration=float(d)
                                )
                                for s, d, t in matches
                            ]
                            return TranscriptResult(
                                video_id=video_id,
                                segments=segments,
                                language=caption_tracks[0].get("languageCode", "en"),
                                is_simulated=False,
                                is_degraded=False,
                                fallback_mode=None
                            )
                else:
                    # Queue 13.1 / 15.4: Live YouTube playable video (OK / LOGIN_REQUIRED) with zero caption tracks -> fail-closed untranscribed flag
                    # Invalid/nonexistent mock IDs (playabilityStatus == ERROR / Video unavailable) fall back cleanly for offline/mock tests.
                    play_status = str(player_data.get("playabilityStatus", {}).get("status", "")).upper()
                    if play_status in ("OK", "LOGIN_REQUIRED"):
                        transcripts_disabled_flag = True
                        if not caption_block_reason:
                            caption_block_reason = "LOGIN_REQUIRED" if play_status == "LOGIN_REQUIRED" else "TRANSCRIPTS_DISABLED"
        except Exception as scrape_exc:
            _classify_exc(scrape_exc)

        # Check for authentic video metadata fallback before resorting to synthetic corpus
        if metadata_fallback:
            title = metadata_fallback.get("title", "")
            desc = metadata_fallback.get("description", "")
            kws = metadata_fallback.get("keywords", [])
            meta_segments = []
            if transcripts_disabled_flag:
                meta_segments.append(TranscriptSegment(
                    text="[T_UNTRANSCRIBED] Transcripts disabled; title-only spoken inference strictly quarantined.",
                    start=0.0,
                    duration=5.0,
                ))
            if rate_limited_429_flag:
                meta_segments.append(TranscriptSegment(
                    text="[HTTP_429_RATE_LIMITED] YouTube caption request blocked (HTTP 429); spoken speech unverified.",
                    start=0.0,
                    duration=5.0,
                ))
            if title:
                meta_segments.append(TranscriptSegment(text=f"[METADATA_TITLE] {title}", start=0.0, duration=10.0))
            if desc:
                meta_segments.append(TranscriptSegment(text=f"[METADATA_DESCRIPTION] {desc[:800]}", start=10.0, duration=30.0))
            if kws:
                kw_str = ", ".join(kws) if isinstance(kws, list) else str(kws)
                meta_segments.append(TranscriptSegment(text=f"[METADATA_KEYWORDS] {kw_str}", start=40.0, duration=20.0))
            if meta_segments:
                fb_mode = (
                    "rate_limited_429_metadata" if rate_limited_429_flag
                    else ("transcripts_disabled_metadata" if transcripts_disabled_flag else "video_metadata")
                )
                return TranscriptResult(
                    video_id=video_id,
                    segments=meta_segments,
                    language="hi" if any(ord(c) > 127 for c in title) else "en",
                    is_simulated=False,
                    is_degraded=True,
                    transcripts_disabled=transcripts_disabled_flag,
                    rate_limited_429=rate_limited_429_flag,
                    caption_block_reason=caption_block_reason,
                    fallback_mode=fb_mode
                )

        # Resilient fallback: return structured simulated transcript with explicit simulation and degradation flags
        sim_mode = (
            "rate_limited_429_simulated" if rate_limited_429_flag
            else ("transcripts_disabled_simulated" if transcripts_disabled_flag else "synthetic_offline_fixture")
        )
        return TranscriptResult(
            video_id=video_id,
            segments=cls.SIMULATED_CORPUS,
            language="en",
            is_simulated=True,
            is_degraded=True,
            transcripts_disabled=transcripts_disabled_flag,
            rate_limited_429=rate_limited_429_flag,
            caption_block_reason=caption_block_reason,
            fallback_mode=sim_mode
        )
