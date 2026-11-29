"""Run an offline example of Floppa's Last.fm response flow."""

from __future__ import annotations

from http import HTTPStatus
import json
from pathlib import Path
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

from lastfm_response import format_recent_track


DEMO_DIR = Path(__file__).resolve().parent
TRACK = {
    "name": "Night Drive",
    "artist": {"#text": "Demo Artist"},
    "album": {"#text": "City Lights"},
    "@attr": {"nowplaying": "true"},
}
PLAY_COUNT = {"userplaycount": "12"}


def application(environ, start_response):
    path = environ["PATH_INFO"]
    if environ["REQUEST_METHOD"] != "GET":
        status, payload = 405, {"error": "Use GET for this demo."}
    elif path == "/":
        page = (DEMO_DIR / "index.html").read_bytes()
        start_response("200 OK", [("Content-Type", "text/html; charset=utf-8")])
        return [page]
    elif path != "/fm/recent":
        status, payload = 404, {"error": "Unknown route."}
    else:
        scenario = parse_qs(environ["QUERY_STRING"]).get("scenario", ["recent"])[0]
        if scenario == "recent":
            status, payload = 200, format_recent_track(TRACK, PLAY_COUNT)
        elif scenario == "empty":
            status, payload = 404, {"error": "No recent track for this demo profile."}
        elif scenario == "upstream-error":
            status, payload = 500, {"error": "Simulated Last.fm failure."}
        else:
            status, payload = 400, {"error": "Unknown demo scenario."}

    headers = [("Content-Type", "application/json; charset=utf-8")]
    if status == 405:
        headers.append(("Allow", "GET"))
    start_response(f"{status} {HTTPStatus(status).phrase}", headers)
    return [json.dumps(payload, indent=2).encode("utf-8") + b"\n"]


if __name__ == "__main__":
    with make_server("127.0.0.1", 8000, application) as server:
        print("Open http://127.0.0.1:8000 to try the demo.", flush=True)
        server.serve_forever()
