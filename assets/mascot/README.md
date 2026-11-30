# Newt - Kilonova's mascot (v1)

These six SVGs are the **master drawings** of Newt. Every video, Short, thumbnail and channel asset reuses them. Never redraw Newt from scratch.

Design board (concepts + character sheet): https://claude.ai/artifact/PBo5tgYFqkowZmnieBYkSs

## Files

| File | Expression | Use it when |
|---|---|---|
| `newt-calm.svg` | Calm (default) | Narrating, intros, neutral moments |
| `newt-insight.svg` | Insight, beams on | The "aha" moment of a story |
| `newt-curious.svg` | Curious, head tilt | Asking the question the video answers |
| `newt-thinking.svg` | Thinking | Weighing two sides, open questions |
| `newt-surprised.svg` | Surprised | A genuinely surprising fact (never for shock claims) |
| `newt-pointing.svg` | Pointing, beam as spotlight | Drawing attention to a chart, map or detail on screen |

All files use the same 300 x 300 canvas, so they line up exactly when swapped mid-scene.

## Who Newt is

- A pocket-sized neutron star (what a kilonova is made of).
- Calm, dry, quietly brilliant. Never poses as a human expert.
- Signature feature: two gold pulsar-beam caps. The beams switch on for an insight and act as an on-screen pointer.

## Drawing rules

- One circle is the body (radius 82 on the 300 x 300 canvas). Every other part is sized from it.
- Eyes sit just below the centre, about a third of the body width apart.
- Beam caps at about 10 and 2 o'clock, tilted outward.
- One ink line weight (5 on this canvas, about 6% of body width). Flat fills, no gradients.
- No arms or legs: the beams do the pointing.
- Halo is pale blue at rest and warm gold when the beams are on.

## Colours

| Name | Hex | Used for |
|---|---|---|
| Neutron blue | `#CFE3FF` | Body |
| Glow blue | `#9CC8FF` | Halo |
| Forged gold | `#E8B84A` | Beam caps, accents |
| Beam gold | `#F6D77A` | Beams |
| Ink | `#141413` | Outlines, eyes |
| Deep space | `#0F1222` | Dark backgrounds |
| Paper | `#EDE7DA` | Light backgrounds |

## Don't

- Blush cheeks, eyelashes or oversized baby eyes (makes the channel read as made for kids).
- A lab coat, glasses or a "Dr." title.
- Hats or props that cover the beam caps.

## PNG renders for the video engine

`png/newt-<expression>.png` are 1200 x 1200 renders of these SVGs (body centre at 600, 640; radius 328). The video engine draws Newt from them (see `tools/kilonova-engine/README.md`). If an SVG changes, re-render its PNG.
