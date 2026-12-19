"""Release descriptions come from one version in CHANGELOG.md."""

import pytest

from scripts.release_notes import release_notes

pytestmark = pytest.mark.unit


def test_release_notes_preserve_markdown_and_match_exact_version():
    body = "Summary\n\n### Changes\n\n- First\n- Second"
    changelog = f"## 1.0.10\nLater\n\n## 1.0.1 — 2026-10-01\n\n{body}\n\n## 1.0.0\nEarlier"
    assert release_notes(changelog, "v1.0.1") == body


@pytest.mark.parametrize("text", ["## 1.0.10\nOther", "## 1.0.1\n \n", "## 1.0.1\nA\n## 1.0.1\nB"])
def test_release_notes_reject_missing_empty_or_duplicate_sections(text):
    with pytest.raises(ValueError, match="CHANGELOG.md"):
        release_notes(text, "v1.0.1")
