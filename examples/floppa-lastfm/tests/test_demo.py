"""Contract checks for the offline Last.fm demo and its formatter."""

import json
import unittest
from wsgiref.util import setup_testing_defaults

from demo import application
from lastfm_response import format_recent_track


class LastFMDemoTests(unittest.TestCase):
    def request(self, scenario):
        env = {}
        setup_testing_defaults(env)
        env["PATH_INFO"] = "/fm/recent"
        env["QUERY_STRING"] = f"scenario={scenario}"
        reply = []

        def start_response(status, headers):
            reply.append((status, dict(headers)))

        data = json.loads(b"".join(application(env, start_response)))
        status, headers = reply[0]
        self.assertEqual(headers["Content-Type"], "application/json; charset=utf-8")
        return int(status.split()[0]), data

    def test_track_response_matches_the_bot_contract(self):
        self.assertEqual(
            self.request("recent"),
            (
                200,
                {
                    "track_name": "Night Drive",
                    "artist": "Demo Artist",
                    "album": "City Lights",
                    "playcount": "12",
                    "now_playing": True,
                    "image_url": "",
                },
            ),
        )

    def test_empty_history(self):
        self.assertEqual(
            self.request("empty"),
            (404, {"error": "No recent track for this demo profile."}),
        )

    def test_upstream_failure(self):
        self.assertEqual(
            self.request("upstream-error"),
            (500, {"error": "Simulated Last.fm failure."}),
        )

    def test_invalid_scenario(self):
        self.assertEqual(self.request("unknown")[0], 400)

    def test_playground_returns_an_html_document(self):
        env = {}
        setup_testing_defaults(env)
        env["PATH_INFO"] = "/"
        reply = []
        page = b"".join(application(env, lambda status, headers: reply.append(status)))
        self.assertEqual(reply[0], "200 OK")
        self.assertIn(b"Run request", page)
        self.assertIn(b"upstream-error", page)

    def test_optional_metadata_keeps_the_current_defaults(self):
        self.assertEqual(
            format_recent_track({"name": "Night Drive", "image": []}, {}),
            {
                "track_name": "Night Drive",
                "artist": None,
                "album": None,
                "playcount": "0",
                "now_playing": False,
                "image_url": "",
            },
        )
