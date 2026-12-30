# Making episodes on GitHub

GitHub's machines make the voice, full video and Shorts, so the PC can stay off. The workflow is `.github/workflows/make-episode.yml`; the work happens in `make_episode.py`.

## When it runs

- **By itself**, when a `script.txt`, `story.json`, `short.json` or `pronunciations.json` changes on `main`.
- **By hand:** GitHub → **Actions** → **Make episode** → **Run workflow** → type the episode folder name.

It makes whatever the episode has the ingredients for: a script gives the voice and word timings; adding `story.json` gives the full video; a Short's `short.json` (plus its line in `remotion/src/shorts.json`) gives that Short.

A script without `- [x] Safety check passed` in its `review.md` is refused.

## Where the results go

GitHub → **Releases** → the newest **Draft**. Only people who can edit this repo see drafts. **Don't press "Publish release"**: this repo is public, so that would let anyone download the unreleased video.

Each draft holds the videos, voices, word timings, contact sheets and a summary with any warnings.

If the episode has `thumbnail.json` files and an `upload-package.md`, the draft also holds the thumbnails (three for the full video, one per Short) and the package with the real chapter times filled in.

## Checking an episode before pushing

`python tools/cloud/check_episode.py E03-antikythera` checks lengths, cues, the safety tick and credits, and draws contact sheets into `cloud-out/check/`. The full recipe is in `docs/episode-loop.md`.

## Pausing

Actions → Make episode → **⋯** → **Disable workflow**. Enable it the same way.

## Good to know

- The ReachMora engine has no license file, so it isn't stored here. `fetch_engine.py` downloads the exact version we use and checks its fingerprint. If that download disappears, see the note at the top of that file.
- Package versions are pinned in the two `requirements-*.txt` files to match the PC.
- To force fresh voice and speech models, change `models-v1` in the workflow to `models-v2`.
