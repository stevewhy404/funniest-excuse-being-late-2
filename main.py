"""Write one excuse for being late to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late — I waved at my neighbour, got trapped in a full "
    "life update, and now I know his cousin's knee surgery went well."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
