"""Entry for Phone at 1%: The Funniest Excuse."""

import os

OUTPUT_PATH = "/output/entry.txt"
ENTRY_TEXT = "I'm gasping my final breath, clutching the digital abyss, PLEASE JAM THAT CABLE INTO ME I AM TOO PRETTY TO DIE AS A PAPERWEIGHT\n"


def main() -> None:
    """Write the competition entry text to /output/entry.txt."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
