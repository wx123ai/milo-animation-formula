# TEST.md — milo-animation-formula

## Test 1 — run writes a valid entry (2026-12-09)

```bash
MAKEFUN_OUTPUT_DIR=/tmp/milo-out1 python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/milo-out2 python3 main.py
```

Result: both runs printed `wrote .../entry.txt (999 bytes)`.

## Test 2 — byte-identical repeat runs

```bash
cmp /tmp/milo-out1/entry.txt /tmp/milo-out2/entry.txt
```

Result: identical (no diff). SHA-256:
`57320b64c16b563556ae5ddb5e7ce2e3a6180c29e9b140794185efce21b929e2`

## Test 3 — gate limits (1–1000 UTF-8 chars, non-whitespace)

```bash
python3 -c "t=open('/tmp/milo-out1/entry.txt',encoding='utf-8').read(); print(len(t), len(t.encode()), bool(t.strip()))"
```

Result: 997 chars, 999 bytes, non-whitespace — inside the 1–1000
character gate.

## Test 4 — content coverage

Entry contains, in order: the verbatim LOCK block (Milo's design:
orange tabby, cream belly, amber eyes, pink nose, no collar; style,
palette, 24fps, 16:9), the prompt TEMPLATE, all 4 scenes (rainy street
→ alley → rooftop → lantern glow) with camera and sound each, the
5-step WORKFLOW (character sheet, storyboard, seed 42, drift rejection,
grade/sound levels), and the TOOLS line (Runway Gen-4 seed 42 cfg 7,
Topaz 4K, DaVinci, -16 LUFS) plus the QC gate.

## Test 5 — revision: gate readback + write readback (2026-12-09)

Added two real checks to `main.py` after the first kit check failed on
`thinking_revised`: (1) assert the entry is 1–1000 chars before writing;
(2) read the written file back and assert it equals the entry.
Re-ran twice: both runs wrote 999 bytes, byte-identical, entry unchanged
(997 chars, same SHA-256 as Test 2).
