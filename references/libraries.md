# Design libraries: which one, which style

Checked 2026-12-29. **Pick one style for the whole video**, then borrow single pieces that match its type, colour and motion.

| Library | Holds | Best for | Where |
|---|---|---|---|
| HyperFrames registry | 452 pieces: transitions, titles, captions, overlays, charts, 3D | anything on real footage | always; `hyperframes-registry` |
| HyperFrames presets | whole looks (`hyperframes/references/look.md`) | a full look when the ones below are missing | always |
| Lemo-Opuscar | 99 film styles, `styles/<slug>/STYLE.md` | the overall look; films with no footage | skill `lemo-opuscar`; library where it was installed |
| Shotcraft | 124 shot cards, 150 shots (Remotion) | website, app, product promos | skill `video-shotcraft`; cards in `references/shots/`, code in `demos/` |
| Creator styles | 6 recipes: Dossier, Blockbuster, Triangle, Heatmap, Mosaic, Fight | podcasts, talking, vlogs, sport, faceless | `creator-styles.md`, beside this file |
| zanehoyer.com | 100 prompts with demos | ideas to look at; no licence seen, copy nothing | online |

Not installed: use the first two, say so in one line, offer the install. Never pretend a style came from a missing library.
Opuscar's guides are CC BY-NC (non-commercial) by default: read its LICENSE before client or earning work.

**On real footage, a library style is a recipe, not a filter.** Opuscar and Shotcraft draw whole scenes in code. Read the style file, take its
palette, type, texture, motion and transitions, and apply them in HyperFrames around the footage. A full scene from either is rendered to MP4
and cut in as an insert.

## What the user says → where to look
| They say | Opuscar style | Shotcraft shots | Registry search |
|---|---|---|---|
| clean, Apple, premium | `glass-product` `dark-keynote` | `spotlight-hero-card` `light-play-moves` | "spotlight product", "blur in" |
| documentary, serious, Vox | `visual-investigation` `dark-documentary` `vintage-collage` `halftone-dossier` | `marker-underline-title` `paper-title-card` | "highlight text", "paper texture" |
| news, facts, numbers | `caption-news` `news-package` `dataviz` | `chart-live-moves` `gauge-readout-moves` | "chart", "lower third" |
| bold, energetic, sport | `swiss-motion` `text-flash-cuts` `silhouette-rhythm` | `slam-entrance-moves` `beat-cut-moves` `speed-ramp-freeze` | "kinetic type", "beat cut" |
| elegant, luxury | `art-deco` `gilded-illumination` | `letterspace-materialize` `grain-dissolve` | "elegant title", "light leak" |
| retro, film, VHS | `silent-film` `newsreel` `scratch-film` `backrooms` | `riso-print-hits` `print-texture-transitions` | "camcorder", "film grain" |
| tech, futuristic | `hologram-hud` `circuit-board` `ascii-crt` | `fui-hud-moves` `terminal-3d` | "HUD", "code" |
| fun, playful | `pop-art` `memphis-diorama` `paper-popup` `brick-toy` | `card-flock-tumble` | "sticker", "bounce" |
| hand-drawn, teaching | `whiteboard` `sketchnote` `stick-explainer` `marker-paper` | `draw-svg-trace` | "handwritten", "draw line" |
| maps, places, travel | `map-explainer` `satellite-briefing` `transit-map` | `timeline-travel` | "map route" |
| how something works | `teardown` `blueprint` `iso-infographic` | `integration-hub-map` | "callout", "diagram" |
| cinematic title sequence | `spy-titles` `double-exposure` | `text-as-mask` `trailer-grammar-moves` | "title card", "cinematic zoom" |

No row fits, or a reference is given: describe the look in five words (era, material, colour, type, pace) and match on those, not on the topic.
Offer three that differ from each other, not three shades of one.
