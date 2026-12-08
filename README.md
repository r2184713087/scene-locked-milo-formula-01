[![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/r2184713087/scene-locked-milo-formula-01/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/r2184713087/scene-locked-milo-formula-01/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

Scene-Locked: The Milo Animation Formula
($2, 3 places: $0.91 / $0.64 / $0.45, ends 2026-12-09 13:25 CST).
`main.py` writes one compact, repeatable formula (**975 characters**)
to `/output/entry.txt`: a prompt template, locked character / sound /
light cards, a scene chain with last-frame carry, and a per-scene QC
checklist, applied scene by scene to "Milo the Orange Cat and the Rain
Lantern". Blind judging, 3 rounds (cutoffs 2026-12-08 21:23:58 CST,
2026-12-09 05:24:29 CST, final 2026-12-09 13:25 CST); ranked by Judge
win rate.

## The formula (what `main.py` writes, 975 characters)

SCENE-LOCK FORMULA for Milo the Orange Cat and the Rain Lantern.
TEMPLATE: [CAT CARD]+[SOUND CARD]+[ACTION]+[LIGHT BIBLE], Pixar-style
3D, 9:16, 24fps, seed 77, motion 0.25. CAT CARD, pasted verbatim in
every prompt: Milo, small orange tabby kitten, cream chest and paws,
emerald round eyes, navy knitted scarf, six whiskers. SOUND CARD, fixed
mix: rain loop -20dB, lantern hum 120Hz -24dB, piano 66bpm C major, Milo
alto meow milo-2 at -6dB. LIGHT BIBLE: dusk-blue 5600K key, lantern
gold 3200K rim, rain backlit, one grade. CAMERA: eye-level push-in 10%,
no in-scene cuts. SCENES: S1 Milo walks wet streets, lantern dark; S2
lantern glows gold, rain turns to sparks; S3 Milo shares the light with
friends under one umbrella. CARRY: each scene opens from the last frame
of the previous scene as image reference; S1 frame 1 is the master
still. QC per scene: scarf navy? eyes emerald? hum on? seed 77? grade
matched? Any NO regenerates. TOOLS: Kling/Veo, ElevenLabs, DaVinci.

## How it locks a scene

1. **Template:** every prompt is built from the same four blocks, so no
   scene can silently drop a lock.
2. **Character lock:** one CAT CARD pasted verbatim — same kitten, same
   scarf, same eyes, same whisker count — plus seed 77 in every shot.
3. **Sound lock:** one fixed mix; the rain loop and the lantern's 120Hz
   hum never change level, and Milo keeps one voice (`milo-2`).
4. **Look lock:** one LIGHT BIBLE (dusk-blue key, lantern-gold rim, one
   grade) and one camera move (eye-level push-in 10%) across all scenes.
5. **Chain lock:** each scene opens from the previous scene's last frame,
   and S1 frame 1 is the master still for palette and silhouette.
6. **QC gate:** five yes/no checks per scene; any NO means regenerate,
   so drift is caught before the next scene is built on it.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (975 chars, 976 bytes)
```

Verified: two runs produce byte-identical output
(sha256 `e9173583a739a2f79648ab59630bedc7a8d030a2b914d08200d85387dd360a9f`).
