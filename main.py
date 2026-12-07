from pathlib import Path

FORECAST_OPENING = (
    "In 2027 the crisis hits when the office vending machine starts accepting crypto"
)
FORECAST_CLOSING = "the intern pays rent in loyalty points."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return " and ".join((FORECAST_OPENING, FORECAST_CLOSING))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
