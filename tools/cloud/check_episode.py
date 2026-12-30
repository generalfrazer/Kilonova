#!/usr/bin/env python3
"""Check an episode before it is pushed. No voice needed: timings are estimated from the script.

    python tools/cloud/check_episode.py E03-antikythera       (with the video engine's Python)

It checks the files, lengths, safety tick, credits, storyboard cues and Shorts cues, then draws
the thumbnails and contact sheets into cloud-out/check/ so they can be looked at.
Prints PROBLEM lines (must fix) and LOOK lines (judge by eye). Exits with an error if anything must be fixed.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
CHECK = REPO / "cloud-out" / "check"
sys.path[:0] = [str(REPO / "tools" / "reachmora"), str(REPO / "tools" / "voice"), str(REPO / "tools" / "cloud")]
VISUALS = set(re.findall(r"^\s+(\w+): \w+,$", (REPO / "remotion/src/visuals/Stage.tsx").read_text(encoding="utf-8"), re.M))
problems, looks = [], []


def norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def spoken(path):
    return " ".join(l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip() and not l.strip().startswith("#"))


def check_script(path, name, low, high):
    text = spoken(path); n = len(text.split())
    if n > high: problems.append(f"{name}: {n} words, more than {high}. It will run too long; trim it")
    if n < low: looks.append(f"{name}: {n} words, short. Fine if the story is complete; never pad")
    if re.search(r"\d", text): problems.append(f"{name}: write numbers as words for the voice: {re.findall(r'[^ ]*[0-9][^ ]*', text)[:6]}")
    return text


def check_safety(folder, name):
    review = folder / "review.md"
    if not review.exists() or not re.search(r"-\s*\[[xX]\]\s*Safety check passed", review.read_text(encoding="utf-8")):
        problems.append(f"{name}: review.md has no '- [x] Safety check passed'")


def check_credits(ep):
    for f in sorted(ep.rglob("*")):
        if f.suffix in (".md", ".txt", ".json") and f.name != "research.md":
            for word in ("co-authored-by", "generated with", "claude", "anthropic"):
                for line in f.read_text(encoding="utf-8").lower().splitlines():
                    if word in line and "claude.md" not in line:
                        problems.append(f"{f.relative_to(REPO)}: mentions '{word}' (CLAUDE.md, Authorship)"); break


def estimate(ep, work):
    """Stand-in voice and timing.json at roughly Newt's pace, so the engine can plan and draw."""
    from engine.timing import norm as engine_norm, sentences
    t, out = 0.1, []
    for i, s in enumerate(sentences((ep / "script.txt").read_text(encoding="utf-8"))):
        start, words = t, []
        for w in s.split():
            if engine_norm(w):
                words.append(dict(w=w, n=engine_norm(w), t=round(t, 3))); t += max(.2, .11 + len(engine_norm(w)) * .057) + (.12 if w[-1] in ",;:" else 0)
        out.append(dict(i=i, text=s, start=round(start, 3), end=round(t, 3), words=words)); t += .42
    (work / "timing.json").write_text(json.dumps(dict(duration=round(t, 2), method="estimate", matched=1, sentences=out)), encoding="utf-8")
    with wave.open(str(work / "voice.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(8000); w.writeframes(b"\x40\x00\xc0\xff" * int(t * 4000))
    return t


def engine(*args):
    env = dict(os.environ, RM_NEWT=str(REPO / "assets/mascot/png"))
    p = subprocess.run([sys.executable, "-m", "engine", *map(str, args)], cwd=REPO / "tools/reachmora", env=env, capture_output=True, text=True, errors="replace")
    if p.returncode:
        problems.append("story.json: " + next((l for l in reversed((p.stdout + p.stderr).splitlines()) if l.strip()), "the engine failed")[:300])
    return p.stdout


def check_story(ep):
    work = CHECK / "story"; work.mkdir(parents=True)
    for f in ("script.txt", "story.json"): shutil.copy2(ep / f, work / f)
    seconds = estimate(ep, work)
    print(f"estimated voice: {int(seconds // 60)}:{int(seconds % 60):02d}")
    if seconds > 7 * 60 + 15: problems.append(f"script.txt: estimated at {seconds / 60:.1f} minutes, over 7:15. Trim it")
    plan = engine("plan", work)
    problems.extend("story.json: " + l[9:].strip() for l in plan.splitlines() if l.startswith("WARNING:"))
    for k, secs in re.findall(r"^#\s*(\d+) .*?\(\s*([\d.]+)s\)", plan, re.M):
        if float(secs) > 13: looks.append(f"shot {k} lasts about {float(secs):.0f} s: is enough happening?")
    if plan and not any(p.startswith("story.json") for p in problems):
        engine("stills", work, "--fracs", ".9")
        for s in sorted((work / "work").glob("sheet_*.jpg")): shutil.copy2(s, CHECK / s.name)


def check_short(ep, folder, listed):
    name = f"shorts/{folder.name}"
    for f in ("script.txt", "short.json", "thumbnail.json"):
        if not (folder / f).exists(): problems.append(f"{name}: {f} is missing")
    check_safety(folder, name)
    if f"{ep.name}/shorts/{folder.name}" not in listed: problems.append(f"{name}: not listed in remotion/src/shorts.json")
    if not (folder / "script.txt").exists() or not (folder / "short.json").exists(): return
    words = [norm(w) for w in check_script(folder / "script.txt", name, 60, 132).split()]
    spec = json.loads((folder / "short.json").read_text(encoding="utf-8"))

    def find(cue, start):  # the same matching rules as remotion/src/lib/timing.ts
        if cue in ("@start", "@end"): return start if cue == "@start" else len(words)
        toks = [t for t in map(norm, cue.split()) if t]
        for i in range(start, len(words) - len(toks) + 1):
            if toks and words[i:i + len(toks)] == toks: return i
        problems.append(f"{name}/short.json: cue '{cue}' isn't in the script at that point"); return start
    if not 0 < len(spec.get("title", "")) <= 42: problems.append(f"{name}: title must be about 40 characters or fewer")
    for track in ("newt", "visuals", "sources"):
        pos = 0
        for item in spec[track]:
            pos = find(item["at"], pos)
            if track == "visuals":
                if item["type"] not in VISUALS: problems.append(f"{name}: unknown visual '{item['type']}'. Known: {', '.join(sorted(VISUALS))}")
                for k, v in item.items():
                    if k.endswith("At") and isinstance(v, str): find(v, pos)
                    if isinstance(v, list): [find(x["at"], pos) for x in v if isinstance(x, dict) and "at" in x]
    if spec["visuals"][-1]["type"] != "endcard": looks.append(f"{name}: doesn't finish on the end card")


def main():
    from thumbnails import FULL_VIDEO, make
    if len(sys.argv) != 2 or not (REPO / "episodes" / sys.argv[1]).is_dir():
        sys.exit("STOP: give one episode folder name, e.g. E03-antikythera")
    ep = REPO / "episodes" / sys.argv[1]
    if not re.fullmatch(r"[A-Z]\d\d-[a-z0-9-]+", ep.name): problems.append("folder name should look like E03-antikythera")
    shutil.rmtree(CHECK, ignore_errors=True); CHECK.mkdir(parents=True)
    for f in ("research.md", "script.txt", "review.md", "story.json", *FULL_VIDEO, "upload-package.md"):
        if not (ep / f).exists(): problems.append(f"{f} is missing")
    words = [json.loads((ep / f).read_text(encoding="utf-8"))["lines"] for f in FULL_VIDEO if (ep / f).exists()]
    if len({norm("".join(w for w, _ in lines)) for lines in words}) < len(words):
        problems.append("two of the three thumbnails use the same words; each needs its own idea")
    check_safety(ep, "episode"); check_credits(ep)
    if (ep / "upload-package.md").exists() and "{{CHAPTERS}}" not in (ep / "upload-package.md").read_text(encoding="utf-8"):
        looks.append("upload-package.md has no {{CHAPTERS}} line, so chapter times won't be filled in")
    if (ep / "script.txt").exists(): check_script(ep / "script.txt", "script.txt", 780, 1030)
    if (ep / "script.txt").exists() and (ep / "story.json").exists(): check_story(ep)
    listed = {s["folder"] for s in json.loads((REPO / "remotion/src/shorts.json").read_text(encoding="utf-8"))}
    shorts = sorted(p for p in ep.glob("shorts/*") if p.is_dir())
    if not 2 <= len(shorts) <= 3: problems.append(f"{len(shorts)} Shorts; the brief asks for 2 or 3")
    for s in shorts: check_short(ep, s, listed)
    for png in make(ep): shutil.copy2(png, CHECK / f"{png.parent.name}-{png.name}")
    for l in looks: print("LOOK   ", l)
    for p in problems: print("PROBLEM", p)
    print(f"\n{len(problems)} problems. Now look at every picture in {CHECK.relative_to(REPO)}/" if not problems else f"\n{len(problems)} problems to fix.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
