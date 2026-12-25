#!/usr/bin/env python3
"""What do the eyes do? Reads lids, blinks and glances in clips and stills.

  eye_meter.py clips/*.mp4 stills/*.webp
  eye_meter.py --csv eyes.csv clips/07.mp4        every frame, to look up a moment

Clips: blinks per minute and how long they last, quick eye jumps, the longest stretch in which the eyes
do nothing at all, and frames where the two eyes point to different places.
Stills: where the eyes look, how open the lids are, squint, brows, smile.
For comparison, people blink about 17 times a minute at rest, 26 while talking and 4 to 5 while reading,
and a blink lasts 0.1 to 0.4 second. A four-second shot may have none, so judge a scene, not a clip.
Profiles, eyes under 30 pixels wide (in a picture 1280 wide) and frames at a cut are left out. Eyes in deep shade or squinting hard are not reliable.
Old or blurred film gives false blinks: use --csv and look at the frames before believing a number.
Up and down are measured against the head, so a lowered head with a level look reads as "up".
It measures an invented character's performance. It is not for judging real people.
Needs: pip install mediapipe opencv-python-headless numpy (Apache 2.0). Downloads one 4 MB model once.
"""
import argparse, csv, hashlib, os, sys, urllib.request
os.environ["GLOG_minloglevel"] = "3"
import cv2, numpy as np
URL = "https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task"
WANT = "64184e229b263107bc2b804c6625db1341ff2bb731874b0bcc2fe6544e0bc9ff"

def task():
    p = os.path.join(os.path.expanduser(os.environ.get("FACE_MODELS", "~/.cache/ai-film-workflow")), "face_landmarker.task")
    ok = lambda: os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == WANT
    if not ok():
        os.makedirs(os.path.dirname(p), exist_ok=True); urllib.request.urlretrieve(URL, p)
        if not ok(): os.remove(p); sys.exit("face_landmarker.task: the download is not the expected file, so it was deleted")
    return p

def reader(video):
    from mediapipe.tasks.python import vision, BaseOptions
    return vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=task()), output_face_blendshapes=True,
        running_mode=vision.RunningMode.VIDEO if video else vision.RunningMode.IMAGE, min_face_detection_confidence=.3, min_face_presence_confidence=.3))

def values(r):
    if not r.face_blendshapes: return None
    b = {c.category_name: c.score for c in r.face_blendshapes[0]}; m = lambda k: (b[k + "Left"] + b[k + "Right"]) / 2
    # "Right" and "Left" are the person's own sides. x > 0: towards the person's own left, which is the right side of the picture
    xr, xl = b["eyeLookInRight"] - b["eyeLookOutRight"], b["eyeLookOutLeft"] - b["eyeLookInLeft"]
    P = r.face_landmarks[0]; y = [p.y for p in P]; d = lambda i, j: abs(P[i].x - P[j].x)
    a, c = d(1, 33), d(1, 263)  # tip of the nose to the outer corner of each eye: very unequal means a profile
    return dict(blink=m("eyeBlink"), wide=m("eyeWide"), squint=m("eyeSquint"), x=(xr + xl) / 2, y=m("eyeLookUp") - m("eyeLookDown"), split=abs(xr - xl),
                brow_up=b["browInnerUp"], brow_down=m("browDown"), smile=m("mouthSmile"), h=max(y) - min(y), front=min(a, c) / max(a, c, 1e-6), eye=max(d(33, 133), d(263, 362)))

def runs(mask):
    e = np.flatnonzero(np.diff(np.r_[0, np.asarray(mask, int), 0])); return list(zip(e[::2], e[1::2]))

def clip(path, rows):
    import mediapipe as mp
    v = cv2.VideoCapture(path); fps = v.get(cv2.CAP_PROP_FPS) or 24; L = reader(True); out = []; n = 0; last = None; cuts = 0
    while True:
        ok, f = v.read()
        if not ok: break
        s = min(1, 1280 / f.shape[1]); f = cv2.resize(f, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else f
        q = values(L.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f[:, :, ::-1])), int(n * 1000 / fps)))
        if q and (q["eye"] * f.shape[1] < 30 or q["front"] < .25): q = None  # too small, or a profile
        g = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (48, 27)).astype(float)
        if last is not None and abs(g - last).mean() > 22: q = None; cuts += 1  # a cut inside the clip
        last = g
        out.append(q); n += 1
        if rows is not None and q: rows.append(dict(file=os.path.basename(path), second=round(n / fps, 3), **{k: round(float(a), 3) for k, a in q.items()}))
    name = os.path.basename(path)[:30]; seen = [q for q in out if q]
    if len(seen) < fps: return print(f"{name:31} no readable eyes for a full second: skipped")
    nan = dict.fromkeys(seen[0], np.nan); A = {k: np.array([(q or nan)[k] for q in out], float) for k in nan}; sec = len(seen) / fps
    b = A["blink"]; base = np.nanpercentile(b, 20); hi = max(.4, base + .38); B = []
    for i, j in runs(np.nan_to_num(b, nan=0) > base + (hi - base) * .5):
        if np.nanmax(b[i:j]) > hi and i > 0 and j < len(b) and j - i >= 2 and np.isfinite(b[i - 1:j + 1]).all(): B.append((j - i) / fps)
    short = [x for x in B if x <= .5]; slow = len(B) - len(short); calm = np.nan_to_num(b, nan=1) < base + .15
    med = lambda a: np.array([np.nanmedian(a[max(0, i - 1):i + 2]) if np.isfinite(a[max(0, i - 1):i + 2]).any() else np.nan for i in range(len(a))])
    x, y = med(A["x"]), med(A["y"]); k = max(1, round(fps * .1)); d = np.hypot(x[k:] - x[:-k], y[k:] - y[:-k]); good = calm[k:] & calm[:-k]
    J = len(runs(np.nan_to_num(d, nan=0) * good > .18))
    act = np.zeros(len(b), bool); act[k:] |= np.nan_to_num(d, nan=1) > .07; act |= ~calm; still = max([j - i for i, j in runs(~act)] or [0]) / fps
    split = float(np.mean(A["split"][calm] > .45)) if calm.any() else 0
    dur = f"{np.median(short):.2f} s" if short else "-"
    w = [f"{cuts} cuts inside: split it first"] if cuts else []
    if sec >= 8 and not B and base <= .3: w.append("no blink")
    if sec >= 8 and len(short) / sec * 60 > 50: w.append("blinks a lot")
    if base > .3: w.append("lids low all the time: blinks can't be counted")
    if slow: w.append(f"{slow} times the lids stay down over half a second: looking down, or slow motion")
    if still > 6: w.append("eyes frozen")
    if split > .15: w.append("the eyes don't agree: look")
    print(f"{name:31} face seen {sec:5.1f} s | blinks {len(short):3} ({len(short)/sec*60:4.0f}/min, {dur}) | jumps {J:3} ({J/sec*60:4.0f}/min) | longest stillness {still:4.1f} s | {'; '.join(w) or 'nothing odd'}")
    return dict(sec=sec, blinks=len(short), jumps=J)

def still(path, im):
    import mediapipe as mp
    from realism_check import find
    from face_check import model
    D = cv2.FaceDetectorYN.create(model("face_detection_yunet_2023mar.onnx"), "", (320, 320), .6, .3, 50); f = find(D, im); name = os.path.basename(path)[:30]
    if f is not None: x, y, w, h = f[:4]; im = im[int(max(0, y - .5 * h)):int(y + 1.5 * h), int(max(0, x - .6 * w)):int(x + 1.6 * w)]
    q = values(reader(False).detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(im[:, :, ::-1]))))
    if not q: return print(f"{name:31} the eyes can't be read (profile, shade or too small)")
    side = "straight" if abs(q["x"]) < .2 else ("right" if q["x"] > 0 else "left") + " of the picture"
    lids = "nearly shut" if q["blink"] > .45 else "wide" if q["wide"] > .15 else "narrowed" if q["squint"] > .5 else "ordinary"
    print(f"{name:31} looks {side:21} up {q['y']:+.2f} | lids {lids:11} | brows up {q['brow_up']:.2f} down {q['brow_down']:.2f} | smile {q['smile']:.2f}{' | the eyes do not agree: look' if q['split'] > .45 else ''}")

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("files", nargs="+"); a.add_argument("--csv"); a = a.parse_args()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from realism_check import load
    rows = [] if a.csv else None; T = []
    for p in a.files:
        im = load(p)
        if im is not None: still(p, im); continue
        t = clip(p, rows)
        if t: T.append(t)
    if len(T) > 1:
        s = sum(t["sec"] for t in T); print(f"{'ALL CLIPS':31} face seen {s:5.1f} s | {sum(t['blinks'] for t in T)/s*60:.0f} blinks and {sum(t['jumps'] for t in T)/s*60:.0f} eye jumps a minute")
    if a.csv and rows:
        with open(a.csv, "w", newline="") as f: w = csv.DictWriter(f, rows[0]); w.writeheader(); w.writerows(rows)
if __name__ == "__main__": main()
