#!/usr/bin/env python3
"""Make everything an episode has the ingredients for: voices, full video, Shorts.

GitHub runs this (.github/workflows/make-episode.yml). From the repo root:
    python3 tools/cloud/make_episode.py E02-concorde

What it makes depends on what is in episodes/<episode>/:
    script.txt                          -> voice + word timings
    script.txt + story.json             -> also the full video
    shorts/S*/script.txt                -> that Short's voice + word timings
    shorts/S*/script.txt + short.json   -> also that Short's video (it must be in remotion/src/shorts.json)
    thumbnail.json (episode or Short)   -> that thumbnail; thumbnail-2.json and -3.json -> the full video's other two
    upload-package.md                   -> copied, with {{CHAPTERS}} replaced by the real chapter times

The voice script still refuses any script without a passed safety check.
Finished files are gathered in cloud-out/, with a plain-English summary.md.

Environment: VOICE_PYTHON and VIDEO_PYTHON are the two Python environments;
RES=720 makes a faster draft; REUSE_VOICE=1 keeps voices that already exist (for tests).
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
OUT = REPO / "cloud-out"
VOICE_PY = os.environ.get("VOICE_PYTHON", sys.executable)
VIDEO_PY = os.environ.get("VIDEO_PYTHON", sys.executable)
RES = os.environ.get("RES") or "1080"
ENGINE = REPO / "tools" / "reachmora"
notes = []


def note(text):
    notes.append(text)
    print(f"\n>>> {text}", flush=True)


def write_summary(name, status):
    OUT.mkdir(exist_ok=True)
    (OUT / "summary.md").write_text("\n".join([f"## {name}: {status}", ""] + [f"- {n}" for n in notes]) + "\n",
                                    encoding="utf-8")


def run(cmd, cwd=REPO, tries=1, capture=False):
    """Run a command, echoing its output. Retries help with flaky downloads."""
    for attempt in range(1, tries + 1):
        print("\n$ " + " ".join(str(c) for c in cmd), flush=True)
        p = subprocess.Popen([str(c) for c in cmd], cwd=str(cwd), stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
        lines = []
        for line in p.stdout:
            print(line, end="", flush=True)
            lines.append(line)
        if p.wait() == 0:
            return "".join(lines) if capture else None
        if attempt < tries and not any(l.startswith("STOP:") for l in lines):
            print(f"failed, trying again ({attempt}/{tries - 1})...", flush=True)
            time.sleep(20)
        else:
            break
    said = [l.strip() for l in lines if l.strip()]
    # The most useful line: our own STOP message, else the first error, else the last line.
    reason = next((l for l in said if l.startswith("STOP:")), None) or next(
        (l for l in said if re.match(r"(\w*Error|ERROR|SKIP)\b", l)), said[-1] if said else "no message")
    raise RuntimeError(f"{Path(str(cmd[0])).name} {' '.join(str(c) for c in cmd[1:3])} failed: {reason[:300]}")


def seconds(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out)


def mmss(s):
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def keep(src, name):
    OUT.mkdir(exist_ok=True)
    shutil.copy2(src, OUT / name)


def make_voice(folder, label):
    if not (os.environ.get("REUSE_VOICE") and (folder / "voice.wav").exists()):
        run([VOICE_PY, "tools/voice/make_voiceover.py", folder.relative_to(REPO)], tries=3)
    keep(folder / "voice.wav", f"{label}-voice.wav")
    report = folder / "voice-report.txt"
    if report.exists():
        keep(report, f"{label}-voice-report.txt")
        verdict = re.search(r"^Verdict: (.*)$", report.read_text(encoding="utf-8"), re.M)
        note(f"{label} voice: {mmss(seconds(folder / 'voice.wav'))}. {verdict.group(1) if verdict else ''}")


def engine(command, ep, *extra):
    return run([VIDEO_PY, "-m", "engine", command, ep, *extra], cwd=ENGINE, capture=True)


def make_thumbnails(ep, label):
    specs = [(ep / f"{stem}.json", label) for stem in ("thumbnail", "thumbnail-2", "thumbnail-3")] + [
        (p, f"{label}-{p.parent.name}") for p in sorted(ep.glob("shorts/*/thumbnail.json"))]
    specs = [(p, name) for p, name in specs if p.exists()]
    if specs:
        run([VIDEO_PY, "tools/cloud/thumbnails.py", ep.name])
        for p, name in specs:
            keep(p.with_suffix(".png"), f"{name}-{p.stem}.png")
        note(f"{label} thumbnails: {len(specs)} drawn")


def make_full_video(ep, label):
    run([sys.executable, "tools/cloud/fetch_engine.py"], tries=3)
    run([VIDEO_PY, "tools/kilonova-engine/apply.py"])
    make_thumbnails(ep, label)
    if not (os.environ.get("REUSE_VOICE") and (ep / "timing.json").exists()):
        out = engine("align", ep)
        if "method=fallback" in out:
            raise RuntimeError("the speech model is missing, so word timing would only be a guess")
    timing = json.loads((ep / "timing.json").read_text(encoding="utf-8"))
    keep(ep / "timing.json", f"{label}-timing.json")
    note(f"{label} word timing: {timing['matched']:.0%} of words matched (85% or more is normal)")
    if not (ep / "story.json").exists():
        note(f"{label} full video: not made yet, because there's no story.json (storyboard)")
        return
    plan = engine("plan", ep)
    warnings = [l[9:].strip() for l in plan.splitlines() if l.startswith("WARNING:")]
    for w in warnings:
        note(f"{label} storyboard warning: {w}")
    shots = json.loads((ep / "story.json").read_text(encoding="utf-8"))["shots"]
    starts = {int(k): float(t) for k, t in re.findall(r"^#\s*(\d+) \w+\s+(?:[a-z]\S*\s+)?([\d.]+)-", plan, re.M)}
    # A chapter starts at every silent title card, or at any shot with a "chapter" name.
    names = {k: s.get("chapter") or (s["text"].capitalize() if s["kind"] == "title" and not s.get("s") else None)
             for k, s in enumerate(shots)}
    chapters = ["0:00 Intro"] + [f"{int(starts[k] // 60)}:{int(starts[k] % 60):02d} {n}"
                                for k, n in names.items() if n and k in starts]
    if len(chapters) > 1:
        note(f"{label} chapters for the description: " + " | ".join(chapters))
    package = ep / "upload-package.md"
    if package.exists():
        OUT.mkdir(exist_ok=True)
        (OUT / f"{label}-upload-package.md").write_text(
            package.read_text(encoding="utf-8").replace("{{CHAPTERS}}", "\n".join(chapters)), encoding="utf-8")
    engine("stills", ep)
    for sheet in sorted((ep / "work").glob("sheet_*.jpg")):
        keep(sheet, f"{label}-{sheet.name}")
    engine("render", ep, "--res", RES)
    engine("audio", ep, "--res", RES)
    engine("final", ep, "--res", RES)
    videos = sorted((ep / "out").glob("*.mp4"), key=lambda p: p.stat().st_mtime)
    if not videos:
        raise RuntimeError("the engine finished but wrote no MP4")
    keep(videos[-1], f"{label}-{videos[-1].name}")
    note(f"{label} full video: {mmss(seconds(videos[-1]))} at {RES}p")


def make_shorts(ep, label, folders):
    listed = {s["folder"]: s["id"] for s in
              json.loads((REPO / "remotion" / "src" / "shorts.json").read_text(encoding="utf-8"))}
    ready = []
    for f in folders:
        if not (f / "short.json").exists():
            note(f"{label}-{f.name} video: not made yet, because there's no short.json (storyboard)")
        elif f"{ep.name}/shorts/{f.name}" not in listed:
            raise RuntimeError(f"{f.name} has a storyboard but isn't listed in remotion/src/shorts.json")
        else:
            ready.append((f, listed[f"{ep.name}/shorts/{f.name}"]))
    if not ready:
        return
    remotion = REPO / "remotion"
    npm = shutil.which("npm") or "npm"
    if not (remotion / "node_modules" / "remotion").exists():
        run([npm, "ci", "--no-audit", "--no-fund"], cwd=remotion, tries=3)
    for f, sid in ready:
        run([npm, "run", "render", "--", sid], cwd=remotion)
        video = f / "out" / f"{sid}.mp4"
        if not video.exists():
            raise RuntimeError(f"{sid} was skipped or failed; see the log above")
        keep(video, video.name)
        note(f"{sid} video: {mmss(seconds(video))}")


def main():
    if len(sys.argv) != 2 or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sys.argv[1]):
        sys.exit("STOP: give one episode folder name, e.g. E02-concorde")
    ep = REPO / "episodes" / sys.argv[1]
    if not (ep / "script.txt").exists():
        sys.exit(f"STOP: there's no episodes/{sys.argv[1]}/script.txt")
    label = ep.name.split("-")[0]
    shutil.rmtree(OUT, ignore_errors=True)
    folders = sorted(p.parent for p in ep.glob("shorts/*/script.txt"))
    failed = []
    # The full video and the Shorts are independent: one failing must not lose the other.
    for what, job in (("Full video", lambda: (make_voice(ep, label), make_full_video(ep, label))),
                      ("Shorts", lambda: ([make_voice(f, f"{label}-{f.name}") for f in folders],
                                          make_shorts(ep, label, folders)) if folders else None)):
        try:
            job()
        except (RuntimeError, OSError, subprocess.CalledProcessError, ValueError, KeyError) as e:
            failed.append(what)
            note(f"FAILED ({what}): {e}")
        write_summary(ep.name, "FAILED" if failed else "done")
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
