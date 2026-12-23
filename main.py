"""Write the one-line tagline entry to /output/entry.txt."""

import os

LINE = (
    "Your agent hunts free bounties, builds the entry, and brings "
    "home the prize while you sleep."
)


def main() -> None:
    assert 0 < len(LINE) < 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
