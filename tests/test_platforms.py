"""The platforms of a page, on synthetic API answers."""
from pytcrf import dataset
from pytcrf.games import get_game

SECTION = {"index": "1", "level": "2", "line": "Unused Graphics", "anchor": "Unused_Graphics"}


def _member(title, pageid, ns=0):
    return {"title": title, "pageid": pageid, "ns": ns}


class Wiki:
    """Two platform categories that both hold the game ``Chaotix``."""

    categories = {
        "Category:Games by platform": [_member("Category:Genesis games", 10, 14),
                                       _member("Category:32X games", 11, 14)],
        "Category:Genesis games": [_member("Chaotix", 100), _member("Ristar", 101)],
        "Category:32X games": [_member("Chaotix", 100)],
    }

    def api(self, params):
        if params["action"] == "query":
            return {"query": {"categorymembers": self.categories[params["cmtitle"]]}}
        if params["prop"] == "text":
            return {"parse": {"text": {"*": "<p>a lost sprite</p>"}}}
        parse = {"title": params["page"], "pageid": 100, "sections": [SECTION]}
        if "wikitext" in params["prop"]:  # the API sends only what was asked for
            parse["wikitext"] = {"*": "{{Game\n|system= Genesis\n}}"}
        return {"parse": parse}


def test_section_text_does_not_drop_the_platforms():
    page = get_game("Chaotix", with_section_text=True, transport=Wiki())
    assert page.platforms == ["Genesis"]
    assert page.sections[0].text == "a lost sprite"


def test_the_export_has_rows_for_each_platform_of_a_game():
    rows = list(dataset.iter_page_rows(transport=Wiki()))
    assert [(r["game"], r["platform"], r["anchor"]) for r in rows] == [
        ("Chaotix", "Genesis", "Unused_Graphics"),
        ("Chaotix", "32X", "Unused_Graphics"),
        ("Ristar", "Genesis", "Unused_Graphics"),
    ]
