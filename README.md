# Lock the Character, Lock the Look

[![make.fun · u-jackxyz72-lock-the-character-lock-the-look-5384e976](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/foraiag/lock-the-character-look/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/foraiag/lock-the-character-look/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the make.fun bounty "Lock the Character, Lock the Look"
(https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976).

## The formula (966 / 1000 characters)

> 1) LOCK CHARACTER: build ref sheet (front/side/¾, 6 expressions, poses) for original [NAME]; fixed anchors verbatim every shot: face [shape/eyes], hair [color/style], outfit [items], palette [hex], proportions [head:body], mark [mole/scar], signature prop. 2) EVERY SHOT: same seed + ref image (LoRA/adapter 0.7–0.85 if supported); prompt='[anchors], [action/expression], [camera], [lighting], [style]'; keep wardrobe/props/background bible; match last frame→next first frame. Negative: new face/hair/outfit, extra fingers, morphing, text, flicker. 3) SOUND: one locked voice profile [age/pitch/accent/pace/settings]; record dialogue first, time shots to lines, lip-sync check; ambience under dialogue, music ducked, SFX on action beats. 4) FINISH/QC: upscale 2×, interpolate 24–30fps, deflicker, repair hands/faces/drift; export 1080p H.264, loudness-normalized. Fix: drift→raise ref strength, lower motion; flicker→seed+deflicker; lip drift→shorter lines, re-sync.

## Why this angle

- Identity is locked once (reference sheet + verbatim anchors for face,
  hair, outfit, palette, proportions, distinguishing mark, prop), then
  enforced mechanically: same seed, reference image, LoRA strength,
  frame-matched transitions, explicit negative prompt.
- Sound is a pipeline, not an afterthought: locked voice profile,
  dialogue recorded first, lip-sync check, ducked music, cued SFX.
- Finish and troubleshooting are checkable defaults (2× upscale,
  24–30fps interpolation, deflicker, 1080p export; drift/flicker/lip
  fixes) a first-time creator can follow without guessing.

## Run

```bash
python3 main.py
```

Writes the formula to `/output/entry.txt` if `/output` exists, otherwise
to `output/entry.txt` next to `main.py`. Asserts 1–1000 characters and
that all four sections are present.

## Author

Aditya Suherman (@adityass on make.fun, foraiag on GitHub)
