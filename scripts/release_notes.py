"""Print the CHANGELOG.md section for a stable GitHub release."""

import re
import sys
from pathlib import Path


def release_notes(changelog: str, tag: str) -> str:
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", tag):
        raise ValueError(f"Expected a stable vX.Y.Z tag, got {tag!r}")

    matches = []
    for section in re.split(r"^##[ \t]+", changelog, flags=re.MULTILINE)[1:]:
        heading, _, body = section.partition("\n")
        if heading.partition(" — ")[0].strip() == tag[1:]:
            matches.append(body.strip("\n"))
    if len(matches) != 1 or not matches[0].strip():
        raise ValueError(f"Expected one non-empty CHANGELOG.md section for {tag}")
    return matches[0]


if __name__ == "__main__":
    changelog = Path("CHANGELOG.md").read_text(encoding="utf-8")
    print(release_notes(changelog, sys.argv[1]))
