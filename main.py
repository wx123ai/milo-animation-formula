#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula (make.fun bounty entry).

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only: no network, no clock, no randomness.
Running it twice gives byte-identical output.
"""

import os

ENTRY = """MILO FORMULA — Scene-Locked Animation Bible
LOCK (paste verbatim into every prompt): Milo = orange tabby, cream belly, big amber eyes, pink nose, no collar; soft 3D Pixar-like, teal-rain palette, amber lantern light, 24fps, 16:9.
TEMPLATE: "[LOCK] Scene N: <action>, <camera>, <light>. Sound: <rain/music>."
SCENES: 1 Rainy street: Milo shelters under an awning, wide shot, rain patter + piano. 2 Alley: he follows a glowing paper lantern, tracking shot, lantern hum rises. 3 Rooftop: lantern lights his face, close-up, music swells. 4 Glow: lantern opens, golden light floods the street, crane-up, choir + rain fade.
WORKFLOW: 1 lock character sheet + 3 ref frames; 2 storyboard 4 scenes; 3 generate, seed 42, same LOCK, image-to-video from refs; 4 reject any frame where eyes/stripes drift; 5 grade teal shadows/amber highlights, rain bed -12dB, lantern hum 220Hz constant.
TOOLS: Runway Gen-4 image-to-video (seed 42, cfg 7), Topaz upscale 4K, DaVinci grade, -16 LUFS. QC: same cat every frame."""

def main() -> None:
    # Gate readback: the sealed scorer only accepts 1-1000 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Write readback: confirm what landed on disk is exactly the entry.
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "readback mismatch"
    print(f"wrote {path} ({len(ENTRY.encode('utf-8'))} bytes)")

if __name__ == "__main__":
    main()
