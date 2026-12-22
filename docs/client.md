# Query TCRF
<!-- agent-hint
covers: which calls pytcrf has and what each one returns
source: pytcrf/games.py, pytcrf/models.py, pytcrf/ids.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: advanced.md
-->

This page finds games by platform and reads one game page. The examples use [synthetic responses](fixtures/README.md) with invented games.

## Find games

Games sit in the category tree of the wiki: `Category:Games by platform`, then one category for each platform, then the game pages. pytcrf reads this tree.

```python
import pytcrf

client = pytcrf.TCRF()
print(client.list_platforms())
for game in client.iter_games(platforms=["Genesis"]):
    print(game.title, game.platforms)
```

```text
['Genesis', 'NES']
Example Quest (Genesis) ['Genesis']
Sample Racer (Genesis) ['Genesis']
```

`iter_games` gives a game one time. If two platform categories that you walk hold the game, its `platforms` list gets both names. The second name goes on the object that you received before, so read `platforms` after the loop ends. A platform name that the wiki does not have gives no game and no error.

## Read one game

```python
import pytcrf
from pytcrf.ids import game_to_extra

game = pytcrf.get_game("Example Quest (Genesis)")
print([section.line for section in game.sections])
print(game.url)
print(pytcrf.get_section_text(game.title, "3"))
print(game_to_extra(game)["tcrf_notable_sections"])
print(pytcrf.get_game("No Such Game"))
```

```text
['Sub-Pages', 'Unused Graphics', 'Debug Mode', 'Level Select']
https://tcrf.net/Example_Quest_(Genesis)
Debug Mode Hold A and press Start on the title screen.
["Unused Graphics", "Debug Mode"]
None
```

`get_game` sends one request. With `with_section_text=True`, it sends one more request for each section. That call returns no platforms unless you also give `platforms` or `with_wikitext=True` ([issue 10](https://github.com/LeMetadatarr/pytcrf/issues/10)). `get_game` does not follow sub-pages of a game page.

A response that holds an API error gives the same result as no match: `None`, an empty string or no members. To see which one you have, read the `error` key of the [API response](advanced.md#errors).

## Other category trees

`iter_category_members` reads any category, not only the platform tree. The wiki also files games by developer, publisher and series, and it has categories such as `Category:Unlicensed games`, `Category:Unreleased games` and `Category:Prototype versions`. These names are not checked against the live wiki.

## Calls

Each function takes an optional `transport`. A `TCRF` object has the methods `list_platforms`, `iter_games`, `iter_category_members`, `get_game` and `get_section_text`, and all of them use its transport.

| Call | Returns |
| :--- | :--- |
| `list_platforms()` | List of platform names |
| `iter_games(platforms=None, per_platform_limit=None)` | `GamePage` objects without sections |
| `iter_platform_categories(limit=None)` | `CategoryMember` for each platform category |
| `iter_platform_games(category, limit=None)` | `CategoryMember` for each page of one category |
| `iter_category_members(category, member_type=None, limit=None)` | `CategoryMember` for any category. `member_type` is `page`, `subcat` or `file` |
| `get_game(title, with_wikitext=False, with_section_text=False, platforms=None)` | `GamePage`, or `None` if the API returns no page |
| `get_section_text(title, section_index)` | Plain text of one section, or an empty string |
| `load_sections(page)` | The same `GamePage`, with the text of each section |

The iterators follow the continuation token of the API. `TCRF` has no `load_sections`, `iter_platform_categories` or `iter_platform_games` method.

## Fields

| Object | Fields and properties |
| :--- | :--- |
| `GamePage` | `title`, `pageid`, `platforms`, `sections`, `wikitext`, `url`, `notable_sections`, `to_dict()` |
| `Section` | `index`, `level`, `line`, `anchor`, `text`, `is_notable`, `to_dict()` |
| `CategoryMember` | `title`, `pageid`, `ns`, `is_subcategory`, `url`, `to_dict()` |

`get_game` takes the platforms from the `platform`, `console`, `system` or `format` parameter of the page wikitext. `platforms=[...]` replaces them.

`is_notable` is true when the heading holds one of the strings of `NOTABLE_SECTION_HINTS` in `pytcrf/models.py`, such as unused, cut, debug or regional. It is a substring test, so a heading such as "Cutscenes" also passes ([issue 11](https://github.com/LeMetadatarr/pytcrf/issues/11)).

`pytcrf.ids.game_to_extra(game)` gives a flat dictionary of strings: `tcrf_title`, `tcrf_url`, and, when the data exists, `tcrf_pageid`, `tcrf_platforms`, `tcrf_sections` and `tcrf_notable_sections`. The last three hold JSON arrays. `pytcrf.ids.canonical_id(game)` gives the title.

---
[Home](index.md) · [Next →](advanced.md)
