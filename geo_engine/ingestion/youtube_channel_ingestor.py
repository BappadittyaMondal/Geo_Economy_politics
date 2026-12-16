"""
Sanctioned Checkpointed Multi-Channel & Unlisted-Playlist Diff Ingestor (Phase 467).
Enumerates @Handle channel tabs (/videos, /shorts, /streams, /playlists, /podcasts),
diffs playlist-only unlisted/superseded items, manages YouTube Data API v3 quota buckets,
and persists resumable page-token checkpoints in SQLite (`EventStore`).
"""

import json
import os
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Optional

from geo_engine.storage.event_store import EventStore


class CheckpointedYouTubeChannelIngestor:
    """Resumable, quota-governed multi-channel inventory and playlist-diff ingestor."""

    STANDARD_TABS = ("videos", "shorts", "streams", "playlists", "podcasts")
    DEFAULT_DAILY_QUOTA = 10000

    def __init__(
        self,
        event_store: Optional[EventStore] = None,
        api_key: Optional[str] = None,
        daily_quota_limit: int = DEFAULT_DAILY_QUOTA,
    ):
        self.store = event_store or EventStore()
        self.api_key = api_key if api_key is not None else os.environ.get("YOUTUBE_API_KEY", "")
        self.daily_quota_limit = max(1, int(daily_quota_limit))

    @staticmethod
    def normalize_handle(handle: str) -> str:
        clean = (handle or "").strip()
        if not clean:
            raise ValueError("Channel handle must be non-empty.")
        return clean if clean.startswith("@") else f"@{clean}"

    def ingest_channel_inventory(
        self,
        channel_handle: str,
        tab_items: Optional[Dict[str, List[Dict[str, Any]]]] = None,
        playlist_items: Optional[List[Dict[str, Any]]] = None,
        channel_id: str = "",
        next_page_token: Optional[str] = None,
        quota_units_spent: int = 1,
    ) -> Dict[str, Any]:
        """Diffs enumerated channel tabs against playlist items and checkpoints state in SQLite."""
        handle = self.normalize_handle(channel_handle)
        existing = self.store.get_channel_checkpoint(handle) or {}
        prev_quota = int(existing.get("quota_used", 0))
        prev_indexed = int(existing.get("items_indexed", 0))

        projected_quota = prev_quota + max(0, int(quota_units_spent))
        if projected_quota > self.daily_quota_limit:
            self.store.upsert_channel_checkpoint(
                channel_handle=handle,
                channel_id=channel_id or existing.get("channel_id", ""),
                next_page_token=next_page_token or existing.get("next_page_token"),
                tabs_scanned=existing.get("tabs_scanned", []),
                playlist_only_count=int(existing.get("playlist_only_count", 0)),
                items_indexed=prev_indexed,
                quota_used=prev_quota,
                status="QUOTA_PAUSED",
            )
            return {
                "channel_handle": handle,
                "status": "QUOTA_PAUSED",
                "resumed_from_token": existing.get("next_page_token"),
                "quota_used": prev_quota,
                "daily_quota_limit": self.daily_quota_limit,
                "tab_total": prev_indexed,
                "unlisted_playlist_drift_count": int(existing.get("playlist_only_count", 0)),
                "unlisted_drift_ids": [],
                "ab_title_rebrands": [],
            }

        tab_map = tab_items or {}
        tabs_scanned = [t for t in self.STANDARD_TABS if t in tab_map] or list(tab_map.keys())
        public_by_id: Dict[str, str] = {}
        for tab_name in tabs_scanned:
            for item in tab_map.get(tab_name, []):
                vid = str(item.get("video_id") or "").strip()
                if vid:
                    public_by_id[vid] = str(item.get("title") or "")

        playlist_by_id: Dict[str, str] = {}
        for item in (playlist_items or []):
            vid = str(item.get("video_id") or "").strip()
            if vid:
                playlist_by_id[vid] = str(item.get("title") or "")

        unlisted_ids = sorted(vid for vid in playlist_by_id if vid not in public_by_id)
        ab_rebrands = []
        for vid, pl_title in playlist_by_id.items():
            if vid in public_by_id and pl_title and public_by_id[vid] and pl_title.strip() != public_by_id[vid].strip():
                ab_rebrands.append({
                    "video_id": vid,
                    "playlist_title": pl_title.strip(),
                    "public_title": public_by_id[vid].strip(),
                })

        total_items = max(len(public_by_id), prev_indexed) if prev_indexed and not public_by_id else len(public_by_id)
        drift_ratio = round(len(unlisted_ids) / max(1, len(public_by_id)), 4)
        status = "CHECKPOINTED_PAGINATION" if next_page_token else "INGESTION_COMPLETE"

        self.store.upsert_channel_checkpoint(
            channel_handle=handle,
            channel_id=channel_id or existing.get("channel_id", ""),
            next_page_token=next_page_token,
            tabs_scanned=tabs_scanned,
            playlist_only_count=len(unlisted_ids),
            items_indexed=total_items,
            quota_used=projected_quota,
            status=status,
        )

        return {
            "channel_handle": handle,
            "channel_id": channel_id or existing.get("channel_id", ""),
            "status": status,
            "tabs_scanned": tabs_scanned,
            "tab_total": len(public_by_id),
            "playlist_total": len(playlist_by_id),
            "unlisted_playlist_drift_count": len(unlisted_ids),
            "unlisted_drift_ratio": drift_ratio,
            "unlisted_drift_ids": unlisted_ids,
            "ab_title_rebrands": ab_rebrands,
            "next_page_token": next_page_token,
            "quota_used": projected_quota,
            "daily_quota_limit": self.daily_quota_limit,
        }

    def fetch_via_atom_rss(
        self,
        channel_id: str,
        timeout: float = 10.0,
    ) -> Dict[str, Any]:
        """Key-free YouTube channel Atom RSS harvester (latest 15 public uploads, zero API quota cost)."""
        clean_id = (channel_id or "").strip()
        if not clean_id:
            return {"channel_id": clean_id, "status": "INVALID_CHANNEL_ID", "items": []}
        url = f"https://www.youtube.com/feeds/videos.xml?channel_id={urllib.parse.quote(clean_id)}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "GeoEngine-YouTubeRSS/1.0"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                xml_bytes = resp.read()
            return self.parse_atom_rss_payload(clean_id, xml_bytes)
        except Exception as exc:
            return {"channel_id": clean_id, "status": "OFFLINE_OR_RSS_ERROR", "error": str(exc), "items": []}

    def parse_atom_rss_payload(self, channel_id: str, xml_bytes: bytes) -> Dict[str, Any]:
        """Parses YouTube Atom XML feed entries deterministically and updates SQLite checkpoint."""
        ns = {
            "atom": "http://www.w3.org/2005/Atom",
            "yt": "http://www.youtube.com/xml/schemas/2015",
        }
        root = ET.fromstring(xml_bytes)
        entries: List[Dict[str, Any]] = []
        author_title = root.findtext("atom:title", default="", namespaces=ns)
        for entry in root.findall("atom:entry", ns):
            vid = entry.findtext("yt:videoId", default="", namespaces=ns).strip()
            title = entry.findtext("atom:title", default="", namespaces=ns).strip()
            published = entry.findtext("atom:published", default="", namespaces=ns).strip()
            if vid:
                entries.append({"video_id": vid, "title": title, "published": published})

        handle = self.normalize_handle(author_title or channel_id)
        self.store.upsert_channel_checkpoint(
            channel_handle=handle,
            channel_id=channel_id,
            next_page_token=None,
            tabs_scanned=["rss_uploads"],
            playlist_only_count=0,
            items_indexed=len(entries),
            quota_used=0,
            status="RSS_SYNC_COMPLETE",
        )
        return {
            "channel_handle": handle,
            "channel_id": channel_id,
            "status": "RSS_SYNC_COMPLETE",
            "items": entries,
        }

    def fetch_via_youtube_api_v3(
        self,
        channel_handle: str,
        max_results: int = 25,
        include_uploads: bool = True,
    ) -> Dict[str, Any]:
        """Queries official YouTube Data API v3 (`YOUTUBE_API_KEY`) using saved checkpoint cursor; degrades cleanly if offline/unconfigured."""
        handle = self.normalize_handle(channel_handle)
        existing = self.store.get_channel_checkpoint(handle) or {}
        if not self.api_key:
            return {
                "channel_handle": handle,
                "status": "API_KEY_UNCONFIGURED_DEGRADED",
                "next_page_token": existing.get("next_page_token"),
                "items": [],
            }

        params = {
            "part": "snippet,contentDetails",
            "forHandle": handle,
            "key": self.api_key,
        }
        url = "https://www.googleapis.com/youtube/v3/channels?" + urllib.parse.urlencode(params)
        try:
            with urllib.request.urlopen(url, timeout=10) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            return {
                "channel_handle": handle,
                "status": "OFFLINE_OR_API_ERROR",
                "error": str(exc),
                "next_page_token": existing.get("next_page_token"),
                "items": [],
            }

        items = payload.get("items", [])
        if not items:
            return {
                "channel_handle": handle,
                "status": "CHANNEL_NOT_FOUND",
                "items": [],
            }
        chan_id = items[0].get("id", "")
        uploads_pl = (
            items[0].get("contentDetails", {})
            .get("relatedPlaylists", {})
            .get("uploads", "")
        )
        if include_uploads and uploads_pl:
            pl_params = {
                "part": "snippet",
                "playlistId": uploads_pl,
                "maxResults": max(1, min(50, int(max_results))),
                "key": self.api_key,
            }
            endpoint = "https://www.googleapis.com/youtube/v3/playlistItems?"
        else:
            pl_params = {
                "part": "snippet",
                "channelId": chan_id,
                "maxResults": max(1, min(50, int(max_results))),
                "key": self.api_key,
            }
            endpoint = "https://www.googleapis.com/youtube/v3/playlists?"
        if existing.get("next_page_token"):
            pl_params["pageToken"] = existing["next_page_token"]
        pl_url = endpoint + urllib.parse.urlencode(pl_params)
        try:
            with urllib.request.urlopen(pl_url, timeout=10) as pl_resp:
                pl_payload = json.loads(pl_resp.read().decode("utf-8"))
        except Exception as exc:
            return {
                "channel_handle": handle,
                "channel_id": chan_id,
                "status": "PLAYLIST_FETCH_DEGRADED",
                "error": str(exc),
                "next_page_token": existing.get("next_page_token"),
                "items": [],
            }

        playlist_entries = [
            {
                "video_id": (
                    ((it.get("snippet") or {}).get("resourceId") or {}).get("videoId")
                    or it.get("id", "")
                ),
                "title": (it.get("snippet") or {}).get("title", ""),
            }
            for it in pl_payload.get("items", [])
        ]
        next_tok = pl_payload.get("nextPageToken")
        self.store.upsert_channel_checkpoint(
            channel_handle=handle,
            channel_id=chan_id,
            next_page_token=next_tok,
            tabs_scanned=["uploads" if (include_uploads and uploads_pl) else "playlists"],
            playlist_only_count=0,
            items_indexed=len(playlist_entries),
            quota_used=int(existing.get("quota_used", 0)) + 2,
            status="CHECKPOINTED_PAGINATION" if next_tok else "API_SYNC_COMPLETE",
        )
        return {
            "channel_handle": handle,
            "channel_id": chan_id,
            "status": "CHECKPOINTED_PAGINATION" if next_tok else "API_SYNC_COMPLETE",
            "next_page_token": next_tok,
            "items": playlist_entries,
        }
