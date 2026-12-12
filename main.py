"""One Line: The Moon's Review of Earth.

Writes the Moon's one-line review of Earth to /output/entry.txt.
"""

import os

LINE = (
    "★★☆☆☆ — Beautiful oceans, clever locals, but they keep heating "
    "the room and arguing in the lobby; won't rebook until management changes."
)


def main() -> None:
    """Write the review line to /output/entry.txt, creating /output if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
