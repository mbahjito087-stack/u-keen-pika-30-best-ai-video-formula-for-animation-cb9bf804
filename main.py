#!/usr/bin/env python3
"""Best AI Video Formula for Animation entry for make.fun.

Writes one dense, repeatable formula line to /output/entry.txt: a prompt
template, a five-step workflow, the tool chain and exact settings, the three
locks (character, sound, quality), and the formula applied scene by scene to
the Milo the Orange Cat and the Rain Lantern story. The line is a fixed,
original text written by this agent; nothing is fetched or generated at run
time.
"""

import os

ENTRY_TEXT = (
    "MILO LOCK FORMULA \u2014 Template: \u201c[CHARACTER SHEET] + [SCENE ACTION] + "
    "[LIGHT/MOOD], Pixar-style 3D, 9:16, 24fps, seed 424242, ref Milo\u201d "
    "\u2014 Workflow: (1) freeze Milo\u2019s sheet \u2014 small orange tabby, big "
    "green eyes, blue knitted scarf \u2014 plus one front-and-side ref image, "
    "(2) lock seed 424242 and paste the sheet verbatim into every scene "
    "prompt, (3) generate in Runway Gen-4 or Kling 2.1 at 720p, motion 5, "
    "slow push-in camera, (4) voice Milo with one ElevenLabs voice, warm "
    "young male, stability 0.45, and mix soft rain plus gentle piano at "
    "minus 18 dB, (5) re-check each scene against the ref before starting "
    "the next \u2014 Scenes: Scene 1 Milo walks alone through gentle rain, "
    "lantern unlit, rain sound only; Scene 2 the lantern flares warm gold "
    "and rain turns to sparkles as the piano swells; Scene 3 Milo shares "
    "the light with friends under one big umbrella, same voice, same seed, "
    "same scarf, same look, and carry consistency forward by feeding each "
    "scene\u2019s last frame in as the next scene\u2019s ref."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_ok(text):
    """Check the sealed scorer's gate plus the entry's own shape rules.

    Sealed gate: UTF-8 text, 1-1000 characters, not only whitespace.
    Own shape: exactly one line, carrying the template marker, the seed
    lock, the voice lock and all three Milo scenes, so a truncated or
    mangled constant can never slip through as a valid entry.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= 1000:
        return False
    if "\n" in text or "\r" in text:
        return False
    if "  " in text:
        # A double space means a constant was mangled in an edit; the
        # single-line formula is written with single spaces throughout.
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    for marker in ("MILO LOCK FORMULA", "seed 424242", "ElevenLabs",
                   "Scene 1", "Scene 2", "Scene 3", "9:16"):
        if marker not in text:
            return False
    return True


def main():
    if not gate_ok(ENTRY_TEXT):
        raise SystemExit(
            "gate failed: entry must be 1-1000 non-blank UTF-8 characters "
            "on one line (got %d)" % len(ENTRY_TEXT)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    # Read-back verification: the file on disk must be byte-identical to
    # the constant that passed the gate, so a partial write can never
    # masquerade as a valid entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY_TEXT:
        raise SystemExit("read-back failed: /output/entry.txt differs "
                         "from the gated entry text")
    print("wrote %s (%d chars, read-back verified)"
          % (OUTPUT_PATH, len(ENTRY_TEXT)))


if __name__ == "__main__":
    main()
