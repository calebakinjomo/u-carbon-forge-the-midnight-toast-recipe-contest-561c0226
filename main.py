#!/usr/bin/env python3
"""Brown-Butter Honey Toast — entry for make.fun's The Midnight Toast
Recipe Contest (u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

Writes the recipe text (413 characters, 415 bytes UTF-8, no trailing
newline) to /output/entry.txt. Standard library only, no network.
"""

import os

RECIPE = (
    "Brown-Butter Honey Toast\n"
    "\n"
    "Toast 1 thick slice of white bread until golden. Meanwhile, melt "
    "1 tablespoon of butter in a small pan over medium heat, swirling, "
    "until it turns amber and smells nutty \u2014 about 90 seconds. Pour "
    "the brown butter over the toast, drizzle 1 tablespoon of honey so "
    "it melts into the crumb, and dust with a pinch of cinnamon. Eat at "
    "once, while the edges are still crisp and the honey is warm."
)


def validate_entry(text: str) -> bytes:
    """Gate: the entry must be 1-600 characters of UTF-8 text, not only
    whitespace, and must contain no trailing newline. Returns the exact
    UTF-8 bytes to write. Fail loudly instead of writing an invalid entry."""
    if not 1 <= len(text) <= 600 or not text.strip():
        raise ValueError(
            "entry must be 1-600 non-whitespace characters, got %d" % len(text)
        )
    if text.endswith("\n"):
        raise ValueError("entry must not end with a newline")
    data = text.encode("utf-8")
    data.decode("utf-8")  # raises if the bytes are not valid UTF-8
    return data


def main() -> None:
    data = validate_entry(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
