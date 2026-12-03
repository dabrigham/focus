"""Keep the phone web player (docs/index.html) in sync with focus.profiles."""

import json
import re
from pathlib import Path

import pytest

from focus.profiles import PROFILES

PLAYER = Path(__file__).resolve().parent.parent / "docs" / "index.html"


def _player_profiles() -> dict[str, dict]:
    html = PLAYER.read_text(encoding="utf-8")
    match = re.search(
        r'<script type="application/json" id="profile-data">(.*?)</script>', html, re.S
    )
    assert match, "profile-data block missing from docs/index.html"
    return {p["name"]: p for p in json.loads(match.group(1))}


def test_player_lists_every_profile():
    assert set(_player_profiles()) == set(PROFILES)


@pytest.mark.parametrize("name", sorted(PROFILES))
def test_player_profile_matches_python(name):
    web = _player_profiles()[name]
    py = PROFILES[name]
    assert web["prompt"] == py.prompt
    assert web["modulation_freq"] == py.modulation_freq
    assert web["modulation_depth"] == py.modulation_depth
    assert web["bpm"] == py.bpm
    assert web["density"] == py.density
    assert web["brightness"] == py.brightness
