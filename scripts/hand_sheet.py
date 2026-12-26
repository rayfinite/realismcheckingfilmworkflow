#!/usr/bin/env python3
"""Cuts every hand out of a clip, large, in the order of time, so that a person can count the fingers.

  hand_sheet.py clip.mp4 hands.jpg
  hand_sheet.py clip.mp4 hands.jpg --tiles 12       more moments for each hand

Each row is one hand, followed through the clip, enlarged to about the same size, with the time in the corner. From
each stretch of the clip the sharpest moment is taken. Read a row like a strip cartoon: four fingers and a
thumb in every tile, the thumb on the same side, the same ring, nail and cuff, a grip that closes round the thing.
It also prints the times with more than two hands for each body.

IT GIVES NO SCORE ON PURPOSE. The hand reader always draws five fingers, also on a hand with six, so it can't
count. Sudden changes of shape and of left and right were tried as a warning too: they went off on real hands
in a real video just as often. Counting is your job. Small hands (under about 40 pixels), fast hands and
hands in the dark are missed, so look at the clip as well.
Needs: pip install mediapipe opencv-python-headless numpy (Apache 2.0). Downloads one 8 MB model once.
"""
import argparse, hashlib, os, sys, urllib.request
os.environ["GLOG_minloglevel"] = "3"
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import motion_sheet
URL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
WANT = "fbc2a30080c3c557093b5ddfc334698132eb341044ccee322ccf8bcf3607cde1"

def task():
    p = os.path.join(os.path.expanduser(os.environ.get("FACE_MODELS", "~/.cache/ai-film-workflow")), "hand_landmarker.task")
    ok = lambda: os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == WANT
    if not ok():
        os.makedirs(os.path.dirname(p), exist_ok=True); urllib.request.urlretrieve(URL, p)
        if not ok(): os.remove(p); sys.exit("hand_landmarker.task: the download is not the expected file, so it was deleted")
    return p

def reader(n, sure):
    from mediapipe.tasks.python import vision, BaseOptions
    return vision.HandLandmarker.create_from_options(vision.HandLandmarkerOptions(base_options=BaseOptions(model_asset_path=task()), num_hands=n,
        running_mode=vision.RunningMode.IMAGE, min_hand_detection_confidence=sure, min_hand_presence_confidence=sure))

def read(L, img, x0=0, y0=0, s=1.0):
    """Hands in a BGR picture, in pixels of the whole frame."""
    import mediapipe as mp
    r = L.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(img[:, :, ::-1]))); h, w = img.shape[:2]; out = []
    for P in r.hand_landmarks:
        p = np.array([[a.x * w / s + x0, a.y * h / s + y0] for a in P]); lo, hi = p.min(0), p.max(0)
        out.append(dict(c=(lo + hi) / 2, r=float((hi - lo).max() * .75), read=True))
    return out

def crop(f, c, r, size):
    r = max(int(r), 12); x, y = (np.asarray(c) - r).astype(int); pad = cv2.copyMakeBorder(f, r, r, r, r, cv2.BORDER_CONSTANT)
    x, y = int(np.clip(x + r, 0, max(0, pad.shape[1] - 2 * r))), int(np.clip(y + r, 0, max(0, pad.shape[0] - 2 * r)))
    return cv2.resize(pad[y:y + 2 * r, x:x + 2 * r], (size, size), interpolation=cv2.INTER_CUBIC), x - r, y - r, size / (2 * r)

def frame(f, L1, L2, P, ms):
    """All hands in one frame: found directly, and looked for again, enlarged, at the wrists of every body."""
    import mediapipe as mp
    H, W = f.shape[:2]; s = min(1, 1280 / max(H, W)); g = cv2.resize(f, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else f; got = read(L1, g, 0, 0, s)
    bodies = motion_sheet.people(P.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(g[:, :, ::-1])), ms), W, H); real = 0
    for b in bodies:
        p, v = b["p"], b["v"]; size = np.linalg.norm(p[[11, 12]].mean(0) - p[[23, 24]].mean(0)); real += v[[11, 12]].min() > .5
        for e, w, k, side in ((13, 15, (17, 19), "L"), (14, 16, (18, 20), "R")):
            arm = np.linalg.norm(p[w] - p[e]); c = p[w] + (p[w] - p[e]) * .35; r = max(size * .32, arm * .5)
            if v[w] < .7 or v[e] < .5 or r < 20 or not (0 < c[0] < W and 0 < c[1] < H): continue
            near = [h for h in got if np.linalg.norm(h["c"] - c) < r * 1.1]
            if near: near[0]["arm"] = side; continue
            t, x, y, k = crop(f, c, r * 1.3, 384); h = [q for q in read(L2, t, x, y, k) if np.linalg.norm(q["c"] - c) < r * 1.2]
            if h: h[0]["arm"] = side; got.append(h[0])
            else: got.append(dict(c=c, r=r * .8, read=False, arm=side))
    return got, real

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("clip"); a.add_argument("out"); a.add_argument("--tiles", type=int, default=8); a.add_argument("--rate", type=float, default=8, help="moments looked at in a second"); a = a.parse_args()
    v = cv2.VideoCapture(a.clip); fps = v.get(cv2.CAP_PROP_FPS) or 24; step = max(1, round(fps / a.rate)); L1, L2, P = reader(6, .4), reader(2, .4), motion_sheet.reader(); T = []; n = 0; many = []; small = None
    while True:
        ok, f = v.read()
        if not ok: break
        if n % step == 0:
            t = n / fps; now = cv2.resize(cv2.cvtColor(f, cv2.COLOR_BGR2GRAY), (48, 27)).astype(float); cut = small is not None and abs(now - small).mean() > 35; small = now
            hs, bodies = frame(f, L1, L2, P, int(t * 1000)); used = set()
            if bodies and sum(h["read"] for h in hs) > 2 * bodies: many.append(t)
            for h in hs:
                h["t"] = t; h["img"] = crop(f, h["c"], h["r"] * 1.15, 300)[0]; h["sharp"] = cv2.Laplacian(cv2.cvtColor(h["img"], cv2.COLOR_BGR2GRAY), cv2.CV_64F).var() * (1 if h["read"] else .5)
                near = sorted((float(np.linalg.norm(h["c"] - k[-1]["c"])), i) for i, k in enumerate(T) if i not in used and not cut and t - k[-1]["t"] < .7 and (h.get("arm") is None or k[-1].get("arm") in (None, h["arm"])))
                if near and near[0][0] < 2.2 * max(h["r"], T[near[0][1]][-1]["r"]): used.add(near[0][1]); T[near[0][1]].append(h)
                else: T.append([h]); used.add(len(T) - 1)
        n += 1
    if not n: sys.exit("Can't read " + a.clip)
    T = [k for k in T if len(k) >= 3 and any(h["read"] for h in k)]
    if not T: print("No hand found that is big enough. If there are hands in the picture, look at them by eye."); return
    rows = []; T.sort(key=lambda k: (-len(k) * np.median([h["r"] for h in k])))
    for no, k in enumerate(T[:10], 1):
        size = 2 * np.median([h["r"] for h in k]) / 1.5; print(f"hand {no}: {k[0]['t']:.1f} to {k[-1]['t']:.1f} s, about {size:.0f} px" + (" - too small to count here, enlarge the clip" if size < 40 else "")); tiles = []
        for part in np.array_split(np.arange(len(k)), min(a.tiles, len(k))):
            h = k[max(part, key=lambda i: k[i]["sharp"])]; t = h["img"].copy()
            for col, wd in (((0, 0, 0), 4), ((255, 255, 255), 2)): cv2.putText(t, f"{no}: {h['t']:.1f} s", (12, 30), 0, .7, col, wd)
            tiles.append(t)
        while len(tiles) < a.tiles: tiles.append(np.zeros((300, 300, 3), np.uint8))
        rows.append(np.hstack(tiles[:a.tiles]))
    if many: print("more than two hands for each body seen at: " + ", ".join(f"{t:.1f}" for t in many[:12]) + " s (somebody at the edge of the picture also does this)")
    if len(T) > 10: print(f"{len(T) - 10} smaller hands are not on the sheet")
    cv2.imwrite(a.out, np.vstack(rows), [1, 90]); print("saved", a.out, "- now count: four fingers and a thumb, in every tile"); L1.close(); L2.close(); P.close()
if __name__ == "__main__": main()
