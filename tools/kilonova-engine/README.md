# Kilonova changes to the video engine

The ReachMora engine copy in `tools/reachmora/` isn't in Git (it has no license file, and part of it is adapted from another creator's skill). Our changes live **here**, in Git, and `apply.py` installs them into that copy. Re-run it after re-copying or updating the engine.

## What it changes

1. **Newt as a cast member.** `"cast": {"newt": {"kind": "newt"}}`. Drawn from the master drawings (`assets/mascot/png/newt-<expression>.png`, rendered from the SVGs), never redrawn. Per shot: `"expr": "calm | insight | curious | thinking | surprised | pointing"` and beats like `{"at": "hydrogen", "expr": "insight"}`. The pointing beam aims right; `"face": -1` mirrors Newt so it aims left. Newt floats, so `enter`/`exit`/`walk` glide. Chart and list shots map pose/emotion to an expression (`point` → pointing, `thinking` → thinking, `shocked` → surprised, `excited` → insight).
2. **Kilonova palette.** Ink `#141413`. Label lime → beam gold `#F6D77A`, cream → paper `#EDE7DA`, gold → forged gold `#E8B84A`, sky → glow blue `#9CC8FF`. New colour names for labels: `neutron glow forged beam paper space ink`.

3. **Flight scenes.** `{"kind": "flight", "scene": "waves"}` and new icons (`jet jettop x59 tire fuel ticket seat`). Scenes: fly, clocks, speedbar, delta, nose, heat, waves, carpet, ocean, fleet, card, chain. The fields are listed at the top of `flight.py`.
4. **Gears and dials.** `{"kind": "gears", "scene": "train"}` and new icons (`gear scrap jar statue boat handle zodiac darksun smoon ssun tape tv` and more). The scenes and fields are listed at the top of `gears.py`.
5. **Video tapes and recorders.** `{"kind": "tapes", "scene": "pair"}` and new icons (`beta vhs vcr remote disc stream football partners shelf repeat factory2`). The scenes and fields are listed at the top of `tapes.py`.

## Commands (repo root, PowerShell)

```powershell
tools\reachmora\.venv\Scripts\python tools\kilonova-engine\apply.py          # apply (safe to repeat)
tools\reachmora\.venv\Scripts\python tools\kilonova-engine\apply.py --test   # apply + render a Newt test sheet
```

The test borrows E04's script, timing and voice into `episodes/_engine-test/` (ignored by Git) and writes `episodes/_engine-test/work/sheet_1.jpg`.

## Regenerating the Newt PNGs

If a master SVG changes, re-render it at 1200 × 1200, e.g. `rsvg-convert -w 1200 -h 1200 assets/mascot/newt-calm.svg -o assets/mascot/png/newt-calm.png` (or ask Claude).

## Not done yet

- Fonts are still the engine's hand-lettering (Caveat Brush, Kalam, Permanent Marker). Swapping in the brand's Inter is a later step.
- The engine's human puppets are shared by every ReachMora user. Keep them minor in Kilonova videos and let Newt and the graphics carry the look (rule 10).
