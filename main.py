"""Write one excuse for a monthly cron job that fired every minute."""

import os

EXCUSE = (
    "Sorry — my cron heard 'monthly' as 'never leave you on read,' "
    "so it checked in every minute: 43,200 texts from an ex with your location on."
)

assert 1 <= len(EXCUSE) <= 140


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
