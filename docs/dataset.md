# Datasets
<!-- agent-hint
covers: how to write game sections to a JSONL file and which fields a row has
source: pytcrf/dataset.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: client.md
-->

This page writes one row for each section of each game page. The example uses [synthetic responses](fixtures/README.md).

## Terms

The [robots.txt of tcrf.net](https://tcrf.net/robots.txt) sets `ai-train=no` and `use=reference`. Do not train a model on these rows. The [limits of the site](../README.md#limits-of-the-site) apply to each copy. Check the content licence on tcrf.net before you publish rows.

## Example

```python
from pytcrf import TCRF, dataset

n = dataset.build_pages_dataset(
    "tcrf_pages.jsonl", platforms=["Genesis"], notable_only=True,
    transport=TCRF().transport)
print(n, "rows")
with open("tcrf_pages.jsonl", encoding="utf-8") as rows:
    print(rows.readline().strip())
```

```text
3 rows
{"game": "Example Quest (Genesis)", "platform": "Genesis", "pageid": 100, "section": "Unused Graphics", "level": 2, "anchor": "Unused_Graphics", "is_notable": true, "text": "Invented text for Unused Graphics.", "url": "https://tcrf.net/Example_Quest_(Genesis)"}
```

## Functions

| Call | Result |
| :--- | :--- |
| `iter_page_rows(platforms=None, per_platform_limit=None, notable_only=False)` | Rows, one at a time |
| `build_pages_dataset(out_path, ...)` | Writes the rows to a file and returns their number |
| `export_jsonl(rows, path)` | Writes any rows to a file and returns their number |
| `page_to_rows(game)` | The rows of one `GamePage` |

`iter_page_rows` and `build_pages_dataset` also take `transport`.

## Fields

| Field | Type | Meaning |
| :--- | :--- | :--- |
| `game` | string | Page title |
| `platform` | string | Platform. The export writes rows for the first platform of a game only ([issue 13](https://github.com/LeMetadatarr/pytcrf/issues/13)). `page_to_rows` writes a set of rows for each platform of the object that you give it |
| `pageid` | integer or null | Page number in the wiki |
| `section` | string | Heading |
| `level` | integer | Heading depth |
| `anchor` | string | Anchor of the heading |
| `is_notable` | boolean | See [Fields](client.md#fields) |
| `text` | string | Plain text of the section |
| `url` | string | Address of the page |

## Cost and resume

The export sends one request for each section of each game, with the delay of the transport between requests. It has no checkpoint: a second run starts again and replaces the file. A full run of the wiki takes a very large number of requests. Select platforms and set `per_platform_limit`.

---
[← Connection and errors](advanced.md) · [Home](index.md)
