"""reference: put a video the user likes into the references library and measure it.

python reference.py add <link|file> <References>/<type>/<slug>   download or copy, study it, measure the sound
python reference.py slim <References>/<type>/<slug>               after STYLE.md is written: delete the video, keep about 1 MB
python reference.py sound <audio|video> [--words words.json]    sound only: use it to compare songs

add writes video.mp4 and study/ (sheet*.jpg, frames*.jpg, transcript, summary.json, sound.json). STYLE.md is written by the agent after looking.
"""
import argparse, glob, json, os, shutil, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SR = 22050
HOP = 256


def load(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32)
    if x.size < SR * 2:
        sys.exit("no usable sound in " + path)
    return x


def sound(path, words=None, cuts=None):
    x = load(path)
    n = 1024
    frames = np.lib.stride_tricks.sliding_window_view(x, n)[::HOP] * np.hanning(n)
    mag = np.abs(np.fft.rfft(frames, axis=1))
    f = np.fft.rfftfreq(n, 1 / SR)
    rate = SR / HOP
    t = np.arange(len(mag)) / rate
    db = lambda p: 10 * np.log10(np.mean(p) + 1e-12)
    power = mag ** 2 / (n * n / 4)

    # tempo: how strongly the onsets repeat at each lag, 60-180 beats a minute
    flux = np.maximum(np.diff(np.log1p(mag * 50), axis=0), 0).sum(1)
    flux = flux - np.convolve(flux, np.ones(43) / 43, "same")
    ac = np.correlate(flux, flux, "full")[len(flux) - 1:]
    ac /= ac[0] + 1e-9
    lags = np.arange(int(rate * 60 / 180), int(rate * 60 / 60) + 1)
    lag = lags[np.argmax(ac[lags])]
    out = {"seconds": round(len(x) / SR, 2), "bpm_guess": round(60 * rate / lag), "bpm_confidence_0_to_1": round(float(ac[lag]), 2)}

    # per second: overall level and bass level; biggest jump in bass is the likely drop
    secs = int(t[-1]) + 1
    level = [round(db(power[t.astype(int) == s].sum(1)), 1) for s in range(secs)]
    low = (f >= 30) & (f < 120)
    bass = [round(db(power[t.astype(int) == s][:, low].sum(1)), 1) for s in range(secs)]
    out["level_db_per_second"], out["bass_db_per_second"] = level, bass
    if secs > 6:
        jump = [np.mean(bass[s:s + 2]) - np.mean(bass[s - 2:s]) for s in range(2, secs - 1)]
        out["biggest_bass_rise"] = {"at_second": int(np.argmax(jump)) + 2, "db": round(float(max(jump)), 1)}

    # low hits: bass peaks well above the bass around them. On cuts = impacts placed on picture changes
    b = 10 * np.log10(power[:, low].sum(1) + 1e-12)
    b = np.convolve(b, np.ones(5) / 5, "same")
    w = int(rate * 1.5)
    hits = []
    for i in np.argsort(-b):
        near_b = b[max(0, i - w):i + w]
        if b[i] - np.median(near_b) >= 8 and b[i] > b.max() - 20 and all(abs(t[i] - h) > 0.6 for h in hits):
            hits.append(float(t[i]))
    out["low_hits_at"] = sorted(round(h, 2) for h in hits)
    if cuts and hits:
        out["cuts_with_a_low_hit"] = f"{sum(any(-0.15 <= h - c <= 0.35 for h in hits) for c in cuts)} of {len(cuts)}"

    # music under speech: level between the words against level on them
    if words:
        ws = json.load(open(words, encoding="utf-8"))["words"]
        on = np.zeros(len(t), bool)
        near = np.zeros(len(t), bool)
        for w in ws:
            on |= (t >= w["s"]) & (t < w["e"])
            near |= (t >= w["s"] - 0.12) & (t < w["e"] + 0.12)
        total = power.sum(1)
        if on.any() and (~near).sum() > rate * 0.8:
            out["between_words_vs_speech_db"] = round(db(total[~near]) - db(total[on]), 1)
    return out


def add(src, folder):
    study = os.path.join(folder, "study")
    os.makedirs(study, exist_ok=True)
    video = os.path.join(folder, "video.mp4")
    if os.path.exists(video):
        print("already here, studying the existing file:", video)
    elif src.startswith("http"):
        subprocess.run(["yt-dlp", "--ignore-config", "-q", "--no-playlist", "--js-runtimes", "node", "-f", "bv*[height<=1920][vcodec^=avc1]+ba[ext=m4a]/b",
                        "--merge-output-format", "mp4", "-o", video, "--", src], check=True, cwd=HERE)
    else:
        shutil.copy2(src, video)
    subprocess.run([sys.executable, os.path.join(HERE, "intake.py"), video, study], check=True)
    summary = json.load(open(os.path.join(study, "summary.json"), encoding="utf-8"))
    # up to four frames a second, at most three sheets: shows how text and cuts move, which one frame a second cannot
    for old in glob.glob(os.path.join(study, "frames*.jpg")):
        os.remove(old)
    fps = min(4, 160 / summary["seconds"])
    draw = "drawtext=font=Arial:text='%{pts}':x=4:y=4:fontsize=17:fontcolor=white:box=1:boxcolor=black@0.7"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video, "-vf", f"fps={fps:.4f},scale=200:-2,{draw},tile=9x6:padding=3",
                    "-q:v", "6", os.path.join(study, "frames%d.jpg")], check=True, stderr=subprocess.DEVNULL)
    if summary["sound"] == "no audio track":
        return
    words = os.path.join(study, "words.json")
    cuts = summary["shots"]["cut_times"] if isinstance(summary["shots"], dict) else None
    s = sound(video, words if os.path.exists(words) else None, cuts)
    json.dump(s, open(os.path.join(study, "sound.json"), "w"), indent=1)
    print(json.dumps(s))


def slim(folder):
    style = os.path.join(folder, "STYLE.md")
    if not os.path.exists(style) or "Source:" not in open(style, encoding="utf-8").read():
        sys.exit("write STYLE.md with its Source: link first; nothing deleted")
    study = os.path.join(folder, "study")
    if not glob.glob(os.path.join(study, "frames*.jpg")):
        sys.exit("no frames*.jpg to keep; run add first; nothing deleted")
    for f in [os.path.join(folder, "video.mp4"), os.path.join(study, "words.json"), *glob.glob(os.path.join(study, "sheet*.jpg"))]:
        if os.path.exists(f):
            os.remove(f)
    size = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(folder) for f in fs)
    print(f"{folder}: {size / 1e6:.1f} MB kept")


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = a.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add"); p.add_argument("src"); p.add_argument("folder")
    p = sub.add_parser("slim"); p.add_argument("folder")
    p = sub.add_parser("sound"); p.add_argument("path"); p.add_argument("--words")
    a = a.parse_args()
    if a.cmd == "add":
        add(a.src, os.path.abspath(a.folder))
    elif a.cmd == "slim":
        slim(os.path.abspath(a.folder))
    else:
        print(json.dumps(sound(a.path, a.words)))
