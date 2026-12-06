"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import sqlscout


def test_version_is_set() -> None:
    assert sqlscout.__version__
