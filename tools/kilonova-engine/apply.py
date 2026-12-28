"""Apply Kilonova's changes to the local ReachMora engine copy in tools/reachmora.

The engine itself isn't in Git (no license file), so our changes live here and are
re-applied with this script. Safe to run any number of times.

Run from the repo root with the engine's Python:
    tools\\reachmora\\.venv\\Scripts\\python tools\\kilonova-engine\\apply.py          apply changes
    tools\\reachmora\\.venv\\Scripts\\python tools\\kilonova-engine\\apply.py --test   apply, then render the Newt test sheet

Changes:
  1. Newt as a cast member ("kind": "newt"), drawn from assets/mascot/png (engine/newt.py)
  2. Kilonova palette: ink #141413; label lime -> beam gold #F6D77A; cream -> paper #EDE7DA;
     gold -> forged gold #E8B84A; sky -> glow blue #9CC8FF; new colour names
     neutron, glow, forged, beam, paper, space, ink
  3. Flight scenes and aircraft icons ("kind": "flight"), from flight.py
  4. Bronze gears and dials ("kind": "gears"), from gears.py
  5. Video tapes and recorders ("kind": "tapes"), from tapes.py
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
SKILL = REPO / "tools" / "reachmora"
ENGINE = SKILL / "engine"
SPRITES = REPO / "assets" / "mascot" / "png"
EXPRESSIONS = ("calm", "insight", "curious", "thinking", "surprised", "pointing")
TEST = REPO / "episodes" / "_engine-test"
SOURCE_EP = REPO / "episodes" / "E04-wow-signal"

PATCHES = {
    "kit.py": [
        ("INK = (24, 22, 27); LW = 6.0",
         "INK = (20, 20, 19); LW = 6.0  # kilonova: brand ink #141413"),
        ("GOLD = '#F2C14E'; RED = '#C8242C'; LIME = '#B8F04A'; CREAM = '#FFF6DC'; SKY = '#7FC8F8'; PINK = '#FF6FA0'",
         "GOLD = '#E8B84A'; RED = '#C8242C'; LIME = '#F6D77A'; CREAM = '#EDE7DA'; SKY = '#9CC8FF'; PINK = '#FF6FA0'"
         "  # kilonova: forged gold, beam gold (was lime), paper (was cream), glow blue"),
        ("NAMED = dict(lime=LIME, cream=CREAM, red=RED, gold=GOLD, sky=SKY, pink=PINK, white='#FFFFFF', green='#5FCB72', orange='#FF9A3C')",
         "NAMED = dict(lime=LIME, cream=CREAM, red=RED, gold=GOLD, sky=SKY, pink=PINK, white='#FFFFFF', green='#5FCB72', orange='#FF9A3C')\n"
         "NAMED.update(neutron='#CFE3FF', glow='#9CC8FF', forged='#E8B84A', beam='#F6D77A', paper='#EDE7DA', space='#0F1222', ink='#141413')"
         "  # kilonova: brand colours"),
    ],
    "shots.py": [
        ("from .fx import poplabel, stamp, tag, lower_third, typed, ring, bubble, number_badge",
         "from .fx import poplabel, stamp, tag, lower_third, typed, ring, bubble, number_badge\n"
         "from . import newt as NEWT  # kilonova: mascot"),
        ("    def draw(self, c, t):\n        st, prev, tb = self.state(t); t0, t1 = self.sh.t0, self.sh.t1",
         "    def draw(self, c, t):\n"
         "        if self.look.get(\"kind\") == \"newt\": return NEWT.actor_draw(self, c, t)  # kilonova: mascot\n"
         "        st, prev, tb = self.state(t); t0, t1 = self.sh.t0, self.sh.t1"),
        ("             counter=Counter, icon=Icon, list=ListItem, versus=Versus, crowd=Crowd)",
         "             counter=Counter, icon=Icon, list=ListItem, versus=Versus, crowd=Crowd)\n"
         "from . import flight as FLIGHT  # kilonova: flight scenes\n"
         "KINDS[\"flight\"] = FLIGHT.make_kind(Shot, Actor)"),
        ("KINDS[\"flight\"] = FLIGHT.make_kind(Shot, Actor)",
         "KINDS[\"flight\"] = FLIGHT.make_kind(Shot, Actor)\n"
         "from . import gears as GEARS  # kilonova: bronze gears and dials\n"
         "KINDS[\"gears\"] = GEARS.make_kind(Shot, Actor)"),
        ("KINDS[\"gears\"] = GEARS.make_kind(Shot, Actor)",
         "KINDS[\"gears\"] = GEARS.make_kind(Shot, Actor)\n"
         "from . import tapes as TAPES  # kilonova: video tapes and recorders\n"
         "KINDS[\"tapes\"] = TAPES.make_kind(Shot, Actor)"),
    ],
}


def stop(msg):
    sys.exit(f"STOP: {msg}")


def patch(name, pairs):
    path = ENGINE / name
    text = path.read_text(encoding="utf-8")
    done = 0
    for old, new in pairs:
        if new in text:
            continue
        if text.count(old) != 1:
            stop(f"{name} isn't the engine version this script expects (couldn't find: {old[:70]}...).")
        text = text.replace(old, new); done += 1
    if done:
        path.write_text(text, encoding="utf-8")
    return done


def apply():
    if not ENGINE.is_dir():
        stop(f"no engine at {ENGINE}")
    missing = [e for e in EXPRESSIONS if not (SPRITES / f"newt-{e}.png").exists()]
    if missing:
        stop(f"Newt drawings missing in {SPRITES}: {', '.join(missing)}")
    for name in ("newt.py", "flight.py", "gears.py", "tapes.py"):
        shutil.copy2(HERE / name, ENGINE / name)
        print(f"{name:<9} installed")
    for name, pairs in PATCHES.items():
        n = patch(name, pairs)
        print(f"{name:<9} {'patched (' + str(n) + ' changes)' if n else 'already up to date'}")


def test():
    for f in ("script.txt", "timing.json", "voice.wav"):
        if not (SOURCE_EP / f).exists():
            stop(f"the test borrows {f} from {SOURCE_EP}, and it's missing (run the voiceover and 'engine align' first)")
    TEST.mkdir(parents=True, exist_ok=True)
    for f in ("script.txt", "timing.json", "voice.wav"):
        shutil.copy2(SOURCE_EP / f, TEST / f)
    shutil.copy2(HERE / "newt-test.story.json", TEST / "story.json")
    print(f"\nRendering the test sheet in {TEST} (about a minute)...", flush=True)
    r = subprocess.run([sys.executable, "-m", "engine", "stills", str(TEST)], cwd=str(SKILL))
    if r.returncode:
        stop("the test render failed; see the error above")
    print("\nTest sheet:", TEST / "work" / "sheet_1.jpg")


if __name__ == "__main__":
    apply()
    if "--test" in sys.argv:
        test()
