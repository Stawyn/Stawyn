![Last.fm · Offline Python demo for Floppa API](demo.svg)

Try the music lookup behind [Floppa API](https://github.com/Stawyn/Floppa-API) with sample data. The demo uses only the Python standard library, runs on your machine and never contacts WhatsApp or Last.fm.

## Run it locally

With **Python 3.10+** installed, run these commands from the root of the [Stawyn repository](https://github.com/Stawyn/Stawyn).

```sh
cd examples/floppa-lastfm
python demo.py
```

Open [127.0.0.1:8000](http://127.0.0.1:8000) and select a scenario. The page displays the HTTP status alongside the JSON response.

| Scenario | Query | Expected result |
| :--- | :--- | :--- |
| Track found | `?scenario=recent` | **200** · Current track and play count |
| No listening history | `?scenario=empty` | **404** · No recent track |
| Last.fm unavailable | `?scenario=upstream-error` | **500** · Simulated service failure |

## Inspect a response

From a second terminal, request the sample track.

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

[`demo.py`](demo.py) serves the local page and the sample responses. [`lastfm_response.py`](lastfm_response.py) converts the track metadata into the fields the bot expects.

## Run the six checks

From this directory, run the [test suite](tests/test_demo.py).

```sh
python -m unittest discover -s tests -v
```

The tests cover the three scenarios, invalid input, missing metadata and the HTML page.

<details>
<summary><strong>Em português</strong></summary>

A demonstração simula uma consulta ao Last.fm com dados fictícios e dispensa credenciais. Na pasta do exemplo, execute `python demo.py` e abra o endereço local indicado acima. A página permite comparar o retorno de uma consulta bem-sucedida, um histórico vazio e uma falha simulada do serviço.

</details>

---

[← Back to the portfolio](https://github.com/Stawyn) · [LinkedIn](https://www.linkedin.com/in/joaovictorbrandini/)
