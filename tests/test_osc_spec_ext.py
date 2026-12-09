"""The ranges in the argument tables of the API reference (docs/_ext/osc_spec.py) follow the boards of the entry."""

import os
import sys

import pytest

pytest.importorskip("sphinx")
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "docs", "_ext"))
from osc_spec import OscSpec  # noqa: E402

RANGE = {"STEP400": [1, 4], "STEP800": [1, 8]}
SPEC = OscSpec({"boards": {"STEP400": {}, "STEP800": {}}})


def test_both_boards_keep_both_ranges():
    assert SPEC.show(RANGE, SPEC.range_text) == "STEP400: 1 to 4, STEP800: 1 to 8"
    assert SPEC.show(RANGE, SPEC.range_text, SPEC.boards_of({})) == "STEP400: 1 to 4, STEP800: 1 to 8"


def test_one_board_shows_only_its_range_without_name():
    boards = SPEC.boards_of({"boards": ["STEP400"]})
    assert boards == ["STEP400"]
    assert SPEC.show(RANGE, SPEC.range_text, boards) == "1 to 4"


def test_plain_value_is_unchanged():
    assert SPEC.show([0, 31], SPEC.range_text, ["STEP400"]) == "0 to 31"
