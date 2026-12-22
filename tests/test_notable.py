"""``Section.is_notable`` matches words of a heading, not parts of words."""
import pytest

from pytcrf.models import Section


def _notable(line):
    return Section("1", 2, line, "").is_notable


@pytest.mark.parametrize("line", ["Cutscenes", "Latest version", "Executable", "Nearly Finished Stages",
                                  "Alphabet", "Contest Winners"])
def test_a_hint_inside_a_word_is_not_notable(line):
    assert not _notable(line)


@pytest.mark.parametrize("line", [
    "Unused Graphics", "Cut Content", "Cuts", "Debug Mode", "Debugging Features", "Regional Differences",
    "Revisional Differences", "Revisions", "Prototype Differences", "Prototypes", "Betas", "Leftovers",
    "Hidden Message", "Removed Levels", "Development Text", "Developmental Leftover", "Early Design",
    "Placeholder", "Placeholders", "Test Levels", "Testing Menu", "Oddities", "Oddity",
    "Anti-Piracy", "Easter Eggs", "Easter Egg", "(Unused) Sounds",
    "Crash Debugger", "Debuggers", "Debugged", "Testers", "Tested", "Test01", "Beta2", "debug_menu", "DebugMenu",
    "UnusedSounds", "Playtest Build", "Playtesting", "Cutting Room", "UNUSED MUSIC", "Revision_1", "unused-content"])
def test_a_heading_with_a_hint_word_is_notable(line):
    assert _notable(line)
