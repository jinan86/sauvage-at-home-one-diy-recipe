#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun entry.

Writes a single DIY fragrance recipe (20 ml, 15% EDP) to entry.txt.
Deterministic, standard library only.
"""

import os

ENTRY_TEXT = """Sauvage at Home — 20 ml, 15% EDP (original inspired-by formula)
Concentrate (3.0 ml): Calabrian bergamot EO 12 drops (0.60 ml); Sichuan pepper CO2 extract 4 drops (0.20 ml); lavender EO 8 drops (0.40 ml); star anise EO 3 drops (0.15 ml); ambroxan 0.30 g; vanilla absolute 0.30 g.
Method: 1) Dissolve ambroxan and vanilla in 2 ml perfumer's alcohol. 2) Add bergamot first, then Sichuan pepper, lavender, star anise; stir gently. 3) Macerate 14 days in a dark bottle at 18–22°C, shaking once daily. 4) Dilute: top the concentrate up to 20 ml with perfumer's alcohol (190 proof) — final concentration 15%.
Safety: patch-test one diluted drop on the inner arm and wait 24 h; alcohol is flammable — no flame or heat, work ventilated; keep out of eyes; store in dark glass, cool and dry, out of children's reach."""


def validate(text: str) -> None:
    """Check the entry text is 1-1000 UTF-8 characters, not only whitespace."""
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(encoded) == 0:
        raise ValueError("entry must not be empty")
    print(f"Validated entry: {len(text)} characters, {len(encoded)} UTF-8 bytes")


def main() -> None:
    validate(ENTRY_TEXT)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")
    print(f"Wrote {path} ({len(ENTRY_TEXT)} characters)")


if __name__ == "__main__":
    main()
