#!/usr/bin/env python3
"""Indonesia in One Line — entry for
u-rainaaprilia-indonesia-in-one-line-13ce195d.

The program writes a single 173-character line to /output/entry.txt:

    My flight home left Jakarta without me — I was on a wooden boat
    off Komodo watching a dragon the size of a dog, and the sunset
    over the pink sand was worth the missed plane.

Why this line fits the brief (vivid picture, persuasive, makes a
first-time reader want to book a flight):

* The picture is unmistakably Indonesia and nowhere else: a Komodo
  dragon the size of a dog, a wooden boat, pink sand, a flight home
  out of Jakarta. No other country supplies all four in one scene.
* The persuasion is proof, not adjectives. The speaker missed their
  flight home and stayed — the missed plane is the evidence that
  the place was worth more than getting home. The price is the pitch.
* The speaker is the one who acts and pays: they stay on the boat
  (the act) and lose the flight home (the visible price, in the same
  scene, never undone). The last beat reframes the loss as a choice
  — the sunset was worth it — instead of repeating the setup.
* One staged moment, no summary verbs: on the boat, watching the
  dragon, sunset over pink sand. Nothing is "waited" or "bonded";
  everything happens on screen.
"""

import os

ENTRY = (
    "My flight home left Jakarta without me \u2014 I was on a wooden boat "
    "off Komodo watching a dragon the size of a dog, and the sunset over "
    "the pink sand was worth the missed plane."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate takes 1-280 non-blank UTF-8 characters. Refuse loudly
    # here, at build time, rather than shipping a line the gate rejects.
    if not 1 <= len(ENTRY) <= 280 or not ENTRY.strip():
        raise SystemExit(
            f"entry must be 1-280 non-blank characters, got {len(ENTRY)}"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back: the gate reads the file, not this constant, so a
    # truncated or re-encoded write must fail here, not in the sandbox.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"wrote {len(written)} chars to {OUTPUT_PATH}, "
            f"expected {len(ENTRY)}"
        )


if __name__ == "__main__":
    main()
