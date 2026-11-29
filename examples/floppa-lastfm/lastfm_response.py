"""Shape sample Last.fm data into the bot API's response format."""

from __future__ import annotations

from typing import Any, Mapping


def format_recent_track(
    track: Mapping[str, Any], track_info: Mapping[str, Any]
) -> dict[str, Any]:
    images = track.get("image") or [{}]
    return {
        "track_name": track.get("name"),
        "artist": track.get("artist", {}).get("#text"),
        "album": track.get("album", {}).get("#text"),
        "playcount": track_info.get("userplaycount", "0"),
        "now_playing": track.get("@attr", {}).get("nowplaying", "false") == "true",
        "image_url": images[-1].get("#text", ""),
    }
