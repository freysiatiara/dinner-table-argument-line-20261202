"""The Dinner Table Argument Line.

Writes a single sentence stating a real unpopular food opinion to
/entry.txt (or the path in the ENTRY_OUTPUT environment variable).
Standard library only.
"""

import os

SENTENCE = (
    "Soup is just a drink that takes too long and asks for a spoon "
    "to feel important."
)


def main():
    if not SENTENCE or not SENTENCE.strip():
        raise ValueError("sentence must be non-empty")
    if len(SENTENCE) > 180:
        raise ValueError("sentence must be at most 180 characters")
    output_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
