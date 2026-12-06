# Newt's voice (Kokoro)

Production voiceover for Kilonova. `newt_voice_lab.ipynb` was the Colab lab where the voice was chosen. This folder's script is what actually makes each episode's voice, on your PC.

- **Recipe:** `newt_voice.json`. Kokoro recipe C: 70% bm_george + 30% bm_fable, British, speed 0.9.
- **Script:** `make_voiceover.py`. Reads an episode's (or a Short's) `script.txt` and writes `voice.wav` + `voice-report.txt` into the same folder (plus `timing.json` for a Short).
- It refuses to run until that episode's `review.md` (or an older `checkpoint-1-review.md`) has `- [x] Safety check passed` ticked (CLAUDE.md, Workflow). Older approval lines also count.

## One-time setup (Windows 11, PowerShell, from the repo root)

1. Install **uv** (a fast Python installer):
   `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   Close and reopen the terminal, then `uv --version` should print a version number.
2. Make a separate Python 3.12 environment (Kokoro doesn't support 3.13 yet; uv downloads 3.12 if you don't have it):
   `uv venv --seed --python 3.12 tools\voice\.venv`
3. Install Kokoro into it (also pulls in PyTorch, a few hundred MB):
   `uv pip install --python tools\voice\.venv\Scripts\python.exe "kokoro>=0.9.4" soundfile`
4. **espeak-ng** (used for words that aren't in Kokoro's dictionary, like names) normally comes bundled through the `espeakng-loader` package. Nothing to install. The first E04 run (30 Nov 2026) worked without the system installer. Only if Kokoro reports an espeak error, download the latest `.msi` from github.com/espeak-ng/espeak-ng/releases and run it.

## Make an episode's voice

```powershell
tools\voice\.venv\Scripts\python tools\voice\make_voiceover.py episodes\E04-wow-signal
```

The first run downloads the Kokoro model (~330 MB) from Hugging Face. A Windows warning about "symlinks" is harmless. Success looks like `Saved ...voice.wav` followed by the length and a verdict (`OK`, `LONG` or `Under 6:00`).

## Make a Short's voice

Each Short has its own folder with its own `script.txt` and `review.md` (safety check), e.g. `episodes/E04-wow-signal/shorts/S1/`:

```powershell
tools\voice\.venv\Scripts\python tools\voice\make_voiceover.py episodes\E04-wow-signal\shorts\S1
```

A folder inside `shorts` gets shorter pauses between paragraphs (0.3 s) and a 30-58 s target. The script also writes `timing.json` (each word's start and end, straight from Kokoro), which the Remotion captions need. To write `timing.json` for a full episode too, add `--timings` (normally the ReachMora aligner makes that file).

## Fixing a mispronounced word

Create `episodes/<episode>/pronunciations.json` mapping the word to phonemes in Kokoro's (misaki) format, e.g. `{"Word": "phonemes"}`, and run the script again. Easiest way to get the phonemes: have Claude Code run Kokoro's text-to-phoneme step on a sound-alike spelling and reuse the result. Check how a real person says their own name (an interview or documentary) before "fixing" it.

## Notes

- Never imitate a real person's voice. No celebrity clones.
- `voice.wav` isn't committed to Git (too big, and it can be rebuilt from `script.txt` + the recipe). `voice-report.txt` is committed as part of the creation log.
