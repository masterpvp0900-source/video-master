"""quality: keep a job at real 1080p.

python quality.py prep IN OUT      clean working copy: steady frame rate, HDR to normal colour, bt709, a keyframe a second, near-lossless
python quality.py check FINAL      PASS/FAIL on the finished file (exit 1 on FAIL)
"""
import json, os, re, subprocess, sys
from fractions import Fraction

RATES = [Fraction(24000, 1001), Fraction(24), Fraction(25), Fraction(30000, 1001), Fraction(30), Fraction(50), Fraction(60000, 1001), Fraction(60)]
SIZES = {(1920, 1080), (1080, 1920), (1080, 1080), (1080, 1350)}


def sh(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def probe(f):
    if not os.path.isfile(f):
        sys.exit("not found: " + f)
    p = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f]).stdout or "{}")
    v = next((s for s in p.get("streams", []) if s["codec_type"] == "video"), None)
    if not v:
        sys.exit("no picture in this file")
    return v, next((s for s in p["streams"] if s["codec_type"] == "audio"), None), float(p["format"]["duration"])


def prep(src, out):
    if os.path.abspath(src) == os.path.abspath(out):
        sys.exit("IN and OUT are the same file; the original is never overwritten")
    v, a, _ = probe(src)
    fps = min(RATES, key=lambda r: abs(r - Fraction(v["avg_frame_rate"])))
    if v.get("color_transfer") in ("arib-std-b67", "smpte2084"):   # phone HDR: washed out or blown if left alone
        vf = "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
    else:
        full = v.get("color_range") == "pc" or v.get("pix_fmt", "").startswith("yuvj")
        old = v.get("color_space") in ("bt470bg", "smpte170m")     # library renders are tagged this way
        vf = f"scale=in_range={'full' if full else 'tv'}:out_range=tv:in_color_matrix={'bt601' if old else 'bt709'}:out_color_matrix=bt709,format=yuv420p"
    vf += ",setparams=range=tv:color_primaries=bt709:color_trc=bt709:colorspace=bt709"
    sound = ["-an"] if not a else ["-c:a", "copy"] if a["codec_name"] == "aac" else ["-c:a", "aac", "-b:a", "256k"]
    r = sh(["ffmpeg", "-y", "-v", "error", "-i", src, "-map", "0:v:0", "-map", "0:a:0?", "-vf", vf, "-fps_mode", "cfr", "-r", str(fps),
            "-c:v", "libx264", "-crf", "12", "-preset", "fast", "-g", str(round(fps)), *sound, "-movflags", "+faststart", out])
    if r.returncode:
        sys.exit(r.stderr[-600:])
    print(f"ready: {out} at {float(fps):.3f} fps")


def detail(f, dur, w, h):
    """How much picture is lost by shrinking to two thirds and back (dB). High = nothing was there: enlarged or soft footage."""
    out = sh(["ffmpeg", "-hide_banner", "-i", f, "-an", "-lavfi",
              f"fps={min(4, 16 / dur):.4f},split[a][b];[b]scale={w * 2 // 6 * 2}:{h * 2 // 6 * 2}:flags=lanczos,scale={w}:{h}:flags=lanczos[c];[a][c]psnr", "-f", "null", "-"]).stderr
    m = re.search(r"PSNR y:([\d.]+|inf)", out)
    return float(m[1]) if m else None


def check(f):
    v, a, dur = probe(f)
    w, h = v["width"], v["height"]
    r, avg = Fraction(v["r_frame_rate"]), Fraction(v["avg_frame_rate"])
    tests = [("size is a 1080p format", (w, h) in SIZES, f"{w}x{h}"),
             ("plays everywhere (H.264, yuv420p)", v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p", f"{v['codec_name']} {v['pix_fmt']}"),
             ("colour is standard bt709", v.get("color_space") == "bt709" and v.get("color_range", "tv") == "tv", f"{v.get('color_space')} {v.get('color_range')}"),
             ("steady frame rate, 23.976 to 60", abs(r - avg) < Fraction(1, 20) and 23.9 < avg < 60.1, f"{float(avg):.3f}"),
             ("sound as long as the picture", a is None or abs(float(a.get("duration", dur)) - float(v.get("duration", dur))) < 0.15, "no sound" if a is None else f"{a.get('duration')} s of {v.get('duration')} s")]
    for name, ok, got in tests:
        print(("PASS  " if ok else "FAIL  ") + f"{name}: {got}")
    d = detail(f, dur, w, h)
    soft = d is not None and d > 52   # calibrated 2026-12-29 on two clips: native 43, soft web clip 50, enlarged 53, cropped then enlarged 59
    print(f"{'WARN' if soft else 'INFO'}  fine detail {d} dB{': looks enlarged or soft, compare with the source' if soft else ''}; {int(v.get('bit_rate', 0)) / 1e6:.1f} Mbit/s")
    sys.exit(0 if all(t[1] for t in tests) else 1)


if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "prep":
        prep(*sys.argv[2:])
    elif len(sys.argv) == 3 and sys.argv[1] == "check":
        check(sys.argv[2])
    else:
        sys.exit(__doc__)
