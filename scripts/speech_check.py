#!/usr/bin/env python3
"""Is the line said as written, in time with the lips, and like a person?

  speech_check.py take.mp4 --says "Who paid for the horse?"
  speech_check.py line.wav --says-file line.txt --model small
  speech_check.py a.wav b.wav c.wav            several readings: compares their speed and tune
  speech_check.py take.mp4 --lips lips.jpg     the mouth, the sound and the words under each other

Words    what was heard, and every word that is missing, added or different
Timing   words per second, pauses, silence before and after
Tune     how far the voice moves up and down, and whether all lines end the same way
Level    whether the end of the line sinks away
Lips     a picture, no score: mouths in the order of time, over the sound and the opening of the mouth.
         On p, b and m the lips must be shut; where there is sound, the mouth must be busy; where there
         is none, it must rest. A number for "in time" was tried and thrown away: on clips of real people
         talking for a few seconds it was often wrong

It can't hear if a line is believed. That stays with a person, eyes closed. Names, dialect and invented
words are often heard wrong: check by ear before calling it a mistake.
Needs: ffmpeg, pip install openai-whisper numpy (MIT); for --lips also mediapipe and opencv.
"""
import argparse, difflib, os, re, subprocess, sys
import numpy as np
SR = 16000

def sound(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32).copy()
    if len(x) < SR * .2: sys.exit(f"{path}: no sound in it")
    return x

def words(t): return re.findall(r"[^\W_]+(?:'[^\W_]+)*", t.lower().replace("\u2019", "'"))

def level(x, hop=160, win=400):
    n = max(1, (len(x) - win) // hop + 1); i = np.arange(win)[None] + hop * np.arange(n)[:, None]
    return 20 * np.log10(np.sqrt((x[np.minimum(i, len(x) - 1)] ** 2).mean(1)) + 1e-6)

def tune(x, lo=70, hi=420, hop=160, win=800):
    """Pitch every 10 ms, 0 where there is no clear tone (autocorrelation)."""
    n = max(0, (len(x) - win) // hop + 1); out = np.zeros(n); db = level(x, hop, win); gate = np.percentile(db, 95) - 28
    for k in range(n):
        if db[k] < gate: continue
        s = x[k * hop:k * hop + win] * np.hanning(win); f = np.fft.rfft(s - s.mean(), 2048); r = np.fft.irfft(abs(f) ** 2)[:win]; w = np.fft.irfft(abs(np.fft.rfft(np.hanning(win), 2048)) ** 2)[:win]
        r = r / (r[0] + 1e-12) / np.maximum(w / w[0], .1); a, b = SR // hi, SR // lo; seg = r[a:b]; top = seg.max()
        if top > .5: out[k] = SR / (a + int(np.argmax(seg > .9 * top)) + int(np.argmax(seg[int(np.argmax(seg > .9 * top)):][:12])))
    for k in range(2, n - 2):
        m = out[k - 2:k + 3]; m = m[m > 0]
        if out[k] and (len(m) < 3 or abs(np.log2(out[k] / np.median(m))) > .3): out[k] = 0
    return out

def lips(path, x, w, out):
    import cv2, mediapipe as mp
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import eye_meter
    from mediapipe.tasks.python import vision, BaseOptions
    L = vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=eye_meter.task()), running_mode=vision.RunningMode.VIDEO, num_faces=1))
    v = cv2.VideoCapture(path); fps = v.get(cv2.CAP_PROP_FPS) or 24; M = []; pic = []
    while True:
        ok, f = v.read()
        if not ok: break
        s = min(1, 960 / max(f.shape[:2])); g = cv2.resize(f, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else f; H, W = f.shape[:2]
        r = L.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(g[:, :, ::-1])), int(len(M) * 1000 / fps)); m = None
        if r.face_landmarks:
            p = np.array([[a.x * W, a.y * H] for a in r.face_landmarks[0]]); size = np.linalg.norm(p[10] - p[152]); c = (p[13] + p[14]) / 2; k = int(size * .24)
            if size > 60 and k < c[0] < W - k and k < c[1] < H - k: m = cv2.resize(f[int(c[1]) - k:int(c[1]) + k, int(c[0]) - k:int(c[0]) + k], (112, 112), interpolation=cv2.INTER_CUBIC)
        M.append(np.linalg.norm(p[13] - p[14]) / size if m is not None else np.nan); pic.append(m)
    L.close(); M = np.array(M)
    if np.isfinite(M).mean() < .5: print("  Lips   -     no face big enough for most of the clip"); return
    top = np.nanpercentile(M, 98) + 1e-6; db = level(x); db = np.clip((db - np.percentile(db, 95) + 35) / 35, 0, 1.1); rows = []; sec = 3; wide = 20 * 112
    for t0 in np.arange(0, len(M) / fps - .2, sec):
        a = np.hstack([pic[i] if i < len(M) and pic[i] is not None else np.full((112, 112, 3), 60, np.uint8) for i in (int((t0 + (j + .5) * sec / 20) * fps) for j in range(20))]); b = np.full((170, wide, 3), 255, np.uint8); X = lambda t: int((t - t0) / sec * wide)
        for q in w:
            if q["end"] > t0 and q["start"] < t0 + sec:
                u = q["word"].strip(); shut = bool(re.search("[pbm]", u.lower())); cv2.rectangle(b, (X(q["start"]), 0), (X(q["end"]), 30), (215, 225, 255) if shut else (235, 235, 235), -1); cv2.putText(b, u, (max(2, X(q["start"]) + 4), 22), 0, .6, (0, 0, 190) if shut else (40, 40, 40), 1, cv2.LINE_AA)
        i = np.arange(int(t0 * 100), min(len(db), int((t0 + sec) * 100))); P = np.array([[X(k / 100 + .0125), 166 - 125 * db[k]] for k in i], np.int32)
        if len(P) > 1: cv2.fillPoly(b, [np.vstack([P, [[P[-1][0], 169], [P[0][0], 169]]])], (225, 205, 185))
        Q = np.array([[X((k + .5) / fps), 166 - 125 * min(1.05, M[k] / top)] for k in range(int(t0 * fps), min(len(M), int((t0 + sec) * fps))) if np.isfinite(M[k])], np.int32)
        if len(Q) > 1: cv2.polylines(b, [Q], False, (30, 30, 200), 3, cv2.LINE_AA)
        cv2.putText(b, f"{t0:.0f} s", (wide - 60, 60), 0, .7, (0, 0, 0), 2); rows += [a, b]
    cv2.imwrite(out, np.vstack(rows), [1, 90]); print(f"  Lips   -     saved {out}: red line = mouth open, blue = sound, red words have p, b or m in them")

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("files", nargs="+"); a.add_argument("--says"); a.add_argument("--says-file"); a.add_argument("--model", default="small.en"); a.add_argument("--language"); a.add_argument("--lips", help="picture to save"); a = a.parse_args()
    import whisper; W = whisper.load_model(a.model); want = open(a.says_file, encoding="utf-8").read() if a.says_file else a.says; look = 0; all_ = []
    def say(kind, what, text): nonlocal look; look += what != "ok"; print(f"  {kind:7}{what:5} {text}")
    for path in a.files:
        x = sound(path); T = len(x) / SR; r = W.transcribe(x, word_timestamps=True, language=a.language or ("en" if a.model.endswith(".en") else None), condition_on_previous_text=False, fp16=False); w = [q for s in r["segments"] for q in s.get("words", [])]
        print(f"\n{os.path.basename(path)}, {T:.1f} s\n  heard: {r['text'].strip()}")
        if not w: say("Words", "LOOK", "no speech was heard"); continue
        if want:
            A, B = words(want), words(r["text"]); bad = [(k, " ".join(A[i:j]), " ".join(B[m:n])) for k, i, j, m, n in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes() if k != "equal"]
            say("Words", "LOOK" if bad else "ok", "; ".join({"delete": f"missing '{p}'", "insert": f"added '{q}'", "replace": f"'{p}' heard as '{q}'"}[k] for k, p, q in bad) or "as written")
        gaps = [(q["start"] - p["end"], p["end"], p["word"].strip()) for p, q in zip(w, w[1:])]; long = [g for g in gaps if g[0] > .25]; talk = w[-1]["end"] - w[0]["start"] - sum(g[0] for g in long); speed = len(w) / max(talk, .2)
        say("Timing", "LOOK" if len(w) > 5 and not 1.8 <= speed <= 5.2 else "ok", f"{speed:.1f} words a second without the pauses; first word at {w[0]['start']:.1f} s, last ends at {w[-1]['end']:.1f} s" + ("; pauses: " + ", ".join(f"{g[0]:.1f} s after '{g[2]}'" for g in long[:6]) if long else "; no pause"))
        if T - w[-1]["end"] < .08: say("Timing", "LOOK", "the last word may be cut off")
        p = tune(x); v = p[p > 0]
        if len(v) > 40:
            s = 12 * np.log2(v / np.median(v)); span = np.percentile(s, 95) - np.percentile(s, 5); say("Tune", "LOOK" if span < 4 and len(w) > 5 else "ok", f"moves over {span:.0f} half tones, around {np.median(v):.0f} Hz" + (" - flat: is that meant?" if span < 4 and len(w) > 5 else ""))
            ends = []
            for i, q in enumerate(w):
                if i == len(w) - 1 or q["word"].strip()[-1:] in ".?!":
                    seg = p[int(max(0, q["end"] - .7) * 100):int(q["end"] * 100) + 1]; seg = seg[seg > 0]
                    if len(seg) > 14: k = len(seg) // 3; ends.append(12 * np.log2(np.median(seg[-k:]) / np.median(seg[:k])))
            if len(ends) >= 4: same = np.std(ends) < 1.2; say("Tune", "LOOK" if same else "ok", f"{len(ends)} sentence ends move by " + ", ".join(f"{e:+.0f}" for e in ends[:10]) + (" - all alike" if same else ""))
            all_.append((os.path.basename(path), speed, span))
        d = level(x); at = lambda q: np.percentile(d[int(q["start"] * 100):max(int(q["start"] * 100) + 5, int(q["end"] * 100))], 85) if int(q["start"] * 100) < len(d) - 5 else np.nan
        if len(w) >= 5 and np.isfinite(at(w[-1])): L = np.array([at(q) for q in w]); drop = np.nanmedian(L[:-1]) - L[-1]; say("Level", "LOOK" if drop > 14 else "ok", f"the last word is {abs(drop):.0f} dB {'below' if drop > 0 else 'above'} the others")
        if a.lips: lips(path, x, w, a.lips)
    if len(all_) > 1:
        print("\nside by side:"); [print(f"  {n:28} {s:.1f} words a second, {t:.0f} half tones") for n, s, t in all_]
        if np.std([s for _, s, _ in all_]) < .25 and np.std([t for _, _, t in all_]) < 1: print("  LOOK   very alike: these aren't really different readings"); look += 1
    print(f"\n{look} to look at. Then listen once with eyes closed: who is it said to, and what does he want?")
if __name__ == "__main__": main()
