# The weekly loop: how to make one episode, start to finish

This is the whole recipe. Follow it in order, without stopping for approval. The creator reviews finished videos and does all the uploading.

**Read first:** `CLAUDE.md` (safety, writing, authorship) and `docs/channel-brief.md`. They win over anything here.

**Save as you go.** A run can be cut off by a usage limit, and the next run starts from a fresh copy of the repo. So:
- Work on a branch called `work/<episode folder>`, e.g. `work/E03-antikythera`. Never use a branch name with an AI name in it.
- Commit and push that branch after every numbered stage below. Branch pushes don't start a render.
- Section 8 moves the finished episode to `main`, which does start the render.

## 0. Should I make one now?

1. Get the latest `main` of `github.com/generalfrazer/Kilonova`.
2. Open `docs/episodes.md`. If an episode is `rendering`, do section 9 for it first. That only takes a few minutes, so then carry on with the steps below in the same run.
3. If 4 episodes are `ready`, stop and tell the creator the buffer is full.
4. Pick the episode. If one that `main`'s board shows as `queued` or `writing` has a `work/...` branch, finish it from where it stopped. Otherwise take the first `queued` one. Ignore the `work/...` branch of an episode that `main` shows as `rendering`, `ready` or `published`: that work is finished and the branch is a leftover.
5. If fewer than 3 are `queued` afterward, add new ideas that pass every safety rule, alternating headline (H) and evergreen (E) stories, and list them in your message to the creator.

## 1. Research → `research.md`

- 20 to 40 facts in a table: `F1, F2, ...`, the fact, how solid it is (solid / varies / disputed), and links. Copy the layout of `episodes/E02-concorde/research.md`.
- Open the sources; don't rely on memory. Prefer official bodies, museums, papers and long-standing newspapers. Two sources for any number that goes on screen.
- Search the last 60 days for news on the topic. Laws, prices, records and "nobody has ever" claims go out of date.
- Write down what is disputed, and both sides.

## 2. Script → `script.txt`

- About 950 to 1,010 words, one paragraph per line. `# ` lines are silent chapter cards (3 or 4).
- **Numbers as words**, for the voice: "nineteen seventy-three", "two thousand and three". Metric first, then imperial.
- Shape: a surprising first line, what the story is, chapters that each answer one question, an honest ending, then one line teasing the next episode on the board ("Next time, ...").
- Newt introduces himself once and stays calm and dry. No jokes near deaths.
- Do the arithmetic on every comparison. If the screen shows two numbers and the voice says "twice", it must be twice.
- Don't go further than the source: "executives doubted it would be profitable" is not "it could never make money".

## 3. Two or three Shorts → `shorts/S1`, `S2`, (`S3`)

- `script.txt`: 110 to 130 words, one complete answer, no cliffhanger. The last line points to the full story on the channel.
- `short.json`: the storyboard. Format and visual types are in `remotion/README.md`; examples in `episodes/E02-concorde/shorts` and `episodes/E04-wow-signal/shorts`. End on `endcard`. Title of about 40 characters or fewer.
- Add each Short to `remotion/src/shorts.json`.

## 4. Safety check → `review.md` (one for the episode, one in each Short's folder)

1. Check every spoken and on-screen line against the 12 rules and `research.md`.
2. Have a **separate reviewer that hasn't seen the drafting** check the script, storyboard text, Shorts, titles and descriptions, strictly. Fix what it finds, then have it check again.
3. Write down what was checked and what changed, then add `- [x] Safety check passed: ...`. The voice won't run without that line. Never tick it before the check is done.

If a story can't pass, drop it, note why on the board, and take the next one.

## 5. Storyboard → `story.json`

- Setup, once per session (Python 3.12):
  `pip install -r tools/cloud/requirements-video.txt`, then `python tools/cloud/fetch_engine.py`, then `python tools/kilonova-engine/apply.py`. FFmpeg is needed too.
- Format: `tools/reachmora/references/story-format.md` (appears after the setup). Kilonova's additions: `tools/kilonova-engine/README.md` and the top of `flight.py`.
- `"cast": {"newt": {"kind": "newt"}}`. Prefer Newt, objects and diagrams over human puppets.
- 45 to 75 shots covering every sentence once, in order. Never the same kind of shot three times running. Every number on screen, 1 to 5 words per label.
- **Give each story its own look** (rule 9): its own main objects, sets and colors. If it needs a drawing the engine lacks, add a small module next to `flight.py`, install it in `apply.py`, and draw it from scratch: no logos, no copies of photos or artworks.
- Accidents and deaths: the quiet `card` scene. No Newt, stamps, pops or booms.

## 6. Thumbnails → three for the full video, one for each Short

- **Full video:** `thumbnail.json`, `thumbnail-2.json` and `thumbnail-3.json`, for YouTube's Dynamic Thumbnails. Three different ideas, not one picture in three colors: for example a question, the main object up close, and a number or contrast. Put the strongest in `thumbnail.json`, because it's the default. All three must fit the one title. Rules: CLAUDE.md, "Full-video thumbnails".
- **Each Short:** one `thumbnail.json` in its folder.
- 2 to 5 big words, honest, no logos. Check the words against `research.md` and the 12 rules, and note it in `review.md`.
- The format is at the top of `tools/cloud/thumbnails.py`. GitHub draws the pictures.

## 7. Upload package → `upload-package.md`

Copy the layout of `episodes/E02-concorde/upload-package.md`: titles, descriptions, sources, tags and settings for the video and each Short, and the three thumbnails in order. Under "Chapters", put `{{CHAPTERS}}`; the real times are filled in on GitHub.

## 8. Check, look, push

1. `python tools/cloud/check_episode.py <folder>`. Fix every PROBLEM.
2. **Look at every picture** in `cloud-out/check/`: overlapping or cut-off words, empty shots, anything the script doesn't support. Fix and repeat.
3. On the board, set the episode to `rendering`.
4. Merge the work branch into `main` as one commit, push `main`, then delete the work branch. If you aren't allowed to delete it, leave it: it's harmless, and the creator doesn't need to do anything about it.
   - Use the creator's own Git name and email, as in `git log -1`. No co-author lines, "generated with" lines, session links or AI names, in any commit (CLAUDE.md, Authorship). Check with `git log -1 --format=full` before pushing.
   - Only touch the episode's own folder, `remotion/src/shorts.json`, `docs/episodes.md`, and new drawing code if the story needed it. Never force-push, and never change the safety rules, the voice or the workflow.
   - The push starts the voice, video, Shorts and thumbnails on GitHub (about 30 minutes).
5. **If you can't push,** don't look for a way around it. Give the creator one zip of the changed files with their folders, and the PowerShell commands to add, commit and push it, one per line.

## 9. Finish

1. If you can't see the GitHub run or can't wait for it, leave the board at `rendering` and stop here; the next run finishes this section. When the run ends, set the board to `ready` (that change alone doesn't start another render). If it failed, read the summary, fix the cause and push again, at most twice; then ask the creator.
2. Send the creator one short message: the title, a link to the Releases page, how long the video is, anything to check before publishing, any new ideas added to the board, and how many episodes are `ready`.

**Never:** upload or publish anywhere, press "Publish release", delete a release, or share a draft.
