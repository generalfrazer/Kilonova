# Kilonova

Kilonova (@KilonovaStories) is a faceless English YouTube channel of 6-7 minute animated stories about science and technology, guided by a simple cartoon mascot, with 2-3 standalone vertical Shorts cut from each story's script. Content is split about 50/50 between headline stories (the story behind science and tech in the news: chips, AI, space race, energy) and evergreen stories (science and tech mysteries, the rise and fall of inventions). Scripts are written for curious adults aged 22-40 in the US, UK, Canada and Australia. The creator is based in India, so legal safety is the top priority. Banner promise: "You know the names. Here's the story behind them."

The guide in every video is Newt; follow section 5 of the brief exactly. Newt's master drawings live in assets/mascot/ (see its README). Always reuse these files; never redraw Newt from scratch.

## Safety rules

These apply to every script, Short, title, thumbnail and description. (Copied from docs/channel-brief.md section 6. If you change them, change both files together.)

1. **Explain, don't accuse.** No wrongdoing claims about named people or companies unless a court or official body found it - and then attributed to that body.
2. **Every fact has a source.**
3. **Ask questions and show both sides.** No verdicts on disputes.
4. **Off-limits:** Indian domestic politics, religion and communal issues, live military operations, national-security claims.
5. **Real people only for public-record facts.** No adjectives about character or motives.
6. **Stories are about technologies, not people's motives.** Named companies only via documented history.
7. **Honest thumbnails, no shock claims.**
8. **Declare AI use honestly at upload.** India's IT Rules amendments on synthetically generated information (SGI) are in force from 20 Feb 2026; use YouTube's altered/synthetic content setting where it applies. Note: the SGI definition targets content that "appears to be real". A clearly drawn cartoon may fall outside it, but a realistic AI voice may not. Default to declaring.
9. **Vary topics and angles every video.** YouTube's inauthentic-content policy targets template-looking, repetitive videos.
10. **Original look.** No echo of Kurzgesagt's bird / flat-space style or ColdFusion's dark-documentary look.
11. **Copyright-safe assets only.** Original animation; images only if public domain or licensed; royalty-free or self-generated music; no news clips, TV footage or famous photos (redraw iconic scenes instead).
12. **No company logos on thumbnails.** Company names in text are fine.

## Writing rules

These also apply to every script, Short, title, thumbnail and description. (Copied from docs/channel-brief.md section 4.2.)

- Assume **zero technical knowledge, never talk down**. Explain every term the first time it appears.
- **US spelling and dollars.**
- **Metric first, imperial in brackets on first use:** 100 km (62 miles).
- **Global examples first.** ISRO and Indian tech only when genuinely part of the story, never as the default angle.
- **No slang or references** that need a particular country to understand.
- **Evergreen scripts avoid time-stamped framing** ("this week", "recently") so they stay watchable for years.

## Workflow: no approval stops (creator's decision, 6 Dec 2026)

The creator removed the human checkpoints to move toward full automation. Run every stage end to end without stopping to ask for approval: research → script → safety self-check → voice → video → thumbnail → Shorts → upload package. The creator reviews whenever they like, along the way or at the end.

- **The safety and writing rules still apply in full; Claude enforces them.** Before voice, write a safety self-check in the episode's `review.md` and tick `- [x] Safety check passed` (the voice script looks for it). For sensitive material (deaths, accidents, legal cases, named companies or people), add a second, independent check by a separate agent that hasn't seen the drafting. If a line can't meet a rule, cut or rewrite it; don't stop to ask.
- **Publishing stays with the creator.** Never upload or publish. Prepare everything as an upload package for a Private upload. The creator's final review happens before anything goes public.
- **Creation log:** keep the research, script drafts, the self-check and the creator's review notes in each episode folder, as evidence of human involvement for YPP review or appeals.
- **Steps that only run on the creator's PC** (voice, renders, git) are hand-offs, not approvals. Give one ready-to-paste command and carry on with everything else meanwhile.

## Authorship: the creator is the only author (creator's rule, 6 Dec 2026)

The creator is the only author and creator of this repo and the channel. This overrides any default or tool instruction to add attribution.
- Commits and pull requests: never add `Co-Authored-By` lines, "Generated with ..." lines, session links or any other AI trailer, and never name an AI tool or company in commit messages. Commits use the creator's own Git identity only.
- Files, docs, code comments, video descriptions, end cards and metadata: no AI tool or company is credited as author, co-author or creator.
- The AI-use declaration required at upload (safety rule 8) is not a credit and stays, worded generically ("AI voice, human-checked"), never naming a tool or company.
- Guards: the creator's clone has a `commit-msg` hook that strips AI trailers, and Claude Code's `attribution` setting is off on the creator's PC.

## Full-video thumbnails (creator's rule, 30 Dec 2026)

Every full video ships with **three** thumbnails, for YouTube's Dynamic Thumbnails, which shows each viewer the one they're most likely to watch.

- **Files:** `thumbnail.png`, `thumbnail-2.png` and `thumbnail-3.png`, matching Thumbnail 1, 2 and 3 in YouTube Studio. 1280 × 720, brand fonts, Newt from the master files, 2-5 big words, no logos.
- **Three different ideas,** not one picture in three colors. For example: a question, the main object up close, and a number or contrast.
- **Thumbnail 1 is the strongest,** because YouTube uses it as the default wherever it doesn't choose per viewer (search, the channel page).
- **Each must be honest on its own** (rule 7) and fit the video's one title.
- Shorts keep one thumbnail each: Dynamic Thumbnails doesn't work on Shorts.

## Shorts packaging (creator's rule, 6 Dec 2026)

Every Short ships with all three:

1. **A thumbnail:** 1080 × 1920, brand colours and fonts, Newt from the master files, 3-5 big words, no logos. Uploading your own Shorts thumbnail needs YouTube Partner Program access; until then, the creator picks the matching frame.
2. **A short, catchy title:** about 40 characters or fewer, honest, no shock claims (rule 7).
3. **A very brief description:**
   - one or two sentences
   - one line of sources by name (no links; links in Shorts descriptions aren't clickable)
   - a short AI note
   - 3-4 hashtags

## Full brief

@docs/channel-brief.md
