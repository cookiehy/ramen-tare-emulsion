"""One-line recipe for the perfect bowl of ramen.

The memorable trick is emulsifying the tare with hot noodle water
before the stock goes in, so the broth turns glossy and clings to
the noodles. The line is 184 characters, inside the 200 limit.
"""

import os
from pathlib import Path

LINE = (
    "Whisk white miso, sesame paste and chili oil with hot noodle "
    "water into a glossy tare, pour over chicken-ginger stock, add "
    "ramen cooked 90 seconds, a 6½-minute egg, scallions and corn."
)


def output_path() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / "entry.txt"


def main() -> None:
    output_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
