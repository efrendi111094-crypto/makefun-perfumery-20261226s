"""Midnight Espresso Bloom: an original inspired-by kitchen perfumery recipe."""

from pathlib import Path

OUT = Path("/output/entry.txt")

TEXT = (
    "Midnight Espresso Bloom (original inspired-by recipe, not the brand "
    "formula) - 30.0 g batch: perfumer's alcohol 21.0 g; black coffee "
    "absolute 1.2 g; vanilla absolute 1.8 g; jasmine absolute 0.9 g; "
    "orange blossom absolute 0.6 g; pear accord 0.9 g; pink pepper oil "
    "0.3 g; patchouli oil 0.9 g; cedarwood oil 0.9 g; dipropylene glycol "
    "1.5 g. Method: warm the glycol to 35 C, dissolve vanilla and coffee, "
    "add patchouli and cedar, then jasmine, orange blossom, pear and pink "
    "pepper; stir 2 minutes, add alcohol slowly, bottle in amber glass. "
    "Macerate dark and cool 21 days, shaking daily in week 1; chill 24 "
    "hours, paper-filter, then rest 7 more days. Patch-test one diluted "
    "spray on the inner elbow and wait 24 hours; stop if irritated and "
    "keep off broken skin and eyes. Bitter coffee opens sharp, then "
    "vanilla and jasmine soften it into warm floral sweetness."
)


MAX_CHARS = 1000
# Ingredient masses in grams; they must add up to the stated 30.0 g batch.
GRAMS = (21.0, 1.2, 1.8, 0.9, 0.6, 0.9, 0.3, 0.9, 0.9, 1.5)


def validate(text: str) -> str:
    """Gate guard: <=1000 chars, masses sum to 30 g, safety steps present."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(cleaned)}")
    if abs(sum(GRAMS) - 30.0) > 1e-9:
        raise ValueError(f"ingredient grams sum to {sum(GRAMS)}, not 30.0")
    for required in ("Macerate", "Patch-test", "coffee", "vanilla"):
        if required not in cleaned:
            raise ValueError(f"recipe is missing: {required}")
    return cleaned


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(validate(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
