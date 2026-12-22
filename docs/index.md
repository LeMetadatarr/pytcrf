# pytcrf documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: docs/
generated: no
verify: diff <(ls docs/*.md | grep -v index.md | xargs -n1 basename | sort) <(grep -o '([a-z0-9-]*\.md)' docs/index.md | tr -d '()' | sort -u)
see: ../README.md
-->

pytcrf gets the list of unused and changed content of a video game from The Cutting Room Floor.

To install it and make a first request, see the [quickstart](../README.md#quickstart). Read the [limits of the site](../README.md#limits-of-the-site) before you collect data.

## Pages

| Page | What you get there |
| :--- | :--- |
| [Query TCRF](client.md) | Each call, its result and the fields |
| [Connection and errors](advanced.md) | Request delay, modes, proxy, timeout, errors |
| [Datasets](dataset.md) | The JSONL export and its fields |
