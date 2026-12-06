#!/usr/bin/env python3
"""Make Newt's voiceover for one Kilonova episode or Short.

Run from the repo root, inside the voice environment (Windows PowerShell):
    tools\\voice\\.venv\\Scripts\\python tools\\voice\\make_voiceover.py episodes\\E04-wow-signal
    tools\\voice\\.venv\\Scripts\\python tools\\voice\\make_voiceover.py episodes\\E04-wow-signal\\shorts\\S1

Reads
    <episode>/script.txt           one paragraph per line; lines starting with "#" are
                                   silent chapter cards and are skipped
    tools/voice/newt_voice.json    Newt's voice recipe (mix, speed, lang_code, pitch)
    <episode>/pronunciations.json  optional, e.g. {"Ehman": "ˈimən"}: fixes how a word is said
Writes
    <episode>/voice.wav            24 kHz mono 16-bit; the video engine (ReachMora) reads this
    <episode>/voice-report.txt     length, pace and seconds per paragraph
    <episode>/timing.json          word timings straight from Kokoro (always for a Short, which the
                                   Remotion captions need; for a full episode only with --timings,
                                   because the ReachMora aligner writes that file there)

A folder inside a "shorts" folder counts as a Short: shorter pauses and a 30-58 s target.

Safety: refuses to run until the episode's review.md (or an older checkpoint-1-review.md)
records a passed safety self-check: "- [x] Safety check passed" (CLAUDE.md, Workflow).
Older approval lines ("- [x] Script approved") also count. --force skips that check.
"""
import argparse
import json
import re
import sys
import wave
from pathlib import Path

import numpy as np

SR = 24000            # Kokoro's sample rate
PARA_GAP = 0.45       # seconds of silence between paragraphs
CHAPTER_GAP = 0.9     # before a new chapter (the silent card itself is added by the video engine)
TARGET_MIN, TARGET_MAX = 6 * 60, 7 * 60 + 15   # brief: 6-7 minutes, never padded
SHORT_GAP = 0.3       # Shorts: tighter pauses between paragraphs
SHORT_MIN, SHORT_MAX = 30, 58                  # brief 3.2: 30-60 s, leaving ~2 s for the end card

HERE = Path(__file__).resolve().parent
DEFAULT_RECIPE = HERE / "newt_voice.json"


def read_script(path):
    """Return [(paragraph, starts_new_chapter)] from a ReachMora-style script.txt."""
    paras, pending_chapter = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        text = line.strip()
        if not text:
            continue
        if text.startswith("#"):
            pending_chapter = True
            continue
        paras.append((text, pending_chapter and bool(paras)))
        pending_chapter = False
    return paras


def is_approved(episode):
    """True when the review file records a passed safety self-check (or an older approval)."""
    for name in ("review.md", "checkpoint-1-review.md"):
        review = episode / name
        if review.exists() and re.search(r"-\s*\[[xX]\]\s*(Safety check passed|Script approved|Approved with)",
                                         review.read_text(encoding="utf-8")):
            return True
    return False


def apply_pronunciations(text, pron):
    """Kokoro's text engine (misaki) accepts [word](/phonemes/) to force a pronunciation."""
    for word, phonemes in pron.items():
        text = re.sub(rf"(?<![\w\[]){re.escape(word)}(?![\w\]])", f"[{word}](/{phonemes}/)", text)
    return text


def is_short(episode):
    return "shorts" in [part.lower() for part in episode.parts]


def norm(word):
    return re.sub(r"[^a-z0-9]", "", word.lower())


def group_words(tokens):
    """Kokoro tokens (words and punctuation, each with start/end seconds) -> script words.
    A word ends where the token is followed by a space, so "seventy-seven," stays one word."""
    words, text, start, end = [], "", None, None
    for tk_text, space, st, en in tokens:
        text += tk_text
        if st is not None and start is None:
            start = st
        if en is not None:
            end = en
        if space and text.strip():
            words.append([text.strip(), start, end])
            text, start, end = "", None, None
    if text.strip():
        words.append([text.strip(), start, end])
    return words


def to_numpy(audio):
    if hasattr(audio, "detach"):
        audio = audio.detach().cpu().numpy()
    return np.asarray(audio, dtype=np.float32).reshape(-1)


def mmss(seconds):
    return f"{int(seconds // 60)}:{int(round(seconds % 60)):02d}"


def main():
    ap = argparse.ArgumentParser(description="Make Newt's voiceover from an episode's script.txt")
    ap.add_argument("episode", help="episode folder, e.g. episodes/E04-wow-signal")
    ap.add_argument("--recipe", default=str(DEFAULT_RECIPE), help="voice recipe JSON")
    ap.add_argument("--out", default=None, help="output WAV (default: <episode>/voice.wav)")
    ap.add_argument("--force", action="store_true", help="skip the safety self-check gate")
    ap.add_argument("--timings", action="store_true",
                    help="also write timing.json for a full episode (always written for a Short)")
    args = ap.parse_args()

    episode = Path(args.episode).resolve()
    script = episode / "script.txt"
    if not script.exists():
        sys.exit(f"STOP: no script.txt in {episode}")
    if not args.force and not is_approved(episode):
        sys.exit("STOP: no passed safety self-check for this script. It's recorded as "
                 "'- [x] Safety check passed' in review.md (CLAUDE.md, Workflow).")

    recipe = json.loads(Path(args.recipe).read_text(encoding="utf-8"))
    mix, speed = recipe["mix"], float(recipe.get("speed", 1.0))
    pitch = float(recipe.get("pitch_semitones", 0.0))
    pron_file = episode / "pronunciations.json"
    pron = json.loads(pron_file.read_text(encoding="utf-8")) if pron_file.exists() else {}

    short = is_short(episode)
    para_gap = SHORT_GAP if short else PARA_GAP
    paras = read_script(script)
    if not paras:
        sys.exit("STOP: script.txt has no spoken paragraphs.")
    words = sum(len(p.split()) for p, _ in paras)
    print(f"Recipe {recipe.get('name', '?')}: {mix}, speed {speed}, pitch {pitch:+}")
    print(f"{len(paras)} paragraphs, {words} words. Loading Kokoro "
          "(the first run downloads the voice model, allow a few minutes)...", flush=True)

    try:
        from kokoro import KPipeline
    except ImportError:
        sys.exit("STOP: Kokoro isn't installed in this Python. Run it with "
                 "tools\\voice\\.venv\\Scripts\\python (see tools/voice/README.md).")

    pipe = KPipeline(lang_code=recipe.get("lang_code", "b"), repo_id="hexgrad/Kokoro-82M")
    total = sum(mix.values())
    voice = sum(pipe.load_voice(v) * (w / total) for v, w in mix.items())

    pieces, rows, timed = [], [], []
    cursor = 0  # samples written so far
    missing_ts = 0
    for i, (text, new_chapter) in enumerate(paras, 1):
        chunks, tokens, offset = [], [], 0.0
        for result in pipe(apply_pronunciations(text, pron), voice=voice, speed=speed):
            a = result[2] if isinstance(result, tuple) else getattr(result, "audio", None)
            if a is None:
                continue
            a = to_numpy(a)
            for tk in (getattr(result, "tokens", None) or []):
                st, en = getattr(tk, "start_ts", None), getattr(tk, "end_ts", None)
                if st is None:
                    missing_ts += 1
                tokens.append((tk.text, getattr(tk, "whitespace", " "),
                               None if st is None else offset + st,
                               None if en is None else offset + en))
            if tokens and not tokens[-1][1]:
                tokens[-1] = (tokens[-1][0], " ") + tokens[-1][2:]  # a chunk always ends a word
            offset += len(a) / SR
            chunks.append(a)
        if not chunks:
            sys.exit(f"STOP: paragraph {i} produced no audio: {text[:60]}")
        audio = np.concatenate(chunks)
        if pieces:
            gap = CHAPTER_GAP if new_chapter else para_gap
            pieces.append(np.zeros(int(gap * SR), dtype=np.float32))
            cursor += int(gap * SR)
        para_start = cursor / SR
        pieces.append(audio)
        cursor += len(audio)
        timed.append((i, text, para_start, len(audio) / SR, group_words(tokens)))
        secs = len(audio) / SR
        rows.append((i, secs, len(text.split()), text))
        print(f"[{i:>2}/{len(paras)}] {secs:5.1f}s  {text[:60]}", flush=True)

    full = np.concatenate(pieces)
    if pitch:
        try:
            import librosa
        except ImportError:
            sys.exit("STOP: the recipe asks for a pitch shift but librosa isn't installed.")
        full = librosa.effects.pitch_shift(full, sr=SR, n_steps=pitch).astype(np.float32)

    out = Path(args.out) if args.out else episode / "voice.wav"
    pcm = (np.clip(full, -1.0, 1.0) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())

    length = len(full) / SR
    speech = sum(r[1] for r in rows)
    wpm = words / (speech / 60)
    timing_note = write_timings(episode, timed, length, words) if (short or args.timings) else ""
    if short:
        if length > SHORT_MAX:
            verdict = f"LONG for a Short: over {SHORT_MAX} s. Trim the script or try speed 0.95."
        elif length < SHORT_MIN:
            verdict = f"Under {SHORT_MIN} s: short for a Short, but fine if the story is complete."
        else:
            verdict = f"OK: inside the {SHORT_MIN}-{SHORT_MAX} s Short target."
    elif length > TARGET_MAX:
        verdict = f"LONG: over {mmss(TARGET_MAX)}. Trim the script (see the review sheet) or try speed 0.95."
    elif length < TARGET_MIN:
        verdict = "Under 6:00. That's fine: the brief says never pad."
    else:
        verdict = "OK: inside the 6-7 minute target."

    name = f"{episode.parent.parent.name}/shorts/{episode.name}" if short else episode.name
    lines = [f"Voiceover report: {name}",
             f"Recipe: {recipe.get('name', '?')} {mix} speed {speed} pitch {pitch:+}",
             f"Length: {mmss(length)} ({length:.1f} s), {words} words, {wpm:.0f} words/min while speaking",
             f"Verdict: {verdict}",
             "Note: silent chapter cards are added later by the video engine." if not short
             else "Note: the Short's end card (about 2 s) is added by Remotion.",
             "", "Seconds per paragraph (longest first, for trimming):"]
    lines += [f"  #{i:>2}  {s:5.1f}s  {n:>3} words  {t[:70]}"
              for i, s, n, t in sorted(rows, key=lambda r: -r[1])]
    (episode / "voice-report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"\nSaved {out}")
    print(f"Length {mmss(length)} at {wpm:.0f} words/min. {verdict}")
    print(f"Report: {episode / 'voice-report.txt'}")
    if timing_note:
        print(timing_note)
    if missing_ts:
        print(f"Note: {missing_ts} tokens had no time from Kokoro (punctuation usually; harmless).")


def write_timings(episode, timed, length, script_words):
    """timing.json in the same layout as the ReachMora aligner, so either can feed the captions."""
    sentences, n_words = [], 0
    for i, text, para_start, para_len, words in timed:
        out, last_end = [], 0.0
        for w, st, en in words:
            st = last_end if st is None else st
            en = st + 0.25 if en is None else en
            out.append({"w": w, "n": norm(w), "t": round(para_start + st, 3), "e": round(para_start + max(en, st + 0.05), 3)})
            last_end = en
        n_words += len(out)
        sentences.append({"i": i - 1, "text": text, "start": out[0]["t"] if out else round(para_start, 3),
                          "end": out[-1]["e"] if out else round(para_start + para_len, 3), "words": out})
    if n_words == 0:
        return ("WARNING: Kokoro gave no word timings, so no timing.json was written. Make one with the "
                "ReachMora aligner instead (see remotion/README.md).")
    data = {"duration": round(length, 3), "method": "kokoro", "matched": 1.0, "sentences": sentences}
    (episode / "timing.json").write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    check = "" if n_words == script_words else (
        f" (script has {script_words} words, timings have {n_words}: check the captions in the Studio)")
    return f"Word timings: {episode / 'timing.json'}, {n_words} words{check}"


if __name__ == "__main__":
    main()
