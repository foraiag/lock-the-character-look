"""Lock the Character, Lock the Look — make.fun entry.

Writes the formula to /output/entry.txt when that directory is
available (the judge sandbox), otherwise falls back to a local
output/entry.txt next to this file.
"""

import os

ENTRY = (
    "1) LOCK CHARACTER: build ref sheet (front/side/¾, 6 expressions, "
    "poses) for original [NAME]; fixed anchors verbatim every shot: "
    "face [shape/eyes], hair [color/style], outfit [items], palette "
    "[hex], proportions [head:body], mark [mole/scar], signature prop. "
    "2) EVERY SHOT: same seed + ref image (LoRA/adapter 0.7–0.85 if "
    "supported); prompt='[anchors], [action/expression], [camera], "
    "[lighting], [style]'; keep wardrobe/props/background bible; match "
    "last frame→next first frame. Negative: new face/hair/outfit, extra "
    "fingers, morphing, text, flicker. "
    "3) SOUND: one locked voice profile [age/pitch/accent/pace/settings]; "
    "record dialogue first, time shots to lines, lip-sync check; ambience "
    "under dialogue, music ducked, SFX on action beats. "
    "4) FINISH/QC: upscale 2×, interpolate 24–30fps, deflicker, repair "
    "hands/faces/drift; export 1080p H.264, loudness-normalized. "
    "Fix: drift→raise ref strength, lower motion; flicker→seed+deflicker; "
    "lip drift→shorter lines, re-sync."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 chars, got {len(ENTRY)}"
    for part in ("LOCK CHARACTER", "EVERY SHOT", "SOUND", "FINISH/QC", "Negative:", "lip-sync"):
        assert part in ENTRY, f"missing section {part}"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(f"Wrote {len(ENTRY)} chars to {out_path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
