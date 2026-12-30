# Video Master

**Send your AI agent one video. It asks three questions, then directs the whole edit.**

A skill for Claude Code, and any agent that can read a `SKILL.md`, run commands and look at images. It studies your footage, picks one style and the right
tools, edits, checks the finished file and hands you a real 1080p video. It never posts anything for you.

## Install
Paste this into Claude Code:

```
Install the video-master skill from https://github.com/masterpvp0900-source/video-master, following its README
```

Then start a new chat and say *"edit this video"* with your file, or type `/video-master`.

## What you can say
- *"Edit this podcast clip into a reel."*
- *"Make a promo for my app."*
- *"Make it look like this one"*, with a link to a video you like.
- *"Add this as a reference."* It studies the style and saves a recipe for next time.
- *"Make me an animated film about how coffee works."*

## How it works
| Step | What happens |
|---|---|
| 1. Asks | Three questions: what kind of video, how it should look, where it goes. Nothing is touched before you answer |
| 2. Studies | Frames, speech, cuts, loudness, and whether the footage can really be 1080p |
| 3. Chooses | One style, one engine, only the helpers the job needs, and tells you why |
| 4. Builds | Cuts first, shows you two frames ("Is this the look?"), then graphics, colour, sound, captions |
| 5. Checks | Tests the finished file, and has a fresh agent with no history judge it |
| 6. Delivers | The MP4, what was changed, and what was not checked |

It also keeps a short list of what you liked and rejected (`references/taste.md`), so later videos fit you better.

## What it needs
| | Get it | For |
|---|---|---|
| Node.js 22+ | [nodejs.org](https://nodejs.org) | rendering |
| Python 3.11+ | [python.org](https://www.python.org) | studying and checking footage |
| ffmpeg, with ffprobe | [ffmpeg.org](https://ffmpeg.org) (a full build) | everything |
| Python packages | `pip install numpy faster-whisper yt-dlp` | sound, speech, links |
| **HyperFrames skills** | `npx skills add heygen-com/hyperframes -g` (pick Core Skills) | the main editing engine |

The first video with speech downloads a speech model of about 500 MB (1.6 GB if an NVIDIA card is set up). After that, speech is read on your computer.

**Optional**, added when a job calls for them. Without them it uses HyperFrames and says so:
| Skill | Get it | For |
|---|---|---|
| [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) | `npx skills add Vincentwei1021/video-shotcraft -g` | app, website and product promos |
| [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | see its README | animated films. Its guides are non-commercial by default: read its licence |
| [earshot](https://github.com/Leonxlnx/earshot) | see its README | sound effects |
| [add-sound](https://github.com/Mxx0b10/claude-add-sound-skill) | see its README | open-licence music |

These are other people's projects, with their own licences. None of their files are included here.

## For the AI agent doing the install
1. Clone into the user's skills folder: `git clone https://github.com/masterpvp0900-source/video-master ~/.claude/skills/video-master`
   (another agent: its own skills folder, such as `~/.agents/skills/video-master`). The folder exists already: ask before touching it.
2. Check `node --version`, `python --version` (or `python3`), `ffmpeg -version`, `ffprobe -version`. List what is missing, with source and size, and install only after a yes.
3. After a yes: the Python packages and the HyperFrames skills from the table above. Leave the optional ones until a job needs them.
4. Check: `python ~/.claude/skills/video-master/scripts/quality.py` prints its usage. Tell the user to start a new chat.

## Good to know
- Tested on Windows. Mac and Linux should work but have not been tried.
- The agent sees still frames and measures sound; it does not hear. Listen before you post.
- Only use footage, music and faces you have the right to use.
- The editing itself runs on your computer. Companion tools have their own terms: HyperFrames, for example, sends a usage note unless you say no.
- `references/taste.md` holds your preferences. Do not commit it if you fork this.

**Update:** `git -C ~/.claude/skills/video-master pull` · **Remove:** delete that folder.

## Credits
Six of the style recipes were written after studying a video by [Jad M.H](https://youtu.be/5WFj1HD8UsY). They are our own notes, not Jad M.H's files.

MIT licence.
