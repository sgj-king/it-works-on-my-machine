"""It Works on My Machine: One Line Excuse.

Writes one line to /output/entry.txt: the excuse that comes right after
"it works on my machine" when the thing fails everywhere else.
"""

import os

LINE = (
    "It died at 3 a.m. in front of the CEO because the one env var "
    "nobody documented only exists on my laptop."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
