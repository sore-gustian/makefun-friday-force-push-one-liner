"""Friday Force-Push Excuses.

Frame the crime as storytelling: the weekend gets its plot twist
and Monday gets a villain origin story.
"""

import os

LINE = (
    "I force-pushed on Friday because the weekend deserved a plot twist "
    "and Monday needed a villain origin story."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
