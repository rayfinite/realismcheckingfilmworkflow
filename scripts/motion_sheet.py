#!/usr/bin/env python3
"""Makes a clip's movement visible, so that a person can judge it.

  motion_sheet.py clip.mp4 sheet.jpg
  motion_sheet.py clip.mp4 sheet.jpg --feet 0,400,1280,520     a line along the ground, in pixels of the clip

Top: the biggest person, always at the same scale, from the first frame to the last. Read it like a strip
cartoon: count fingers, buttons and legs, compare the first and the last picture, look for a part that
grows, shrinks, melts or changes colour, and for a pose that holds too long.
Bottom: the feet over time. One thin line of the picture at the ground is taken from every frame, with the
camera's own movement removed, and the lines are stacked downwards. A foot that stands draws a VERTICAL
bar. A foot that slides draws a SLANTED one. Real walking looks like a staircase of upright bars.
Compare the feet with the marks on the ground in the same strip: if stones and shadows slant just as much,
the camera was guessed wrong and the feet are fine.
It also prints the moments when the body changes most from one frame to the next: watch those first.

It gives no score on purpose. Trembling, limb length and joint speed were measured on about 30 pieces of
real 1940s and 50s film and on ten AI clips, and the real film came out the same or worse.
Needs: pip install mediapipe opencv-python-headless numpy (Apache 2.0). Downloads one 9 MB model once.
"""
import argparse, hashlib, os, sys, urllib.request
os.environ["GLOG_minloglevel"] = "3"
import cv2, numpy as np
URL = "https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/1/pose_landmarker_full.task"
WANT = "5134a3aad27a58b93da0088d431f366da362b44e3ccfbe3462b3827a839011b1"

def task():
    p = os.path.join(os.path.expanduser(os.environ.get("FACE_MODELS", "~/.cache/ai-film-workflow")), "pose_landmarker_full.task")
    ok = lambda: os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == WANT
    if not ok():
        os.makedirs(os.path.dirname(p), exist_ok=True); urllib.request.urlretrieve(URL, p)
        if not ok(): os.remove(p); sys.exit("pose_landmarker_full.task: the download is not the expected file, so it was deleted")
    return p

def reader():
    from mediapipe.tasks.python import vision, BaseOptions
    return vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=task()), num_poses=3,
        running_mode=vision.RunningMode.VIDEO, min_pose_detection_confidence=.4, min_pose_presence_confidence=.4))

def people(r, w, h):
    out = []
    for P in r.pose_landmarks:
        out.append(dict(p=np.array([[a.x * w, a.y * h] for a in P]), v=np.array([a.visibility if a.presence is None else min(a.visibility, a.presence) for a in P])))
    return out

def camera(a, b, box):
    """How the background moved between two grey frames: a 2x3 matrix, or None."""
    m = np.full(a.shape, 255, np.uint8); x0, y0, x1, y1 = box; m[max(0, y0):max(0, y1), max(0, x0):max(0, x1)] = 0
    q = cv2.goodFeaturesToTrack(a, 200, .01, 8, mask=m)
    if q is None or len(q) < 12: return None
    n, s, _ = cv2.calcOpticalFlowPyrLK(a, b, q, None); s = s.ravel() == 1
    if s.sum() < 12: return None
    return cv2.estimateAffinePartial2D(q[s], n[s], ransacReprojThreshold=1.5)[0]

def track(path, keep=0):
    """One dict per frame: points, visibility, how the camera moved. None where nobody was found."""
    import mediapipe as mp
    v = cv2.VideoCapture(path); fps = v.get(cv2.CAP_PROP_FPS) or 24; L = reader(); out = []; n = 0; last = g0 = None; prev = None; pics = []; cuts = 0; usual = 0
    while True:
        ok, f = v.read()
        if not ok: break
        s = 960 / max(f.shape[:2]); f = cv2.resize(f, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else f
        H, W = f.shape[:2]; g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY); small = cv2.resize(g, (48, 27)).astype(float)
        far = abs(small - last).mean() if last is not None else 0; cut = far > 22 and far > 3 * max(usual, 3); usual = far if n < 2 else usual * .7 + far * .3; last = small; cuts += cut
        c = people(L.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(f[:, :, ::-1])), int(n * 1000 / fps)), W, H); q = None
        if c:
            mid = lambda q: q["p"][[11, 12, 23, 24]].mean(0); size = lambda q: np.linalg.norm(q["p"][[11, 12]].mean(0) - q["p"][[23, 24]].mean(0))
            if prev is None or cut: q = max(c, key=size)
            else:
                q = min(c, key=lambda k: np.linalg.norm(mid(k) - mid(prev)))
                if np.linalg.norm(mid(q) - mid(prev)) > max(.7 * size(prev), 25): q = None  # someone else
            if q and (size(q) < 40 or q["v"][[11, 12]].min() < .5): q = None
        if q:
            q["cam"] = None; q["scale"] = size(q); prev = q
            if g0 is not None and not cut:
                see = q["p"][q["v"] > .4]; lo, hi = see.min(0) - 15, see.max(0) + 15; q["cam"] = camera(g0, g, (int(lo[0]), int(lo[1]), int(hi[0]), int(hi[1])))
        if keep: pics.append((f, q))
        q and q.update(cut=cut); out.append(q); g0 = g; n += 1
    return fps, out, cuts, pics

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("clip"); a.add_argument("out"); a.add_argument("--feet", help="x0,y0,x1,y1"); a.add_argument("--frames", type=int, default=16); a = a.parse_args()
    fps, T, cuts, pics = track(a.clip, 1)
    if not pics: sys.exit("Can't read " + a.clip)
    H, W = pics[0][0].shape[:2]; big = cv2.VideoCapture(a.clip).get(cv2.CAP_PROP_FRAME_WIDTH) / W
    if cuts: print(f"{cuts} cuts inside this clip: split it first, or the sheet means little")
    seen = [i for i, q in enumerate(T) if q]; out = []; w = 1600
    if len(seen) > fps * .5:
        see = [T[i]["p"][T[i]["v"] > .4] for i in seen]; r = int(np.percentile([(p.max(0) - p.min(0)).max() for p in see], 90) * .62) + 20; tiles = []
        for i in np.array(seen)[np.linspace(0, len(seen) - 1, min(a.frames, len(seen))).astype(int)]:
            p = T[i]["p"][T[i]["v"] > .4]; x, y = ((p.min(0) + p.max(0)) / 2 - r).astype(int); pad = cv2.copyMakeBorder(pics[i][0], 2 * r, 2 * r, 2 * r, 2 * r, cv2.BORDER_CONSTANT)
            x, y = int(np.clip(x + 2 * r, 0, pad.shape[1] - 2 * r)), int(np.clip(y + 2 * r, 0, pad.shape[0] - 2 * r))
            t = cv2.resize(pad[y:y + 2 * r, x:x + 2 * r], (400, 400)); cv2.putText(t, f"{i / fps:.2f} s", (10, 26), 0, .7, (0, 0, 0), 4); cv2.putText(t, f"{i / fps:.2f} s", (10, 26), 0, .7, (255, 255, 255), 2); tiles.append(t)
        while len(tiles) % 4: tiles.append(np.zeros((400, 400, 3), np.uint8))
        out += [np.hstack(tiles[k:k + 4]) for k in range(0, len(tiles), 4)]
        J = [0, 11, 12, 13, 14, 15, 16, 23, 24, 25, 26, 27, 28]; step = []
        for i in range(1, len(T)):
            q, o = T[i], T[i - 1]
            if q and o and q["cam"] is not None:
                ok = np.minimum(q["v"], o["v"])[J] > .6; m = q["p"][J] - (o["p"][J] @ q["cam"][:, :2].T + q["cam"][:, 2]); step.append((np.linalg.norm(m[ok], axis=1).max() / q["scale"] if ok.any() else 0, i / fps))
        top = []
        for v, t in sorted(step, reverse=True):
            if all(abs(t - u) > .4 for u in top): top.append(t)
            if len(top) == 3: break
        print("Watch first: " + ", ".join(f"{t:.2f} s" for t in sorted(top)))
    else: print("No body found big enough to follow: only the feet part can be made, with --feet")
    # the camera's path, frame by frame, so that the ground stays put
    M = np.eye(3); line = None
    if a.feet: line = np.array([float(x) for x in a.feet.split(",")]).reshape(2, 2) / big
    elif seen:
        ground = [max(T[i]["p"][j, 1] for j in (29, 30, 31, 32)) for i in seen if T[i]["v"][[29, 30, 31, 32]].max() > .6 and T[i]["p"][29:33, 1].max() < H - 3]
        if len(ground) > fps * .5: y = float(np.percentile(ground, 60)) - 2; line = np.array([[0, y], [W, y]])
    if line is not None:
        d = line[1] - line[0]; n = np.array([-d[1], d[0]]) / np.linalg.norm(d); base = line[0] + np.linspace(0, 1, w)[:, None] * d; rows = []; last = None
        for f, q in pics:
            g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
            if last is not None:
                box = (0, 0, 0, 0)
                if q: p = q["p"][q["v"] > .4]; box = (*(p.min(0) - 15).astype(int), *(p.max(0) + 15).astype(int))
                c = camera(last, g, box); M = np.vstack([c, [0, 0, 1]]) @ M if c is not None else M
            last = g; s = np.zeros((w, 3), np.float32)
            for k in range(-6, 3): p = (np.c_[base + n * k, np.ones(w)] @ M.T)[:, :2].astype(np.float32); s += cv2.remap(f, p[None], None, cv2.INTER_LINEAR)[0]
            rows.append(s / 9)
        t = np.array(rows).astype(np.uint8); out += [np.full((14, w, 3), 255, np.uint8), cv2.resize(t, (w, max(240, min(900, len(t) * 6))), interpolation=cv2.INTER_NEAREST)]
    else: print("The feet aren't in the picture for long enough. If they are, give the ground with --feet")
    if not out: sys.exit("Nothing to show")
    cv2.imwrite(a.out, np.vstack(out), [1, 90]); print("saved", a.out)
if __name__ == "__main__": main()
