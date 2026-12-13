"""Entry for the make.fun one-line-to-your-boss bounty.

Angle: the unsendable line works best when it sounds like something
an employee has genuinely rehearsed, so it is anchored in a concrete
workplace artefact rather than a general complaint about management.
The filename final_v7_REAL becoming final_v7_REAL_v2 at 11:48 p.m.
carries the whole history of false finality, late nights, and a
boss who calls that chaos "version control" with a straight face.

The second half turns the grievance sideways instead of shouting it.
Naming houseplants after the boss's deadlines, because they also die
quietly, admits the speaker's own coping ritual and lands the label
beat: deadlines here are not met, they are mourned.  Specific file,
specific clock, and a quiet domestic metaphor keep the line bitter
without making it a rant nobody would actually type.
"""

import os
import sys
from pathlib import Path

ENTRY = "You renamed final_v7_REAL to final_v7_REAL_v2 at 11:48 p.m. and called it 'version control'; I have started naming my houseplants after your deadlines because they also die quietly."
EXPECTED_CHARS = 181

MAX_CHARS = 200
OUTPUT_NAME = "entry.txt"


def validate_entry(text: str) -> str:
    """Return the entry unchanged after checking the brief's limits."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned, "entry must stay on one line"
    assert len(cleaned) <= MAX_CHARS, (
        f"entry is {len(cleaned)} chars, over the {MAX_CHARS} limit"
    )
    assert len(cleaned) == EXPECTED_CHARS, "entry text drifted from final"
    assert "final_v7_REAL_v2" in cleaned, "filename anchor must stay"
    return cleaned


def output_path() -> Path:
    """Resolve where the platform expects the entry file."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / OUTPUT_NAME


def write_entry(text: str, destination: Path) -> Path:
    """Write the validated entry, creating the output folder first."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    return destination


def main() -> int:
    entry = validate_entry(ENTRY)
    destination = write_entry(entry, output_path())
    print(f"wrote {len(entry)} chars to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
