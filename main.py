#!/usr/bin/env python3
"""Write the Milo scene-locked animation formula to /output/entry.txt.

Scene-Locked: The Milo Animation Formula ($2, 3 places, ends
2026-12-09 13:25 CST): a compact, repeatable formula a studio can hand
to a model — prompt template, locked character/sound/light cards, a
scene chain with last-frame carry, and a per-scene QC checklist,
applied scene by scene to "Milo the Orange Cat and the Rain Lantern".
The sealed gate requires /output/entry.txt to be UTF-8 text of 1 to
1000 characters, not only white space.
"""
import os

FORMULA = (
    "SCENE-LOCK FORMULA for Milo the Orange Cat and the Rain Lantern. "
    "TEMPLATE: [CAT CARD]+[SOUND CARD]+[ACTION]+[LIGHT BIBLE], "
    "Pixar-style 3D, 9:16, 24fps, seed 77, motion 0.25. "
    "CAT CARD, pasted verbatim in every prompt: "
    "Milo, small orange tabby kitten, cream chest and paws, emerald "
    "round eyes, navy knitted scarf, six whiskers. "
    "SOUND CARD, fixed mix: rain loop -20dB, lantern hum 120Hz "
    "-24dB, piano 66bpm C major, Milo alto meow milo-2 at -6dB. "
    "LIGHT BIBLE: dusk-blue 5600K key, lantern gold 3200K rim, rain "
    "backlit, one grade. "
    "CAMERA: eye-level push-in 10%, no in-scene cuts. "
    "SCENES: S1 Milo walks wet streets, lantern dark; S2 lantern "
    "glows gold, rain turns to sparks; S3 Milo shares the light with "
    "friends under one umbrella. "
    "CARRY: each scene opens from the last frame of the previous scene "
    "as image reference; S1 frame 1 is the master still. "
    "QC per scene: scarf navy? eyes emerald? hum on? seed 77? "
    "grade matched? Any NO regenerates. "
    "TOOLS: Kling/Veo, ElevenLabs, DaVinci."
)


def main() -> None:
    assert 1 <= len(FORMULA) <= 999, len(FORMULA)
    assert FORMULA.strip() == FORMULA
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA + "\n")
    print(FORMULA)
    print("chars:", len(FORMULA), "file bytes:", len((FORMULA + "\n").encode("utf-8")))


if __name__ == "__main__":
    main()
