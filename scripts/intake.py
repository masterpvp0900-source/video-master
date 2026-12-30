"""intake: study one video. python intake.py VIDEO OUTDIR [--lang en] [--no-words]

Writes sheet*.jpg (timestamped frames), transcript.txt, words.json (video-edit format), summary.json. Local; footage is only read.
"""
import argparse, glob, json, math, os, re, shutil, site, statistics, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

def find_hyperframes():
    """The HyperFrames launcher, wherever its skill was installed; None leaves cuts and look unmeasured."""
    here = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    tail = "hyperframes/scripts/plugin-cli.mjs"
    for base in (here, "~/.claude/skills", "~/.agents/skills", "~/.claude/plugins/**", "~/.codex/plugins/**"):
        hits = glob.glob(os.path.join(os.path.expanduser(base), tail), recursive=True)
        if hits:
            return os.path.abspath(hits[0])


HF = find_hyperframes()


def sh(cmd, cwd=None, timeout=280):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=timeout)


def measure(kind, video):
    if not HF or not shutil.which("node"):
        return {"ok": False}
    out = sh(["node", HF, "measure", kind, video]).stdout
    try:
        return json.loads(out[out.index("{"):])
    except ValueError:
        return {"ok": False}


def sheets(video, out, dur):
    """5x4 frames per sheet; one frame a second for short videos, at most 4 sheets for long ones."""
    step = max(1.0, dur / 80)
    n = max(1, math.ceil(dur / step / 20))
    draw = f"fps=1/{step:.4f}:round=up,scale=380:-2,drawtext=font=Arial:text='%{{pts\\:hms}}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.7"
    r = sh(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", draw + ",tile=5x4:padding=6", "-frames:v", str(n), "-q:v", "3",
            os.path.join(out, "sheet%d.jpg")])
    return sorted(glob.glob(os.path.join(out, "sheet*.jpg"))) or r.stderr[-400:]


def sound(video):
    e = sh(["ffmpeg", "-hide_banner", "-i", video, "-vn", "-af", "silencedetect=n=-40dB:d=0.6,ebur128=peak=true", "-f", "null", "-"]).stderr
    tail = e[e.rfind("Summary:"):]
    g = lambda p: (lambda m: float(m[-1]) if m else None)(re.findall(p, tail))
    return {"lufs": g(r"I:\s+(-?[\d.]+) LUFS"), "true_peak_db": g(r"Peak:\s+(-?[\d.]+) dBFS"),
            "pauses": [round(float(x), 2) for x in re.findall(r"silence_duration: ([\d.]+)", e)]}


def picture_faults(video):
    e = sh(["ffmpeg", "-hide_banner", "-i", video, "-an", "-vf", "scale=320:-2,blackdetect=d=0.3:pix_th=0.06,freezedetect=n=-55dB:d=1.5", "-f", "null", "-"]).stderr
    return {"black": re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e),
            "frozen_from": re.findall(r"freeze_start: ([\d.]+)", e)}


def words(video, lang):
    gpu_files = False
    for p in site.getsitepackages() + [site.getusersitepackages()]:
        for d in glob.glob(p + "/nvidia/*/bin"):
            gpu_files = True
            if hasattr(os, "add_dll_directory"):
                os.add_dll_directory(d)
            os.environ["PATH"] = d + os.pathsep + os.environ["PATH"]
    try:
        import ctranslate2
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("speech needs: pip install faster-whisper (or pass --no-words)")
    try:
        if not gpu_files or not ctranslate2.get_cuda_device_count():  # check first: the large model is a 1.6 GB download
            raise RuntimeError("no NVIDIA card or its files")
        segs, info = WhisperModel("large-v3-turbo", device="cuda", compute_type="int8_float16").transcribe(
            video, language=lang, word_timestamps=True, vad_filter=True)
        segs = list(segs)
    except (RuntimeError, ValueError):  # no usable NVIDIA card
        segs, info = WhisperModel("small", device="cpu", compute_type="int8").transcribe(
            video, language=lang, word_timestamps=True, vad_filter=True)
        segs = list(segs)
    return info.language, segs


def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument("video"); a.add_argument("out"); a.add_argument("--lang"); a.add_argument("--no-words", action="store_true")
    a = a.parse_args()
    video, out = os.path.abspath(a.video), os.path.abspath(a.out)
    if not os.path.isfile(video):
        sys.exit("not found: " + video)
    os.makedirs(out, exist_ok=True)
    for old in glob.glob(os.path.join(out, "sheet*.jpg")):
        os.remove(old)
    p = json.loads(sh(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,avg_frame_rate,color_transfer:stream_side_data=rotation:format=duration", "-of", "json", video]).stdout)
    v = next((s for s in p["streams"] if s["codec_type"] == "video"), None)
    if not v:
        sys.exit("no picture in this file")
    has_audio = any(s["codec_type"] == "audio" for s in p["streams"])
    dur = float(p["format"]["duration"])
    num, den = map(int, v["avg_frame_rate"].split("/"))
    w, h = v["width"], v["height"]
    if any(abs(int(d.get("rotation", 0))) in (90, 270) for d in v.get("side_data_list", [])):
        w, h = h, w
    with ThreadPoolExecutor(3) as ex:
        jobs = {"sheets": ex.submit(sheets, video, out, dur), "cuts": ex.submit(measure, "cuts", video),
                "look": ex.submit(measure, "look", video), "faults": ex.submit(picture_faults, video)}
        if has_audio:
            jobs["sound"] = ex.submit(sound, video)
        r = {k: f.result() for k, f in jobs.items()}
    shots = [s["seconds"] for s in r["cuts"].get("shots", [])]
    s = {"file": video, "size": f"{w}x{h}", "real_1080p": {"vertical": min(w, h * 9 / 16) >= 1070, "landscape": min(w, h * 16 / 9) >= 1900},
         "sharp_px_across_if_cropped_vertical": round(min(w, h * 9 / 16)), "hdr": v.get("color_transfer") in ("arib-std-b67", "smpte2084"), "fps": round(num / den, 3) if den else None, "seconds": round(dur, 2),
         "sheets": r["sheets"],
         "shots": {"count": len(shots), "median_s": round(statistics.median(shots), 2), "longest_s": max(shots),
                   "cut_times": [c["t"] for c in r["cuts"].get("cuts", [])]} if shots else "not measured",
         "look": {k: r["look"].get(k) for k in ("luma", "contrast", "saturation", "bw_share", "warmth")},
         "sound": r.get("sound", "no audio track"), "picture_faults": r["faults"]}
    if has_audio and not a.no_words:
        lang, segs = words(video, a.lang)
        ws = [{"w": x.word.strip(), "s": round(x.start, 3), "e": round(x.end, 3)} for g in segs for x in (g.words or []) if x.word.strip()]
        json.dump({"language": lang, "words": ws}, open(os.path.join(out, "words.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(os.path.join(out, "transcript.txt"), "w", encoding="utf-8").write("\n".join(f"[{g.start:.1f}-{g.end:.1f}] {g.text.strip()}" for g in segs))
        s["speech"] = {"language": lang, "words": len(ws), "words_per_minute": round(len(ws) / dur * 60)}
    json.dump(s, open(os.path.join(out, "summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(s, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
