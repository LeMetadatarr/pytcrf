---
name: pytcrf
description: Read unused, cut, debug and regional game content from The Cutting Room Floor with pytcrf, only where the robots.txt of the site permits the caller.
---
# pytcrf

## Rule before each call

The [robots.txt of tcrf.net](https://tcrf.net/robots.txt) refuses a list of AI crawlers and AI agents, and it sets `ai-train=no` and `use=reference`. An agent that the file refuses makes no call of this library that reaches the site, and takes no other route to its pages. It gives the user the address of the page, `https://tcrf.net/<Page_title>`, and stops. The rest of this file is for a caller that the site permits. Read the [limits in the README](README.md#limits-of-the-site).

## Install

`pytcrf` is not on PyPI. Install from a clone, with Python 3.11 or later.

```bash
git clone https://github.com/LeMetadatarr/pytcrf
cd pytcrf
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow .
```

## Core operations

### `get_game(title, *, with_wikitext=False, with_section_text=False, platforms=None, transport=None) -> Optional[GamePage]`

Fetch one game article's section structure. `title` is the TCRF page title (exact match). Returns a `GamePage` or `None` if the page does not exist. Pass `with_section_text=True` to also retrieve the plain text of every section (one extra API call per section).

Returned `GamePage` fields: `title`, `pageid`, `url`, `platforms` (list of strings), `sections` (list of `Section`), `notable_sections` (filtered to cut/unused/debug headings), `wikitext`.

```python
import pytcrf

game = pytcrf.get_game("Sonic the Hedgehog (Genesis)")
print(game.title, game.platforms)
for s in game.notable_sections:
    print(s.line)          # e.g. "Unused Graphics", "Debug Mode"
```

### `get_section_text(title, section_index, *, transport=None) -> str`

Fetch the plain text body of a single section by its MediaWiki index string. Use this to read one section aloud without fetching the whole page.

`section_index` comes from `Section.index` (a string like `"3"`).

```python
import pytcrf

game = pytcrf.get_game("Sonic the Hedgehog (Genesis)")
for s in game.notable_sections:
    text = pytcrf.get_section_text(game.title, s.index)
    print(s.line, "->", text[:200])
```

### `load_sections(page, *, transport=None) -> GamePage`

Attach plain text to every section of an already-fetched `GamePage` in place. Equivalent to calling `get_section_text` for each section. Mutates and returns the page. Use when you need full text for all sections at once.

```python
import pytcrf

game = pytcrf.get_game("Sonic the Hedgehog (Genesis)")
pytcrf.load_sections(game)
for s in game.notable_sections:
    print(s.line, s.text[:120] if s.text else "(no text)")
```

### `iter_games(*, platforms=None, per_platform_limit=None, transport=None) -> Iterator[GamePage]`

Walk the `Category:Games` tree, yielding section-less `GamePage` objects (cheap: titles + platforms, no section text). Pass `platforms=["Genesis"]` to restrict to one platform. Use `per_platform_limit` to sample.

```python
import pytcrf

for g in pytcrf.iter_games(platforms=["Game Boy"], per_platform_limit=5):
    print(g.title, g.platforms)
```

### `iter_category_members(category, *, member_type=None, limit=None, transport=None) -> Iterator[CategoryMember]`

Yield members of any TCRF category, following API pagination automatically. `member_type` is `"page"`, `"subcat"`, or `"file"`. Useful for listing all games in a platform category or exploring the category tree.

Returned `CategoryMember` fields: `title`, `pageid`, `ns`, `is_subcategory`, `url`.

```python
import pytcrf

for m in pytcrf.iter_category_members("Category:NES games", member_type="page", limit=10):
    print(m.title, m.url)
```

### `list_platforms(*, transport=None) -> List[str]`

Return the full list of platform names TCRF organises games by.

```python
import pytcrf

platforms = pytcrf.list_platforms()
print(len(platforms), platforms[:5])
```

### `TCRF` high-level client

Binds all calls to one configured transport with a shared polite delay. Preferred for multi-call sessions to avoid hammering the API.

```python
import pytcrf

client = pytcrf.TCRF()
game = client.get_game("Sonic the Hedgehog (Genesis)")
for s in game.notable_sections:
    text = client.get_section_text(game.title, s.index)
    print(s.line, "->", text[:200])
```

## Access notes

For a permitted caller, pytcrf talks directly to the MediaWiki JSON API at `tcrf.net/api.php`. No API key or account is required. The client automatically adds the self-referencing `Referer` header the site requires and avoids `list=allpages` (a scraper trap) by enumerating the `Category:Games` tree instead. The default delay between requests is 10 seconds.

## Report the results

- Name The Cutting Room Floor as the source and give the page address.
- `notable_sections` holds the headings about unused, cut, debug or regional content. The test is a substring match, so check each heading.
- An empty result can mean an API error and not "no content".
