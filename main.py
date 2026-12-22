"""Empty Mug, 3 PM: one text from a desk mug begging for a refill.

Writes the mug's text message to /output/entry.txt (UTF-8, at most
160 characters), as the bounty gate requires. Pure standard library.
"""

import os

TEXT = (
    "Maya, it's 3:00, empty since 9:04, and I've handed my resignation "
    "to the coaster. Refill me, or HR hears about it. HR is the kettle."
)


def output_path():
    """The grader reads /output/entry.txt; fall back to a local folder
    only when /output cannot be created (e.g. a plain dev machine)."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def validate(text):
    """Mirror the sealed gate locally so a bad edit fails loudly here
    instead of scoring Valid 0 on the server: UTF-8 text of 1 to 160
    characters, not only white space."""
    if not text.strip():
        raise ValueError("entry text must not be empty or only white space")
    if len(text) > 160:
        raise ValueError(f"entry text is {len(text)} characters, over the 160 cap")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    text = validate(TEXT)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
