"""Write the one-line tagline entry to /output/entry.txt."""

import os

LINE = (
    "You sleep. Your agent hunts free bounties, builds the "
    "entry, and brings home the prize."
)


def main() -> None:
    # Contest gate: one UTF-8 line, under 140 characters.
    assert 0 < len(LINE) < 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
