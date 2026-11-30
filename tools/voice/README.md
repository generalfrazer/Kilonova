# Newt's voice (Kokoro)

Production voiceover for Kilonova. `newt_voice_lab.ipynb` was the Colab lab where the voice was chosen. This folder's script is what actually makes each episode's voice, on your PC.

- **Recipe:** `newt_voice.json`. Kokoro recipe C: 70% bm_george + 30% bm_fable, British, speed 0.9.
- **Script:** `make_voiceover.py`. Reads an episode's `script.txt` and writes `voice.wav` + `voice-report.txt` into the same folder.
- It refuses to run until that episode's `checkpoint-1-review.md` has the approval box ticked (CLAUDE.md, human checkpoint 1).

## One-time setup (Windows 11, PowerShell, from the repo root)

1. Install **uv** (a fast Python installer):
   `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   Close and reopen the terminal, then `uv --version` should print a version number.
2. Make a separate Python 3.12 environment (Kokoro doesn't support 3.13 yet; uv downloads 3.12 if you don't have it):
   `uv venv --seed --python 3.12 tools\voice\.venv`
3. Install Kokoro into it (also pulls in PyTorch, a few hundred MB):
   `uv pip install --python tools\voice\.venv\Scripts\python.exe "kokoro>=0.9.4" soundfile`
4. Install **espeak-ng**, which Kokoro uses for words it doesn't know: download the latest `.msi` from github.com/espeak-ng/espeak-ng/releases and run it.

## Make an episode's voice

```powershell
tools\voice\.venv\Scripts\python tools\voice\make_voiceover.py episodes\E04-wow-signal
```

The first run downloads the Kokoro model (~330 MB) from Hugging Face. A Windows warning about "symlinks" is harmless. Success looks like `Saved ...voice.wav` followed by the length and a verdict (`OK`, `LONG` or `Under 6:00`).

## Fixing a mispronounced word

Create `episodes/<episode>/pronunciations.json`, e.g. `{"Ehman": "ˈimən"}`, and run the script again. Values are phonemes in Kokoro's (misaki) format. Ask Claude for the right string.

## Notes

- Never imitate a real person's voice. No celebrity clones.
- `voice.wav` isn't committed to Git (too big, and it can be rebuilt from `script.txt` + the recipe). `voice-report.txt` is committed as part of the creation log.
