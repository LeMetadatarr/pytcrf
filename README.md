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

You are responsible for the terms of [TCRF](https://tcrf.net).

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

The scripts in [examples/](examples/) reach the live site.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Documentation index](docs/index.md) | The reading order |
| [Query TCRF](docs/client.md) | Each call, its result and the fields |
| [Connection and errors](docs/advanced.md) | Request delay, modes, proxy, timeout, errors |
| [Datasets](docs/dataset.md) | The JSONL export and its fields |

## License

The code is Apache-2.0.
