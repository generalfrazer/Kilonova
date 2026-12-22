#!/usr/bin/env python3
"""Download the ReachMora video engine into tools/reachmora (cloud runs only).

The engine has no license file, so it isn't stored in this public repo. This script downloads
the exact version the channel already uses and stops if the file differs by a single byte.
If tools/reachmora/engine already exists (as on the creator's PC), it does nothing.

If the download address ever stops working: put a copy of the same zip somewhere private and
set ENGINE_URL to its address. The fingerprint check below still applies.
"""
import hashlib
import io
import os
import sys
import urllib.request
import zipfile
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent / "reachmora"
URL = os.environ.get("ENGINE_URL") or (
    "https://raw.githubusercontent.com/kataicollapporom-afk/reachmora-video/"
    "6bce7d8bf7105c5d8680e2cf4c4dc671c4473c30/reachmora-2d-longform.zip")
SHA256 = "738d8f7114afafa788a8aea0f2bf84ba072d27c1f9c19d426c5e482abe849ab3"
TOP = "reachmora-2d-longform/"


def main():
    if (DEST / "engine" / "__main__.py").exists():
        print(f"engine already in {DEST}")
        return
    print("downloading the video engine...", flush=True)
    try:
        data = urllib.request.urlopen(URL, timeout=120).read()
    except OSError as e:
        sys.exit(f"STOP: couldn't download the video engine ({e}). See the note at the top of fetch_engine.py.")
    if hashlib.sha256(data).hexdigest() != SHA256:
        sys.exit("STOP: the downloaded engine isn't the version we checked. Nothing was installed.")
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        for info in z.infolist():
            name = info.filename
            if info.is_dir() or not name.startswith(TOP):
                continue
            out = (DEST / name[len(TOP):]).resolve()
            if DEST.resolve() not in out.parents:
                sys.exit(f"STOP: unexpected path in the zip: {name}")
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_bytes(z.read(info))
    print(f"engine installed in {DEST}")


if __name__ == "__main__":
    main()
