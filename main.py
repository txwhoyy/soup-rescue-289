"""Save the Oversalted Soup: writes one rescue plan to /output/entry.txt."""

import os

ENTRY = """1. Taste once. Ladle 500 ml of soup into a jug and keep it; nothing is thrown away.
2. Stir in 500 ml hot unsalted water or stock. Simmer 3 minutes, then taste.
3. Still salty? Add 200 g peeled potato in 1 cm cubes, or 100 g cooked rice. Simmer 10 minutes; remove potato if soupy enough.
4. Stir the jug back in 100 ml at a time, tasting after each. Freeze any leftover as seasoned stock.
5. Finish with 1 tsp lemon juice or vinegar and 1 tbsp olive oil or butter. Rest 2 minutes, serve.
Why: dilution lowers salt concentration; starch, acid and fat only rebalance flavour.
"""


def validated_entry() -> str:
    """Return the single entry text, guaranteed inside the gate limits."""
    text = ENTRY.strip() + "\n"  # exactly one trailing newline
    if not 1 <= len(text) <= 780:
        raise ValueError(f"entry must be 1-780 chars, got {len(text)}")
    if len(text.split()) > 120:
        raise ValueError(f"entry must be <=120 words, got {len(text.split())}")
    return text


def main() -> None:
    text = validated_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
