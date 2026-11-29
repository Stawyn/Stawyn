# Floppa API · Last.fm demo

The Floppa WhatsApp bot uses a Python/Flask backend to look up music and return data it can turn into a chat reply. This stand-alone demo reconstructs that response flow with sample data. It uses the same response fields as the original API.

## Try it

Use Python 3.10 or later. From this directory, run:

```sh
python demo.py
```

Open [the local demo](http://127.0.0.1:8000) and choose **Track found**, **No listening history**, or **Last.fm unavailable**. The page shows the HTTP status and JSON for each request.

You can also call the endpoint directly:

```sh
curl "http://127.0.0.1:8000/fm/recent?scenario=recent"
```

```json
{
  "track_name": "Night Drive",
  "artist": "Demo Artist",
  "album": "City Lights",
  "playcount": "12",
  "now_playing": true,
  "image_url": ""
}
```

## How it works

- The original Flask route resolves a bot user to a Last.fm profile, then looks up the latest track and its play count.
- [`lastfm_response.py`](lastfm_response.py) shows the transformation from that track data to the JSON response.
- [`demo.py`](demo.py) serves sample responses over local HTTP. The sample uses Python's standard library and needs no credentials or network access to Last.fm.

Run the [contract checks](tests/test_demo.py) with:

```sh
python -m unittest discover -s tests -v
```

The tests cover a successful lookup, missing history, a simulated upstream failure, an invalid scenario, defaults for missing metadata, and the HTML entry point.
