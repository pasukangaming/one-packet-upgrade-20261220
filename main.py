#!/usr/bin/env python3
"""Write the single-sentence entry for One Packet, One Genius Upgrade."""

from pathlib import Path

SENTENCE = (
    "Temper a golden egg yolk with hot noodle broth, whisk it back in off "
    "the heat, and watch the packet turn silky, rich, and glossy, clinging "
    "like carbonara to every slurp."
)

MAX_CHARACTERS = 180
OUTPUT_PATH = Path("/output/entry.txt")


def validate(sentence: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the gate."""
    if not sentence.strip():
        raise ValueError("entry must not be blank")
    if len(sentence) > MAX_CHARACTERS:
        raise ValueError(f"entry is {len(sentence)} characters, over {MAX_CHARACTERS}")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    sentence.encode("utf-8")
    return sentence


def main() -> None:
    text = validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
