# The quality bar

Applies to every film made from an idea (no footage), and to any "best you can", "test", "demo" or "show me what you can do".
A test video is a demo of the work: full effort, never a quick sample. On footage edits, rules 1, 6, 7 and 9 apply.
The running example is a film called "Everything is a dot that moved". Matching the bar means its method, never its look.

## Before building
1. **One sentence of idea**, something the viewer did not expect. A list of effects, features or libraries is not an idea.
   dot: "motion turns a point into a line, a plane, space, then time."
2. **One hero, one cause.** A single object or action causes every change. If two scenes can swap places, the idea is not working.
3. **Write `project/TREATMENT.md` first**: idea, size, fps, BPM, 3-5 colours with their jobs (the accent belongs to the hero only),
   type, and a table `seconds | what happens | what the music does`.
4. **A new picture idea per chapter**, each made differently (drawn line, tile pattern, 3D, hundreds of small frames), with words
   made from that chapter's material. Each chapter is bigger than the last, in picture and in sound.
5. The user asks for "everything", Blender or all the libraries: they serve the idea. Use what a scene needs, say what was left out.
   A new request or reference mid-job: finish or drop the current film out loud; never leave three half-films.

## While building
6. **Show, don't caption.** With the sound off and the words hidden the story still reads. Words are part of the picture,
   never a narration of it. Same caption place and size throughout.
7. **Every few seconds something changes that means something.** No held near-identical shots, no empty gradient with one
   object in the middle, no slide-like cards. Stillness only as a deliberate beat before or after a hit.
8. **Films from an idea**: 60 fps with real motion blur, no hard cuts (each shot turns into the next), music written to the same
   beat grid, hits landing within one frame, and a sound that gets fuller as the film does. Loop: last frame = first frame.
   Custom code for the hero moments is expected; ready-made blocks and preset styles are parts, not the film.

## Before delivering: several passes, not one render
9. **Look, fix, look again.** Stills of every second or less, read as images, after each chapter and on the final file.
   Scan for jumps (`python SKILL/scripts/jumps.py <final> <fps>`) and inspect each hit; check the
   first frame alone and the loop join. Measure loudness and hit timing on the finished file. One cold critic (below).
10. **Honest gate.** Ask: would this stop someone scrolling, and can they retell it in one sentence? "It passed the technical
    checks" is not an answer. If not, change the idea or method before sending, not after.

## Run this yourself (films from an idea): the user wants the finished film, not ideas to approve
The three questions in SKILL.md §1 come first. After them, do not show idea lists, treatments or look frames, and do not ask the user to choose. Ask only for what you cannot decide
(a fact, a file, money, a download). This replaces the look-frame stop in SKILL.md §4.
1. Write 3 ideas yourself. Drop any whose scenes can be shuffled. Write `TREATMENT.md` for the best one, each table row
   saying what in the row before causes it.
2. **Gate before code:** a fresh agent with no history reads only the treatment: "retell it in one sentence; which scenes
   could be swapped or cut?" Any such scene, or no clear retelling: rewrite, then check again.
3. Build, then pass rules 6-9.
4. **Gate before delivery:** once the user has a film they loved, a fresh agent gets frame sheets of it and of the new one
   under neutral names: which is better and why. If it prefers the old one, fix its biggest reason and ask a new agent. After two
   losses, deliver and say plainly that it still loses and why.

## Cold critic
A fresh agent or chat that gets picture files only: no code, no notes, no hints. Name the files neutrally (`sheet1.jpg`, not "final" or "v3").
Two agents, in this order, because someone who reads the goal first sees the goal in the work.
- **Cold**, no goal given: what is this about, in one sentence? What did your eye go to first? Where did you get lost (which frame)?
  With every word covered, do the pictures still tell something? Would you mention it to a friend?
- **Goal**, given the pictures, the goal and the cold answers: PASS or FAIL. FAIL if the cold reading does not match the goal, or this audience has no reason to care.
  Return the worst frame, the one biggest gap and one fix. No praise.

With a reference: also show ours and the reference as A and B in random order and ask which is better made, moment by moment. Stills only: motion counts as "not checked".
