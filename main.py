"""Empty Mug, 3 PM: The Refill Text — one text from an empty desk mug."""

import os

TEXT = (
    "3pm. I'm empty, you're blinking in slow motion, and I'm one yawn "
    "from becoming a bitter pen holder. Refill me."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TEXT)


if __name__ == "__main__":
    main()
