"""It Works on My Machine: One Line Excuse.

Writes one line to /output/entry.txt. The joke is built from three
concrete details, not a generic bug gag: the specific culprit is the one
env var nobody documented, the failure happens at 3 a.m., and the person
watching it die is the CEO — so the line is the excuse spoken right after
"it works on my machine" when the deploy is dead everywhere else.
"""

import os

# The excuse itself: one sentence, specific culprit, exact hour, exact audience.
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
