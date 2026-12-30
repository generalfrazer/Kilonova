# Kilonova - Channel Brief v1.1

- **Status:** v1.1 (safety review fixes), decisions locked except the items in [Open questions](#11-open-questions-tbd)
- **Date:** 2026-11-29
- **Scope:** what the channel is, who it's for, how every video is made, and the safety rules every script must pass

---

## 0. Why this channel exists

- **Income first.** The channel is meant to become a real second income stream. Monetization is protected as carefully as legal safety: a strike, a demonetized video or a "reused content" flag counts as a failure even if the video is good.
- **Built on genuine interest.** The topics are ones the creator already follows closely; the channel turns that into content rather than chasing a niche.
- **A conversation with viewers.** Faceless, but it should feel like a person explaining something they find fascinating, not a content farm.
- **A public archive of interests.** Evergreen videos should still be worth watching in five years.

---

## 1. Identity

| Item | Decision |
|---|---|
| Channel name | **Kilonova** |
| Handle | **@KilonovaStories** (being claimed - see Open questions) |
| Meaning | A kilonova is the collision of two neutron stars that forges gold. Our stories are about moments where ideas collide and change the world. |
| Banner promise | **"You know the names. Here's the story behind them."** |
| Channel description, first line | "Animated stories about the science and technology behind the headlines: AI, chips, space and energy, plus the inventions and mysteries history forgot." |

The description first line is also pasted at the bottom of every video description.

---

## 2. Concept

- Every video is an animated story about science or technology, guided by a simple cartoon mascot.
- **Lane 1 - Headline stories (~50%):** the story behind science and tech in the news - chips, AI, space race, energy.
- **Lane 2 - Evergreen stories (~50%):** science and tech mysteries; the rise and fall of inventions.
- **Positioning:** Kurzgesagt, Veritasium and ColdFusion run 10-30 minutes. Kilonova is shorter and told as a story with a guide.

---

## 3. Formats

Every story ships in two formats.

### 3.1 Full video
- **6-7 minutes, never padded.** A story that is finished at 5:30 ships at 5:30.
- Horizontal **16:9**.
- Revisit 8+ minutes (unlocks mid-roll ads) **only after monetization**.
- **Three thumbnails (30 Dec 2026)** for YouTube's Dynamic Thumbnails, each with its own idea. See CLAUDE.md, "Full-video thumbnails".

### 3.2 Shorts
- **2-3 per story**, 30-60 seconds each, vertical **9:16**.
- Each Short **stands on its own** with its own hook in the first 2 seconds. It is not a random cut of the long video.
- Each covers **one fact, one surprise or one question** from the story, and **points to the full video** (YouTube's related-video link on the Short, plus a spoken or on-screen closing line).
- Written from the **same script** - same sources, same safety rules.
- Same mascot, colours and fonts, laid out for a vertical screen.
- **Fair on its own:** if a claim only reads fairly with context or a caveat that lives in the long video, it does not become a Short.
- **Hooks can surprise but never insinuate.** "How did one chip change everything?" is fine; "What was Company X hiding?" is not.
- **Sources travel with the Short:** one line of sources (names) in the Short's description, plus a small on-screen source tag on the key claim.
- **Packaging (6 Dec 2026):** every Short gets its own thumbnail (1080 × 1920), a short catchy title (about 40 characters or fewer) and a very brief description: one or two sentences, the source line, a short AI note and 3-4 hashtags. See CLAUDE.md, "Shorts packaging".
- **Captions always burned in**, kept clear of the areas covered by YouTube's on-screen buttons and text.

### 3.3 Release order
- Full video first, then its Shorts over the following days (see the weekly rhythm in section 8). Headline-story Shorts go out quickly because news ages.

### 3.4 Audience setting
- Channel and every video set to **"No, not made for kids"**. Visual style and topics stay clearly aimed at adults 22-40.

---

## 4. Audience and writing rules

### 4.1 Who we write for
- Curious adults aged **22-40** in the **US, UK, Canada and Australia**. Other English speakers (including India) are welcome, but scripts are written for the first group.
- They know the big names - NVIDIA, SpaceX, ChatGPT, James Webb - but not how the tech works (how a chip is made, why a launch window matters).
- They watch Kurzgesagt, Veritasium and ColdFusion in their free time.

### 4.2 Writing rules
- Assume **zero technical knowledge, never talk down**. Explain every term the first time it appears.
- **US spelling and dollars.**
- **Metric first, imperial in brackets on first use:** 100 km (62 miles).
- **Global examples first.** ISRO and Indian tech only when genuinely part of the story, never as the default angle.
- **No slang or references** that need a particular country to understand.
- **Evergreen scripts avoid time-stamped framing** ("this week", "recently") so they stay watchable for years.

---

## 5. Mascot

- **Name:** Newt, a pocket-sized neutron star (what a kilonova is made of).
- **Personality:** calm, dry, quietly brilliant. **Never poses as a human expert.**
- **Signature feature:** two gold pulsar-beam caps on its head; the beams switch on for an insight and work as an on-screen pointer/spotlight.
- **Drawing rules:**
  - One circle body, everything sized from it.
  - Eyes just below centre, about a third of the body width apart.
  - Beam caps at about 10 and 2 o'clock, tilted outward.
  - One ink line weight (~6% of body width).
  - Flat fills, no gradients.
  - No arms or legs.
  - Halo pale blue at rest, warm gold when beams are on.
- **Expressions:** calm (default), insight, curious, thinking, surprised, pointing.
- **Don't:**
  - Blush cheeks, eyelashes or baby eyes (made-for-kids risk).
  - Lab coat, glasses or "Dr.".
  - Covering the beam caps.
- **Colours:**

  | Name | Hex |
  |---|---|
  | Neutron blue | #CFE3FF |
  | Glow blue | #9CC8FF |
  | Forged gold | #E8B84A |
  | Beam gold | #F6D77A |
  | Ink | #141413 |
  | Deep space | #0F1222 |
  | Paper | #EDE7DA |

- **Reference:** Kilonova mascot concepts canvas, "Newt · character sheet".
- **Master drawings:** Newt's master drawings live in assets/mascot/ (see its README). Always reuse these files; never redraw Newt from scratch.

---

## 6. Safety rules

**Top priority.** The creator is based in India and cannot afford legal fights. Every script, Short, title, thumbnail and description must pass all twelve rules.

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

**Headline-lane note:** almost all legal risk sits in Lane 1. Chips, space and energy stories regularly touch export controls, US-China / India-China tensions, defence uses of rockets and satellites, and government energy policy. Stay on the technology; mention policy only as attributed, documented fact; never take a side.

---

## 7. Pipeline (no approval stops since 6 Dec 2026)

```
Topic
  -> Research (a source for every fact)
  -> Script
  -> Safety self-check (automated; a second, independent check for sensitive material)
  -> Voiceover + animation
  -> Thumbnails + Shorts + upload package
  -> Creator's review (any time; always before anything goes public)
  -> Upload (creator, Private first)
```

- **No approval stops:** the creator removed Checkpoints 1 and 2 on 6 Dec 2026 to move toward full automation. The pipeline runs every stage without waiting. The creator reviews along the way or at the end.
- **The safety self-check** replaces Checkpoint 1 as the place where the rules are enforced:
  - every fact sourced
  - no accusations
  - no off-limits topics
  - both sides shown
  - writing rules followed

  It's written in the episode's `review.md`, and the voice script won't run until it's ticked. Sensitive material (deaths, accidents, legal cases, named companies or people) gets a second, independent check.
- **The upload package** (titles, thumbnails, descriptions, settings) is checked against the same rules, plus the AI-use declaration.
- **Publishing stays with the creator,** Private first.
- **The creator is the only author** (6 Dec 2026): no AI tool or company is credited as author, co-author or creator anywhere, including Git commits and pull requests (CLAUDE.md, Authorship).
- **Creation log per video:** keep the research, script drafts, the self-check and the creator's review notes, as evidence of human involvement for YPP review or appeals. The E04 and E02 review sheets keep their old checkpoint names.
- **Video engine (decided 30 Nov 2026):** Phase 1 pilot uses the ReachMora 2D long-form skill (local copy in `tools/reachmora/`, not in Git; Kilonova changes in `tools/kilonova-engine/`). Limits: **16:9 only**, and it **needs a voiceover file** as input. **From Phase 2, the engine moves to Remotion**, starting with E04's three 9:16 Shorts.

---

## 8. Cadence and growth

### 8.1 Before launch
- Build **3-4 finished evergreen videos** as a buffer **before** launch.

### 8.2 Launch rhythm
- **1 long video + 3 Shorts per week, on fixed days.**
- Long video: **Friday**. Shorts: **Saturday, Monday, Wednesday**.

### 8.3 Weekly production

| Day | Work | Who |
|---|---|---|
| Mon | Topic + research | Automated |
| Tue | Script + safety self-check | Automated |
| Wed | Voiceover + video | Automated (PC commands run by the creator for now) |
| Thu | Thumbnails, 3 Shorts, upload package | Automated |
| Fri | Review + publish long video | Creator |

### 8.4 Scaling
- Move to **2 long videos per week** only after **8 steady weeks** and a **mostly automated pipeline**.

### 8.5 Monthly topic session
- Generate **12 ideas**, pick **8** (4 per lane, varied angles).
- A headline topic can bump an evergreen slot when news breaks.

---

## 9. Monetization facts (YouTube Partner Program)

| Tier | Requirements |
|---|---|
| **Ad revenue (new applicants from 1 Feb 2027)** | 1,000 subscribers + **either** 8,000 public watch hours in the last 365 days **or** 20M Shorts views in the last 90 days |
| **Fan-funding tier (unchanged)** | 500 subscribers + 3 public uploads in the last 90 days + **either** 3,000 public watch hours in 12 months **or** 3M Shorts views in 90 days |

- **Shorts views do NOT count toward watch hours.**
- **Activity standard:** a channel stays active with 1,000 qualified watch hours in the past 365 days, OR 1M qualified Shorts views in the past 90 days, OR 2 long-form videos or 5 Shorts uploaded every 90 days. Creators must accept the updated YPP terms in YouTube Studio by **31 Jan 2027**.
- **What 8,000 hours means:** 480,000 minutes - roughly **137,000-160,000 long-form views a year** (6-7 min videos, ~50% viewed), about **2,600-3,100 views per week across the whole channel** (older videos keep counting).
- **Realistic goals:** fan-funding tier in **4-5 months**; ad revenue more likely **9-12+ months**.

---

## 10. Starter topic bank

> **DRAFT - for my review.** 10 starter topics, 5 per lane. Each is written to obey every safety rule in section 6. Titles are working titles. Facts in each angle still need sourcing at the research step.

### Lane 1 - Headline stories

| # | Working title | Angle | Safety notes |
|---|---|---|---|
| H1 | The machine behind every advanced chip | How extreme-ultraviolet (EUV) lithography prints features far smaller than a virus, and why only one company builds these machines - told through documented company history. | Technology only. Export controls: one attributed sentence max. Taiwan/TSMC only as company history. No Taiwan/China military angle. |
| H2 | How ChatGPT actually writes a sentence | Tokens, next-word prediction and training, explained from zero. | No claims about any company's motives. Ongoing lawsuits left out, or mentioned only as attributed fact with no verdict. |
| H3 | Why AI is suddenly an electricity story | What a data centre is, why AI training and use draw so much power, and what that means for the grid. | Figures from official or agency sources, attributed. No blaming named companies. |
| H4 | Why a rocket can't launch whenever it wants | Launch windows and orbital mechanics, through civilian Moon and Mars missions. | Civilian missions only. No missile, defence or military launches. |
| H5 | Fusion's "net energy" moment - and why your power still isn't fusion | What the 2022 ignition result at the US National Ignition Facility did and didn't show, and the distance to a working power plant. | Show both optimistic and skeptical expert views, attributed. No timeline verdicts. NIF's main mission supports the US nuclear-weapons program; keep the story on civilian energy, weapons role at most one attributed sentence. |

### Lane 2 - Evergreen stories

| # | Working title | Angle | Safety notes |
|---|---|---|---|
| E1 | Betamax vs VHS: the format war explained | Recording time, licensing and price - how a format war was decided. | Documented history only. "Better format" debate shown from both sides, no verdict. Heavily covered by big channels - needs a fresh angle before it goes in the buffer. **Buffer candidate.** |
| E2 | Concorde: the jet that was too fast to survive | The rise and fall of supersonic passenger travel - the engineering, the economics and the retirement. | A 2010 French conviction of Continental Airlines was overturned on appeal in 2012 - never say an airline "caused" the crash; quote only official investigation findings. Verify these dates at research. **Buffer candidate.** |
| E3 | The Antikythera mechanism: a 2,000-year-old computer | What the ancient Greek device is, how researchers decoded it, and what is still unknown. | Present the scholarly debate on dating and use. No "ancient aliens" framing. Heavily covered by big channels - needs a fresh angle before it goes in the buffer. **Buffer candidate.** |
| E4 | The Wow! signal: the radio burst nobody can explain | The 1977 signal picked up by the Big Ear telescope, and the hypotheses since. | Present the competing explanations without a verdict. **Buffer candidate.** |
| E5 | The Hindenburg and the end of the airship age | Why airships looked like the future, and how one disaster ended them. | Ignition cause still debated - present the leading theories. Respectful toward victims. No shock thumbnail. Redraw scenes; do not use the famous photo or newsreel. |

---

## 11. Open questions (TBD)

| # | Question | Status / notes |
|---|---|---|
| 1 | **Mascot name and look** | **DECIDED: Newt.** See section 5. |
| 2 | **Voiceover: Kokoro vs ElevenLabs** | **DECIDED: Kokoro**, recipe C = 70% bm_george + 30% bm_fable, British pronunciation (lang_code b), speed 0.9, no pitch shift. Recipe: `tools/voice/newt_voice.json`; voice lab: `tools/voice/newt_voice_lab.ipynb`. Kokoro needs Python 3.10-3.12 (run it in its own 3.12 environment). Style: calm, warm British narrator; never an imitation of a real person. AI voice → declare at upload (rule 8). |
| 3 | **Handle and trademark** | **DONE.** US, UK and India trademark checks completed with no blocking marks (creator checked UK and India on 30 Nov 2026). Confirm @KilonovaStories is claimed in YouTube Studio. |
| 4 | **Tone of voice** | TBD. Not yet defined beyond the mascot's calm-analyst personality and the writing rules in section 4. |
| 5 | **How Shorts are produced** | Decided 30 Nov 2026: in Remotion (Phase 2), starting with E04's three Shorts. ReachMora is 16:9 only. |

---

## Sources

- YouTube Help - Changes to the YouTube Partner Program: https://support.google.com/youtube/answer/12843009?hl=en
- YouTube Community - Updates to the YouTube Partner Program: https://support.google.com/youtube/thread/451804019/updates-to-the-youtube-partner-program-new-earning-opportunities-changes-to-eligibility?hl=en
- Bar & Bench - Centre amends IT Rules to regulate AI-generated content: https://www.barandbench.com/news/law-policy/centre-amends-it-rules-to-regulate-ai-generated-content-takedown-timelines-reduced
- Khaitan & Co - MeitY notifies the IT Amendment Rules 2026: https://www.khaitanco.com/thought-leadership/MeitY-notifies-the-IT-Amendment-Rules-2026
- Nishith Desai Associates - Unpacking India's SGI amendments: https://www.nishithdesai.com/research-and-articles/hotline/technology-law-analysis/deepfakes-disclosure-and-due-diligence-unpacking-indias-sgi-amendments-15532
