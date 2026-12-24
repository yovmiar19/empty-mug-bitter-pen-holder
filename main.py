"""Empty Mug, 3 PM: The Refill Text — one text from an empty desk mug."""

import os

TEXT = (
    "3pm. I'm empty, you're blinking in slow motion, and I'm one yawn "
    "from becoming a bitter pen holder. Refill me."
)


def main() -> None:
    # Prefer the grader's /output; fall back to the working directory
    # when /output is not writable (local runs).
    for path in ("/output/entry.txt", "entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(TEXT)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or the working directory")


if __name__ == "__main__":
    main()
