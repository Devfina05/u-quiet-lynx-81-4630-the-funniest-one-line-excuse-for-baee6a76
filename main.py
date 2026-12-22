"""Write one original one-line excuse for wearing pajamas all day.

The joke is assembled from three short beats -- the attempt, the
interrogation, and the retreat -- so the whole entry stays a single
line of at most 200 characters. It is written as UTF-8 text to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (``/output`` in the
grader). No dependencies, no network, and the same output on
every run.
"""

import os
from pathlib import Path

ATTEMPT = "I tried real pants this morning,"
INTERROGATION = "but they immediately asked about my five-year plan,"
RETREAT = "so I changed back into pajamas."


def build_entry() -> str:
    """Join the three beats into the single judged line."""
    return " ".join([ATTEMPT, INTERROGATION, RETREAT])


def main() -> None:
    entry = build_entry()
    assert "\n" not in entry
    assert 1 <= len(entry) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
