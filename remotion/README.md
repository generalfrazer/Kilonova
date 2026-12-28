# Kilonova Shorts (Remotion)

Phase 2 video engine, starting with the vertical Shorts. Each Short is a 1080 × 1920 video drawn in code. It includes:
- Newt's voice
- Newt himself, drawn from the master SVGs
- burned-in captions kept clear of YouTube's buttons
- one story visual at a time
- small source tags on the key claims
- a closing card that points to the full video

Remotion is free for individuals and teams of up to 3 people, commercial use included.

## Where things live

| What | Where |
|---|---|
| A Short's words | `episodes/<ep>/shorts/S1/script.txt` |
| Its safety check | `episodes/<ep>/shorts/S1/review.md` with `- [x] Safety check passed` (the voice script checks it; E04 uses older `checkpoint-1-review.md` files) |
| Its storyboard | `episodes/<ep>/shorts/S1/short.json` (see below) |
| Voice + word timings | `voice.wav` + `timing.json` in the same folder, from `tools/voice/make_voiceover.py` (not in Git) |
| Which Shorts exist | `remotion/src/shorts.json` |
| The look | `remotion/src/` (`brand.ts` has the colours and the safe-zone layout) |
| Rendered video | `episodes/<ep>/shorts/S1/out/E04-S1.mp4` (not in Git) |

`npm run dev` and `npm run render` first run `scripts/sync-assets.mjs`. That script copies Newt's SVGs, the brand fonts and each Short's files into `remotion/public/`, the only folder Remotion can read. Never edit anything in `public/`: it gets overwritten.

## One-time setup (Windows 11, PowerShell)

```powershell
cd C:\Users\bearc\Documents\git_projects\explainer-channel\remotion
npm install --save-exact remotion@latest @remotion/cli@latest @remotion/media@latest @remotion/fonts@latest react@19 react-dom@19
npm install --save-dev --save-exact typescript@5 @types/react@19 @types/react-dom@19
npx remotion versions
```

`npx remotion versions` should report that all Remotion packages have the same version. Optional: `npx remotion skills add` installs Remotion's official agent skills for Claude Code.

## Every Short

1. **Voice** (once the safety check is ticked), from the repo root:
   ```powershell
   tools\voice\.venv\Scripts\python tools\voice\make_voiceover.py episodes\E04-wow-signal\shorts\S1
   ```
   This writes `voice.wav`, `voice-report.txt` and `timing.json` (word timings straight from Kokoro, which the captions need).
2. **Preview:** in `remotion\`, run `npm run dev`. The Studio opens in your browser. Pick the Short on the left (folder E04). Press space to play.
   - A red **DRAFT** badge means there's no voice or timing yet, so the timings are guessed.
   - To check that nothing sits under YouTube's buttons, set `showSafeZone` to `true` in the props panel on the right. The red areas are what YouTube covers.
3. **Render:** in `remotion\`, run `npm run render -- E04` (all of E04's Shorts) or `npm run render -- E04-S2` (just one). The first render downloads a small headless Chrome. Shorts without a voice are skipped unless you add `--draft`.
   After each render, FFmpeg (it must be on PATH) brings the sound to YouTube loudness (-14 LUFS, true peak -1.5 dB). The picture isn't touched. Newt's voice alone is about -22 LUFS, which would play quietly next to other Shorts.

If Kokoro's timings are ever missing, the ReachMora aligner writes the same `timing.json`. From `tools\reachmora`, run `.venv\Scripts\python -m engine align ..\..\episodes\E04-wow-signal\shorts\S1`.

## short.json

```json
{
  "id": "E04-S1", "title": "...", "fullVideo": "title of the full video", "tail": 2.2,
  "captionDisplay": [["nineteen seventy-seven", "1977"]],
  "newt":    [{"at": "@start", "expr": "curious"}, {"at": "The full story", "expr": "insight", "place": "hero"}],
  "visuals": [{"at": "@start", "type": "printout", "ringAt": "circled it", "wowAt": "Wow"}],
  "sources": [{"at": "Ones and twos", "text": "NPR, 2010", "seconds": 4}]
}
```

- **Cues** (`at`, and every key ending in `At`) are words from `script.txt`. They're matched in order, ignoring capitals and punctuation. `@start` means 0 s and `@end` means the last word. If a cue isn't found, the Studio shows an error that names it.
- **newt:** `expr` is calm, insight, curious, thinking, surprised or pointing. `place` is `corner` (default) or `hero` (centre, for the end card).
- **visuals:** each one stays on screen until the next one starts.

| type | params | cue keys |
|---|---|---|
| `printout` | `glow`, `ring` (true), `wow` (true), `note`, `stamp` | `ringAt`, `wowAt`, `noteAt`, `stampAt` |
| `telescope` | `label`, `note`, `stamp` | `goneAt`, `flagAt`, `housesAt`, `noteAt`, `stampAt` |
| `scale` | (none) | `lettersAt` |
| `bars` | `values`, `labels`, `highlight` (index), `note` | `highlightAt`, `baselineAt`, `noteAt` |
| `bigtext` | `kicker`, `text` or `countTo` + `suffix`, `sub`, `stamp`, `stampX`, `stampY` | `subAt`, `stampAt` |
| `freq` | `band`, `bandLabel`, `spike`, `spikeLabel`, `notes` [{text, at}] | `spikeAt`, `hydrogenAt`, `noTransmitAt` |
| `ideas` | `title`, `answer`, `items` [{text, at}], `stamp` | `answerAt`, `stampAt` |
| `jet` | `craft` ("x59"), `label`, `note`, `hotText`, `stretchText` | `hotAt`, `hotTextAt`, `stretchAt`, `stretchTextAt`, `noseUpAt`, `seeAt`, `droopAt`, `noteAt` |
| `boom` | (none) | `superAt` |
| `carpet` | `widthText` | `widthAt` |
| `ocean` | `banText` | `banAt`, `routeAt` |
| `gearwheel` | `label` | `countAt` |
| `eclipsedial` | `note` | `goAt`, `marksAt`, `noteAt` |
| `cycle` | (none) | `againAt`, `yearsAt` |
| `pinslot` | (none) | `pinAt`, `slotAt`, `centersAt`, `meterAt` |
| `moonpace` | (none) | `slowAt` |
| `cassettes` | | `betaAt`, `vhsAt`, `beta2At` |
| `tapereel` | | `halfAt` |
| `tapehours` | `steps` (`who`, `hours`, `at`), `beta0`, `vhs0` | |
| `tapeyears` | `text`, `text2` | `bestAt`, `vhsAt` |
| `tapeshare` | `items` (`year`, `beta`, `at`) | |
| `tapeshelf` | `from`, `to` | `fillAt` |
| `taperatio` | | `fillAt` |
| `endcard` | (uses `fullVideo`) | |

The rules from CLAUDE.md apply to every word on screen:
- Charts use real data only.
- Source tags name real sources from the research pack.
- Stamps and labels add no claims that the script doesn't make.

## Adding a Short

1. Make the folder `episodes/<ep>/shorts/S1/` with:
   - `script.txt`
   - `review.md` with `- [x] Safety check passed: ...`
   - `short.json`
2. Add a line to `src/shorts.json`.

A new kind of visual goes in `src/visuals/`, registered in `src/visuals/Stage.tsx`.
