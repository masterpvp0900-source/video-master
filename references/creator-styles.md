# Six creator styles

**Our own recipes, written after watching a video by Jad M.H (youtu.be/5WFj1HD8UsY, studied 2026-12-30). They are not Jad M.H's skill files** and
Jad M.H has no part in this skill; the originals are shared in the free Skool group skool.com/nextphase-5790.
Take the grammar only: never the creator's footage, words or face. Timings marked ~ are rough: read from stills, or counted on a showcase that
also contains presenting cuts. Open only the style that was chosen.

All six share: one plain sans for small words and one contrast face for the stressed word; words arrive as they are spoken; the stressed
word is 2-4x the size of the rest; one accent colour; the person stays in front of the big type (cut-out from `media-use`).

| Style | For | Engine |
|---|---|---|
| Dossier | podcast or interview hook | `hyperframes` |
| Blockbuster | motivation, opinion, talking head | `hyperframes` |
| Triangle | talking to camera, teaching | `hyperframes` |
| Heatmap | faceless, voice only | `hyperframes` |
| Mosaic | vlog, travel, event | `hyperframes` |
| Fight | boxing, gym, sport | `hyperframes`, beats first |

## Dossier
- **Look:** dark, near-black room; the background behind the speaker is replaced by documents, redaction bars, a seal, a file photo. Black, white, one signal green. Serif, heavy sans and typewriter mono, mixed inside one phrase.
- **Move:** cut from speaker to extreme close-up of a page; the lens bends the page edges; a cursor highlights the exact word being said; big figures roll up behind the speaker like a counter. ~1.5 s a shot.
- **Structure:** search the whole transcript for lines that open a question; order them as claim, proof, stakes; stop on the most unsettling one, unanswered.
- **Rule:** documents, numbers and names on screen must be real or visibly illustrative. Never invent a record about a real person. Keep each quote's meaning.

## Blockbuster
- **Look:** speaker in saturated teal, against flat deep red and white panels. Tight bold sans for the line, large elegant italic for the one emotional word. Some small lines sit on a red highlight box.
- **Move:** cut to a film scene on the line it matches in feeling (not in keyword); checkerboard panels flip behind the cut-out speaker; half screen type, half scene. ~2.5 s a shot.
- **Structure:** for each line write the emotion, then the scene; at most one scene per idea, back to the speaker for the conclusion.
- **Rule:** film clips are copyrighted, and a post can be blocked or claimed. Use footage the user has rights to, public-domain film or licensed stock; if they insist on a named film, they supply the clip and are told the risk once.

## Triangle
- **Look:** speaker cut out on a flat warm grey; each idea gets its own coloured world (deep red, electric blue, teal, black). Huge word behind the head, small words stepping around the body.
- **Move:** the whole canvas slides sideways to the next world, so shots connect like one long wall; a key word is acted out (words orbiting for "sound", face split into tiles for "angles", the word repeated for "shot"). ~1 s a change.
- **Structure:** one world per idea, 3-5 worlds, return to grey between them.
- **Rule:** every change lands on a spoken word or a sound. If nothing is said, nothing moves.

## Heatmap
- **Look:** no person. Two alternating stages: near-black and pale grey. One hero object at a time in thermal colours (black, purple, orange, yellow, white) or as a pixel-art icon. Small calm lowercase sans, typed with a block cursor.
- **Move:** objects pop in on the beat, thin hand-drawn arcs and red strokes burst from them; icons gather in a ring, then scatter. ~1.5 s a scene.
- **Structure:** one noun, one object, one word. Bring all objects together for the summary.
- **Rule:** text stays small and still; the object does the moving. Draw or licence every object.

## Mosaic
- **Look:** landscape under a thin square grid (~8 columns); muted teal and green grade. White bold sans plus one large serif italic word per phrase, aligned to grid lines.
- **Move:** the next shot opens square by square over the current one, people first, so two places share the frame for a moment; then the grid clears for one full, clean wide shot. ~3 s a scene.
- **Structure:** place, people, reason, invitation. Voice line carries it.
- **Rule:** squares open around faces, never across eyes. At least one grid-free shot. ~60% of cuts on the beat, not all.

## Fight
- **Look:** training in high-contrast black and white with one blood-red condensed word filling the width behind the athlete; the fight itself in full dark colour, no text.
- **Move:** build-up cuts on every beat, one inverted flash frame; at the drop the punch lands and time freezes; the view travels round the frozen moment; reaction shots; release on a roar. ~1.5 s a shot, one long freeze.
- **Structure:** find the drop first (HyperFrames `beats <music> --json`), place the impact on it, then build backwards.
- **Rule:** do the frozen move with a depth or parallax move on the real frame (free, honest). AI-made angles are paid and show something nobody filmed: do not generate them of real people.

## Lock a style the user loves (guardrails)
When they say they love a finished film, measure the final file and save the numbers at the foot of its `project/` notes, and one line in `taste.md`:
text height as % of frame height, average shot length, cuts per 10 s, % of cuts on the beat, music level under speech in dB, colours, faces.
Next job in that style: check the new film against those numbers before showing it, and turn each note they give into a new number or rule.
