# Connection and errors
<!-- agent-hint
covers: the request delay, the transport modes, proxy and timeout, and the errors
source: pytcrf/transport.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: dataset.md
-->

This page sets how pytcrf reaches `https://tcrf.net/api.php` and shows the errors. The examples use [synthetic responses](fixtures/README.md).

## Example

```python
from pytcrf import TCRF, ScraperBlocked

client = TCRF()
client.transport.session.headers["User-Agent"] = "my-app/1.0"
try:
    client.get_game("Blocked Example")
except ScraperBlocked:
    print("the site sent its scraper trap")
```

```text
the site sent its scraper trap
```

## Request delay

`delay` is the minimum time in seconds between two API calls of one transport. The default is 10. `TCRF(delay=...)` and `Transport(delay=...)` set it. The module functions share one transport with the default.

## What the client sends

Each call sends a `Referer` header equal to the request URL. The API can answer a request without it with HTTP 403. The client asks for categories with `list=categorymembers`, because the module `list=allpages` answers with the text "invalid response for scrapers".

## Modes

HTTP goes through `unblock_requests.CloudflareSession`. That library can pass bot checks of a site. Check that the site permits your use before you select such a mode.

| Mode | Behaviour |
| :--- | :--- |
| `curl_cffi` (default) | Imitates the TLS of a browser when the `stealth` extra is installed. Without the extra, it uses plain `requests` |
| `requests` | Plain `requests` |
| `wayback` | Reads the latest copy in the Internet Archive |
| `flaresolverr` | Sends the request through a FlareSolverr server, which runs a browser |

```python
from pytcrf import TCRF, Transport

archive = TCRF(wayback=True)
plain = Transport(mode="requests", delay=10)
```

An argument wins over an environment variable.

| Variable | Meaning |
| :--- | :--- |
| `PYTCRF_TRANSPORT` | The mode |
| `PYTCRF_FLARESOLVERR_URL` | FlareSolverr address. It selects that mode |
| `PYTCRF_FLARESOLVERR_TIMEOUT` | Time limit of the solver in milliseconds |
| `PYTCRF_WAYBACK_FALLBACK` | `1` reads the Internet Archive when a live request raises an error or the site blocks it |

The install of the `stealth` extra, from the clone:

```bash
uv pip install --prerelease=allow ".[stealth]"
```

## Proxy and timeout

`transport.session` is a `requests.Session`. Set a proxy with `transport.session.proxies.update({"https": "http://127.0.0.1:3128"})`. Each API call has a time limit of 60 seconds, and pytcrf has no option to change it.

## Errors

| Error | Cause |
| :--- | :--- |
| `pytcrf.ScraperBlocked` | The response starts with the scraper trap text |
| `requests.HTTPError` | HTTP status 400 or higher |
| `RuntimeError` | The server sent a challenge page or a block page, or `wayback` mode found no copy. `ScraperBlocked` is a subclass |
| `requests.ConnectionError`, `requests.Timeout` | Network failure in `requests` mode |
| `ValueError` | `mode` is not one of the four modes, or the response is not JSON |

The API reports some errors with HTTP status 200, in an `error` key. `get_game`, `get_section_text` and the category calls do not raise for them. Read the key to tell an error from no match:

```python
from pytcrf import TCRF

reply = TCRF().transport.api({"action": "parse", "page": "No Such Game", "prop": "sections|wikitext"})
print(reply["error"]["code"])
```

```text
missingtitle
```

pytcrf does not retry. In `curl_cffi` mode with the `stealth` extra, a network failure raises an exception of `curl_cffi`.

---
[← Query TCRF](client.md) · [Home](index.md) · [Next →](dataset.md)
