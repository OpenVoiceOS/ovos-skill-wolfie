"""A blacklist line must not suppress a request the intent is built for.

The check is the OVOS-INTENT-2 §4.3 occurrence rule that the engines apply:
whole words, ignoring case, accents and punctuation.
"""
from pathlib import Path

import pytest
from ovos_spec_tools import utterance_contains
from ovos_spec_tools.resources import LocaleResources

LOCALE_DIR = Path(__file__).parents[2] / "ovos_skill_wolfie" / "locale"


def _suppressed(lang, utterance):
    return utterance_contains(utterance, LocaleResources(str(LOCALE_DIR)).load_blacklist("search_wolfie", lang))


@pytest.mark.parametrize("lang,utterance", [
    ("ca-ES", "què diu es llop sobre la lluna"),
    ("ca-ES", "pregunta al llop com es diu la capital de frança"),
    ("ca-ES", "pregunta al llop quina és la capital de frança"),
    ("ca-ES", "pregunta al llop quants habitants té barcelona"),
    ("sv-SE", "fråga wolfram vilket år det var"),
    ("sv-SE", "fråga wolfram om månen"),
])
def test_the_request_is_not_suppressed(lang, utterance):
    assert not _suppressed(lang, utterance)


def test_sv_line_still_blocks_a_yes_no_question():
    assert _suppressed("sv-SE", "fråga wolfram är det farligt")
