# Reference library: learn a video the user likes, then edit in its style

Lives in the workspace at `References/`: `INDEX.md` (list and choosing rules), `<type>/<slug>/{STYLE.md, study/}`, `songs/`. Videos are not kept, only the study.
Types: `podcast` `motivation` `hype` `sport` `talking` `promo` `vlog` `animation`. Add a type only when none fits. No library yet: work without it, and make it
from `templates/INDEX.md` the first time a reference is added.

## Add one (the user sends a link or file and says they like it, or a loose video sits in `References/`)
Sending the link to be added is the yes for that one download. No three questions: nothing is being edited.
1. `python SKILL/scripts/reference.py add "<link|file>" "<workspace>/References/<type>/<slug>"`
2. Read every `study/frames*.jpg` and `sheet*.jpg`, the transcript, `summary.json`, `sound.json`. Crop one caption at full size and measure it.
   Too fast or too small to read: a closer strip of that stretch (`-ss`, `crop`, 6 fps), saved as `study/detail1.jpg`.
   A before/after or comparison video: the style is one panel only; say which. Music edit: check whether cuts sit on the beat (gap = 60 / bpm).
   Cut detection says 1 shot: believe it only after looking.
3. Write `STYLE.md` from `templates/STYLE.md`. Numbers over adjectives; mark (seen) and (guess). Where the reference does something badly
   (clipped sound, text on a mouth), write our fix beside it.
4. Add the row to `INDEX.md` and, if it opens a new case, a line in its choosing rules. Then `reference.py slim <folder>`: deletes the copied video, keeps 1-2 MB.
   A loose file the user dropped is theirs: ask before removing it. Tell them in two lines what makes the style work.

## Use one
- They named one → that one. Otherwise **you choose, by the rules in `INDEX.md`**, after studying the footage.
  Nothing there fits: the normal style menu, and offer to learn a video they like.
- `STYLE.md` is then the style. It outranks `creator-styles.md` and `libraries.md`; `taste.md`, the 1080p rule and the quality bar still outrank it.
- The footage lacks something the style needs (several angles, b-roll): say it before building, with the nearest honest version.
- Check the finished film against the numbers in `STYLE.md` (shot length, caption size and place, hits), and use the reference's `frames*.jpg` as the blind A/B. Movement can only be judged from the video: fetch it again from `Source:` if needed, then delete it.
- Three or more references of one type: write what they share in `<type>/SHARED.md`; shared rules are the style, the rest is one video's habit.
- Take the grammar only: no footage, words, logo, face or sound from the reference. Never lift its music out of the file.

## Songs
Pick by what the `Sound` part of `STYLE.md` asks for: mood, steady beat or not, where it rises. Measure any song with `python SKILL/scripts/reference.py sound <song>`
(tempo, level per second, biggest rise). In this order:
1. **A song was named, or it is in `songs/`.** A commercial track: cut to the user's own copy of it, then deliver two files: `_v1.mp4` with music to watch, and `_v1_nomusic.mp4`
   (speech and effects) to post, with "add <song>, start at 0:xx" so they add it from the app's own music library. That version is far less likely to be muted or claimed.
   Business accounts may not see every song: say so once.
2. **No song given: you choose.**
   a. Find the one moment the music must hit. Look in `songs/` first.
   b. Otherwise ask once for the downloads, then get 4-6 candidates with `add-sound` (Creative Commons, no account) or `media-use` (HeyGen catalog, free sign-in).
      Client work, ads, anything that earns: use songs whose licence allows it. HeyGen's free plan limited output to personal, non-commercial use when
      read on 2026-12-30: check the current terms before relying on either reading.
   c. Compare length, tempo, where the level rises. Start the song so its biggest rise lands on that moment. Tell the user the pick, why, the runner-up and the licence.
   d. A CC BY song needs its credit line in the delivery message; without it the song may not be posted.
   Never spend paid credits on background music unasked. Never rip a song from YouTube or Spotify.
3. Nothing fits: effects and room tone only, plus the no-music file and a description of the song to search for in the app.

Placing it: steady beat (confidence over about 0.3) → HyperFrames `beats <song> --json`, about 60% of cuts on beats, the biggest rise on the strongest line.
No steady beat → cut on the words and put a low hit (`earshot`) at each new idea. Music 15-18 dB under speech, up in the gaps, faded or ended on a phrase.
You measure sound, you do not hear it: say the song fit is not judged by ear and let the user confirm the track at the look check.
