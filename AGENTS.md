# pytcrf

Python client for The Cutting Room Floor (`tcrf.net`), a MediaWiki about unused game content.

## Map

| Path | Holds |
| :--- | :--- |
| `pytcrf/games.py` | Calls, category walk, `TCRF` client |
| `pytcrf/transport.py` | `Transport`, request delay, `Referer` header, trap check |
| `pytcrf/models.py` | `GamePage`, `Section`, `CategoryMember` |
| `pytcrf/_parse.py`, `pytcrf/_clean.py` | Section HTML and wikitext to text and platforms |
| `pytcrf/ids.py` | Flat dictionary of identifiers |
| `pytcrf/dataset.py` | Section rows and JSONL export |
| `tests/` | Offline tests, and `test_live.py` for the live site |
| `examples/` | Scripts that reach the live site |
| `docs/fixtures/` | Synthetic responses for the examples of the docs |

## Commands

```bash
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow -e ".[test]"
pytest tests/ -q -m "not live"
git clone https://github.com/LeMetadatarr/.github ../.github  # once
python ../.github/scripts/check_examples.py
```

CI checks the examples with `.github/workflows/docs.yml`, which calls the checker of [LeMetadatarr/.github](https://github.com/LeMetadatarr/.github).

## Rules

- Tests and docs checks send no request to tcrf.net.
- Keep the `Referer` header on each API call.
- Do not use `list=allpages`. The site answers it with a scraper trap.
- `Category:Games` holds categories only. Get games through `Category:Games by platform`.
- Send HTTP through `unblock_requests`.
- tcrf.net refuses AI agents in `robots.txt` and reserves AI training. Do not send requests to it from an agent, and do not add training use.
- A change of a row field or a model field changes the tables in `docs/`.
- Never edit `pytcrf/version.py` or `CHANGELOG.md`. The release workflows write them.
