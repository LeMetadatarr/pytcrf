# pytcrf
<!-- agent-hint
covers: what pytcrf is, how to install it and one first request
source: pytcrf/games.py, pytcrf/transport.py, pyproject.toml
generated: no
verify: python ../.github/scripts/check_examples.py
see: docs/index.md
-->

pytcrf is a Python client for [The Cutting Room Floor](https://tcrf.net) (TCRF), a wiki about unused content in video games. It lists platforms and games, reads the sections of a game page, and writes the section text to a JSONL file. The client needs no API key.

pytcrf has no search call, and it downloads no images or other media files.

## Limits of the site

The [robots.txt of tcrf.net](https://tcrf.net/robots.txt) states:

- "As a condition of accessing this website, you agree to abide by the following content signals"
- "`Content-Signal: search=yes,ai-train=no,use=reference`"
- "ANY RESTRICTIONS EXPRESSED VIA CONTENT SIGNALS ARE EXPRESS RESERVATIONS OF RIGHTS UNDER ARTICLE 4 OF THE EUROPEAN UNION DIRECTIVE 2019/790"

The content of TCRF may be under a CC BY-SA licence, which asks for credit and for the same licence on copies. These docs did not verify this. Do not use TCRF text to train or fine-tune a model. The same file refuses a list of AI crawlers and AI agents. Read it before you connect an agent to this client.

The site can answer a program with HTTP 403 and a Cloudflare challenge page. The pages about copyright and terms of the site answered in this way, so these docs do not quote them. Read the licence of the content on tcrf.net in a browser before you copy, store or share text.

## Install

You need Python 3.11 or later. Install from a clone, because `pytcrf` is not on PyPI.

```bash
git clone https://github.com/LeMetadatarr/pytcrf
cd pytcrf
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow .
```

## Quickstart

This example reads one game page. The output comes from a [synthetic response](docs/fixtures/README.md), so the game is invented.

```python
import pytcrf

game = pytcrf.get_game("Example Quest (Genesis)")
print(game.title, game.platforms)
for section in game.notable_sections:
    print(section.level, section.line)
```

```text
Example Quest (Genesis) ['Genesis']
2 Unused Graphics
2 Debug Mode
```

For a real game, give the exact title of its TCRF page.

## Related

[pyromhacking](https://github.com/LeMetadatarr/pyromhacking) is a client for romhacking data. TCRF tells what a game holds or lost, and romhacking data tells what people changed. The page title (`tcrf_title`) is the identifier of a game here.

The scripts in [examples/](examples/) reach the live site. Run them only when the limits above permit it.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Documentation index](docs/index.md) | The reading order |
| [Query TCRF](docs/client.md) | Each call, its result and the fields |
| [Connection and errors](docs/advanced.md) | Request delay, modes, proxy, timeout, errors |
| [Datasets](docs/dataset.md) | The JSONL export and its fields |

## License

The code is Apache-2.0. The licence does not cover the content of TCRF.
