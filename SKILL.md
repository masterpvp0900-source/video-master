---
name: video-master
description: A video director for coding agents. The user sends one video (file or link), sometimes with a reference video to match, and this decides everything else - asks three questions first (type, style, where it goes), studies the footage, chooses one style, one engine and the helper skills, edits, checks the finished render and delivers real 1080p. Use FIRST whenever the user sends a video to edit, says "edit this", "make this video better", "make it look like this one", "make me a video/reel/promo", gives a reference video, or sends a video to save as a reference. It routes to hyperframes, media-use, video-shotcraft, lemo-opuscar, earshot and add-sound, so do not start with those directly. Not for only answering questions about a video.
license: MIT
---

# Video master

The user sends a video. You are the director: you pick the skills, they never have to.

`SKILL` below is the folder holding this file, usually `~/.claude/skills/video-master`. Use the full path. `python` may be `python3` on Mac and Linux.
Tool names are Claude Code's. In another agent use the equivalent: AskUserQuestion = numbered options in chat, SendUserFile = give the file path,
Read on an image = look at the image.

**Ask first, always.** Until the three questions in step 1 are answered, open no library, skill, connector (MCP), registry or paid tool,
and do not process the video. The only files to read before the card are `references/taste.md` (what this user has liked and rejected; it
outranks the defaults here) and `References/INDEX.md` in the workspace, if there (videos they saved as styles to follow).
After the answers read `references/quality-bar.md`: the standard every film is held to, and the method for films made from an idea.

**Every video leaves at real 1080p** (1080x1920, 1920x1080, 1080x1080 or 1080x1350). Not a label: a small picture enlarged to
1080 fails. No drafts sent as finals.

**First job on a computer:** check that `ffmpeg`, `ffprobe`, `node` and `python` run and that the `hyperframes` skill is installed. Missing: say what it is for and offer the
install from [README.md](README.md). Never install or download without a yes.

## 0. Size the job
- **A video to learn from, not to edit** ("add this reference", "I like this one"): `references/reference-library.md`, "Add one". No questions.
- **Quick fix** they fully named (a trim, a resize, silence removal, plain captions): nothing to choose, so do it with ffmpeg (captions: `hyperframes`), run the 1080p gate, deliver.
- **Everything else**: all the steps below, starting with the questions.
- **No footage** (animation from an idea): the questions still come first; skip the footage half of step 2.

## 1. Ask three questions, before anything else
One AskUserQuestion card, plain words, recommended option first. Drop a question only if the message already answers it; if it answers all
three, say so in one line and go on.

1. **Type: what kind of video is it?** Talking or podcast · Product, website or app promo · Vlog, travel, sport or event · Animation, no footage.
2. **Style: how should it look?** Skip it when `References/INDEX.md` has a style that could fit this type: you choose by its rules after step 2 and say why in one line.
   Ask only when none could fit, or the user wants to choose: up to four from the menu below that suit what they said, clearly different from each other, each described by how
   it looks, not by name alone. With a reference video ask instead what to take from it: everything, the look, the pace, or the captions.
3. **Where does it go, and how long?** Reels/Shorts · YouTube · website · ad.

Style menu (enough to ask with; open the style's file only after they pick):

| Type | Offer |
|---|---|
| Podcast | **Dossier**: dark, documents and highlighted words behind the speaker · clean captions · documentary |
| Talking to camera | **Triangle**: speaker cut out, coloured worlds sliding past · **Blockbuster**: film scenes on the matching line, red and white · clean, Apple-like |
| Promo | clean, Apple-like · bold and energetic · tech, futuristic · elegant |
| Vlog, travel, event | **Mosaic**: next shot opens in small squares over the last · cinematic titles · retro film |
| Sport, gym | **Fight**: black-and-white training on the beat, one frozen hit · bold and energetic |
| No footage | **Heatmap**: glowing heat-colour objects, small typed words · hand-drawn · playful · dark documentary |

"You decide" or no answer: take your recommendation, say which in one line, go on. Work out the viewer's action and how much animation
yourself, and state both in the route line. Music mentioned without a song: do not ask, choose by `references/reference-library.md`, "Songs". Later questions only for: a blocker found in step 2, money, a download, or the look check in step 4.

## 2. Study the footage
Job folder: `<cwd>/videos/<slug>/` with `source/ intake/ project/ out/`. Copy the original into `source/`; never edit it.
A link: download with yt-dlp only if it is theirs or they have permission. A reference is only studied.

```bash
python SKILL/scripts/intake.py <video> <job>/intake/footage
```
The first run downloads a small speech model (about 500 MB; 1.6 GB with an NVIDIA card set up): say so first, or pass `--no-words`.
Then **Read every `sheet*.jpg`** and `summary.json`, and read `transcript.txt` in full. Write down, from evidence:
- What it is (talking head, screen recording, product, b-roll, podcast), the one idea in it, its strongest line or moment.
- **What is already burned in**: captions, logos, watermarks, music. Never put captions over captions. A watermark that is
  not theirs: ask about rights; never remove or hide it.
- **Can it be real 1080p?** `real_1080p` in `summary.json`. A 1920x1080 landscape clip cropped to vertical has only ~607 real pixels
  across. Then do not crop full-frame: keep the whole frame at full width and use the space above and below for title, captions and graphics,
  or stay landscape. Under 1080 altogether: say so and ask for the original file (WhatsApp and Instagram copies are shrunk; Drive or cable is not).
- What is weak: dark, flat, noisy, shaky, quiet, slow start, too low-res to crop. Say plainly when a reshoot beats an edit.

**Reference = grammar, not content.** From the library: its `STYLE.md` is already the study, read it and skip its intake. New one: save it to the library first
(`references/reference-library.md`), so the next job can use it. Note its median shot length, opening move, caption style and size, type, palette, movement,
transitions, sound density, ending. Mark measured or guessed.
**Choose the style now** if none was named: `INDEX.md` rules, against what the footage really holds. Take none of its footage, words, logo, face or music.

## 3. Choose the route
Now choose the skills, libraries and connectors yourself. **One** style and **one** engine. A saved reference: its `STYLE.md` is the style; follow
"Use one" in `references/reference-library.md`. Dossier, Blockbuster, Triangle, Heatmap, Mosaic or
Fight: its section in `references/creator-styles.md`. Any other look: `references/libraries.md`. Then open only the skills in the row that fits.

| The video | Main skill | Also |
|---|---|---|
| Someone talking, vlog, b-roll | `hyperframes` | `hyperframes-registry` |
| Long podcast or interview into clips | `hyperframes`, one project per clip | pick 22-35 s moments from the transcript: strong first line, stands alone, pays off |
| Website, app or product promo | `video-shotcraft` | |
| Animated story or explainer, no footage | `lemo-opuscar` (Heatmap: `hyperframes`) | |
| "Exactly this video, rebuilt" | `reverse-any-video` (paid HyperFrames plan: say so first) | |
| 3+ references of one style | write `SHARED.md` (`references/reference-library.md`), then the row above | |

A skill in the table is not installed: use `hyperframes`, say so in one line, and offer the install. Never pretend a missing skill ran.

Helpers, only when step 2 showed the need: `media-use` (colour, voiceover, cut-outs), `add-sound` (choosing songs), `earshot` (sound effects),
ElevenLabs skills (cleaning noisy speech, voices, paid). **Any paid step: say the price, wait for yes.**
Tell the user the route in one line: style, skills, connectors, why.

## 4. Build, in this order
0. **Working copy**: `python SKILL/scripts/quality.py prep <source> <job>/source/work.mp4`. Near-lossless, steady frame
   rate, phone HDR to normal colour, a keyframe a second (without which it freezes on seek). Edit from this, in as few re-encodes as possible.
   Run every Shotcraft or Opuscar render through `prep` too before cutting it in: both export full-range, wrongly tagged colour.
1. **Cut first, no graphics.** Best line or picture in the first second; remove everything that does not serve the one idea.
   Never change what a speaker meant. Keep cuts in the composition (`data-media-start`) so footage is re-encoded once.
2. **Look frames: the one stop.** Build the opening and one busy moment on the real footage in the chosen style, snapshot them,
   show both and ask **"Is this the look?"** Fix the look here, before anything else is built. "No stops": pick and go on.
3. **Graphics.** Search the registry before hand-making anything. Each graphic has a job: explain, prove or stress a
   word being said. If deleting it loses nothing, delete it.
4. **Colour** through `media-use`. Conservative; skin stays natural.
5. **Sound.** Speech on top. Effects (`earshot`) only where something visibly happens.
   **Song: choose it yourself**, unless they named one or want no music. Do it before fixing the cut when the style cuts on the beat.
   Client or earning videos: open-licence songs only, unless a plan covers the use. How to pick, beat cutting and the
   no-music copy for posting: read "Songs" in `references/reference-library.md` first.
6. **Captions last**, on the final cut's words, after correcting names. Never over a face or existing text.

What separates good from cheap: one typeface pair, one accent colour, one kind of motion, 2-3 transitions in total, and stillness
after each landed title. Mixed styles and constant movement are the usual failure.

## 5. Check the render, not the project
- **Render** (HyperFrames) from the project folder, at the source frame rate and delivery quality, to `../out/<name>_v1.mp4`; follow the `hyperframes`
  skill for the command. Screen recordings: `--video-frame-format png`. It dies with `ENOENT ... __hyperframes_video_frames`: add
  `--frames-cache-dir <a folder you can write to>`.
- **1080p gate**: `python SKILL/scripts/quality.py check <final>` must pass every line; a `WARN` on detail means compare a frame with the source at 100%.
- Run the HyperFrames `check --json` (HyperFrames jobs), then `intake.py` on the **finished file**: length, shots, loudness
  (target -14 LUFS, true peak under -1), black or frozen stretches. Read its sheets and the frames either side of each cut.
- Look at frame 0 alone and at phone size. Check that captions match the words.
- **One cold critic**: a fresh agent with no history (or a new chat), given only neutral-named sheets and the brief in `references/quality-bar.md`,
  "Cold critic". Fix its biggest gap, then recheck once. If the same gap returns, change the method.
- You see stills and measure sound; you do not hear. Say "how it sounds: not judged by ear" unless a listening model ran.

## 6. Deliver
MP4 in `out/`, sent with SendUserFile, plus the project folder for changes. Say the style, skills used, what was cut, what is unchecked.
Never post it anywhere.
**Changes:** redo only what was named, keep the rest identical, save as `_v2`, `_v3` (never overwrite), rerun the gate. When the user reacts, add one line to `references/taste.md` (liked or rejected, and the rule it gives).
When they love a film, lock its style: "guardrails" at the end of `references/creator-styles.md`.
