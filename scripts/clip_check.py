#!/usr/bin/env python3
"""Measure one filmed clip before anybody judges it: what the eye misses on the first watch.

  python3 clip_check.py take.mp4 --ref mara.jpg --seconds 8 --move in --sheet take.jpg
  python3 clip_check.py clips/*.mp4 --ref mara.jpg --log takes.csv
  python3 clip_check.py take.mp4 --first start.png --last end.png     # did it start and end on the approved pictures?
  python3 clip_check.py take2.mp4 --after take1.mp4                   # light and colour across the cut

It reports: length, frame rate, frozen or repeated frames, a cut nobody ordered, flicker, light that jumps or drifts,
what the camera does second by second, shake, sudden jerks, surfaces that boil, sharpness that falls away, and the
face from start to end (against --ref, and against itself).
ok = inside the limits. LOOK = watch that second yourself. FAULT = don't use the clip as it is.
It can't see wrong hands, sliding feet, objects that change, or bad acting: those are the watching passes in references/shots.md.
Needs: pip install opencv-python-headless numpy. Compares a film's own invented characters, never real people.
"""
import argparse, csv, os, subprocess, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import face_check as FC
W = 640                                   # working width; pixel results are given for a picture 1600 wide
LIMIT = dict(face=.45, face_ok=.50, self=.45, shake=1.2, flicker=1.0, jump=4.0, drift=9.0, skin=7.0, boil=1.7, soft=.3, jerk=7.0)

def read(path):
    v = cv2.VideoCapture(path); fps = v.get(cv2.CAP_PROP_FPS) or 24; F = []
    while True:
        ok, f = v.read()
        if not ok: break
        F.append(f)
    return F, fps
def small(f): return cv2.resize(f, (W, int(round(f.shape[0]*W/f.shape[1]/2))*2), interpolation=cv2.INTER_AREA)
def smooth(x, s):
    x = np.asarray(x, float); r = max(1, int(3*s)); k = np.exp(-.5*(np.arange(-r, r+1)/s)**2); k /= k.sum()
    return np.convolve(np.pad(x, r, mode="edge"), k, "valid")

def camera(G):
    """per frame: move right, move up (share of the picture width), zoom, turn, share of points that agree"""
    out = [(0, 0, 1, 0, 1)]
    for a, b in zip(G, G[1:]):
        p = cv2.goodFeaturesToTrack(a, 500, .01, 8); r = (0, 0, 1, 0, 0)
        if p is not None and len(p) >= 12:
            q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(21, 21), maxLevel=4); k = st.ravel() == 1; p, q = p[k], q[k]
            # a background that doesn't move at all, seen in several places near the edge, means the camera stands still
            z0 = np.hypot(*(q-p).reshape(-1, 2).T) < .2 if len(p) else np.zeros(0, bool); c0 = (p.reshape(-1, 2)[z0]/[W/8, a.shape[0]/5]).astype(int); edge = {(x, y) for x, y in c0 if x in (0, 7) or y in (0, 4)}
            if len(p) >= 12 and len(edge) >= 6 and z0.mean() > .2: out.append((0, 0, 1, 0, 1)); continue
            if len(p) >= 12:
                M, inl = cv2.estimateAffinePartial2D(p, q, method=cv2.RANSAC, ransacReprojThreshold=1.0)
                if M is not None:
                    c = np.array([a.shape[1]/2, a.shape[0]/2]); d = M[:, :2]@c+M[:, 2]-c
                    r = (-d[0]/W, d[1]/W, float(np.hypot(M[0, 0], M[1, 0])), float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))), float(inl.mean()))
        out.append(r)
    return np.array(out)
def name(dx, dy, z, sec):
    """words for a stretch of camera movement; below about 1% of the width in a second it counts as still"""
    w = []; t = .011*sec
    if z > 1+t*1.3: w.append("in")
    if z < 1-t*1.3: w.append("out")
    if abs(dx) > t: w.append("right" if dx > 0 else "left")
    if abs(dy) > t: w.append("up" if dy > 0 else "down")
    return "+".join(w) or "still"

def check(path, a, D, R, refs):
    F, fps = read(path); n = len(F); rows = []; add = lambda what, val, v: rows.append((what, val, v))
    if n < 12: return [("file", "can't be read or shorter than half a second", "FAULT")], None
    S = [small(f) for f in F]; G = [cv2.cvtColor(s, cv2.COLOR_BGR2GRAY) for s in S]; T = lambda i: f"{i/fps:.1f} s"
    sec = n/fps; add("length", f"{sec:.2f} s, {fps:g} frames a second, {F[0].shape[1]}x{F[0].shape[0]}", "ok" if not a.seconds or abs(sec-a.seconds) < .3 else "LOOK")
    # changes from frame to frame
    B = [cv2.GaussianBlur(g, (0, 0), 1.2) for g in G]
    d = np.array([0.]+[float(cv2.absdiff(x, y).mean()) for x, y in zip(B, B[1:])]); d[0] = d[1]
    H = [cv2.calcHist([s], [0, 1, 2], None, [8]*3, [0, 256]*3).ravel()/s[..., 0].size for s in S]
    hd = np.array([0.]+[1-float(np.minimum(x, y).sum()) for x, y in zip(H, H[1:])])
    C = camera(G); med = np.array([np.median(d[max(0, i-6):i+7]) for i in range(n)])
    leap = (np.abs(np.log(C[:, 2])) > .08) | (np.hypot(C[:, 0], C[:, 1]) > .06) | (C[:, 4] < .3)   # also between two sizes of the same scene, where the colours hardly change
    cuts = [i for i in range(1, n) if d[i] > 5 and d[i] > 4*med[i] and leap[i]]
    add("cut inside the clip", ", ".join(T(i) for i in cuts) or "none", "FAULT" if cuts and not a.cuts else "ok")
    near = lambda i: any(abs(i-c) <= 1 for c in cuts)
    rep = [i for i in range(1, n) if d[i] < .12*med[i] and med[i] > .5]; still = d < .03; run = best = at = 0
    for i, s in enumerate(still):
        run = run+1 if s else 0
        if run > best: best, at = run, i
    add("repeated frames", f"{len(rep)} of {n}"+(", every "+f"{np.median(np.diff(rep)):.0f}. frame: slowed down or converted" if len(rep) > n*.08 else ""), "FAULT" if len(rep) > n*.08 else "LOOK" if len(rep) > 1 else "ok")
    add("frozen picture", f"{best/fps:.1f} s, ends at {T(at)}" if best >= 5 else "none", "FAULT" if best >= 5 else "ok")
    # light
    b = np.array([float(g.mean()) for g in G]); q = np.array([float(np.median(b[max(0, i-3):i+4])) for i in range(n)]); fl = b-smooth(b, fps*.12)
    keep = np.array([not any(abs(i-c) <= fps*.3 for c in cuts) for i in range(n)]); e = int(fps*.2); keep[:e] = keep[-e:] = False
    flick = float(np.sqrt((fl[keep]**2).mean())) if keep.any() else 0
    add("flicker", f"{flick:.2f} levels", "ok" if flick < LIMIT["flicker"] else "LOOK")
    lag = max(1, round(fps/12)); jm = [i for i in range(lag, n) if abs(b[i]-b[i-lag]) > LIMIT["jump"]*(1 if b.mean() < 90 else 1.5) and not any(i-lag <= c <= i for c in cuts)]
    first = [i for k, i in enumerate(jm) if not k or i-jm[k-1] > fps*.3]
    add("sudden change of light", ", ".join(T(i) for i in first[:5]) or "none", "LOOK" if first else "ok")
    lab = lambda i, j: cv2.cvtColor(np.float32(np.mean(S[i:j], 0)/255), cv2.COLOR_BGR2LAB).reshape(-1, 3).mean(0); h = max(3, int(fps*.4))
    dl = lab(n-h, n)-lab(0, h)
    # camera
    kk = np.array([not near(i) for i in range(n)]); X = np.cumsum(np.where(kk, C[:, 0], 0)); Y = np.cumsum(np.where(kk, C[:, 1], 0)); Z = np.cumsum(np.where(kk, np.log(C[:, 2]), 0))
    parts = []; step = int(round(fps))
    for i in range(0, n-step//2, step):
        j = min(n-1, i+step); t = (j-i)/fps; w = name(X[j]-X[i], Y[j]-Y[i], np.exp(Z[j]-Z[i]), t)
        if parts and parts[-1][2] == w: parts[-1][1] = j
        else: parts.append([i, j, w])
    sure = float(np.median(C[1:, 4])); said = ", ".join(f"{i/fps:.0f}-{j/fps:.0f} s {w}" for i, j, w in parts); words = {x for *_, w in parts for x in w.split("+")}
    want = set((a.move or "").replace("+", ",").split(","))-{"", "any"}; bad = want and (not want <= words | ({"still"} if words == {"still"} else set()) or (words-want-{"still"}))
    add("camera", said+(f" (only {sure:.0%} of the points agree: people fill the picture, look yourself)" if sure < .4 else ""), "LOOK" if bad else "ok")
    add("in all", f"{'in' if Z[-1] > 0 else 'out'} x{np.exp(abs(Z[-1])):.2f}, sideways {X[-1]:+.0%}, up {Y[-1]:+.0%}", "")
    s = fps*.12; res = np.hypot(X-smooth(X, s), Y-smooth(Y, s)); sh = float(np.sqrt((res[keep]**2).mean()))*1600 if keep.any() else 0
    add("shake", f"{sh:.2f} px at 1600 wide"+(" (or people moving close to the lens)" if sure < .5 else ""), "ok" if sh < (a.shake or LIMIT["shake"]) else "LOOK")
    vel = np.hypot(np.diff(C[:, 0]), np.diff(C[:, 1]))*1600; jk = [i+1 for i in range(len(vel)) if vel[i] > LIMIT["jerk"] and C[i+1, 4] > .5 and not near(i+1) and not near(i)]
    first = [i for k, i in enumerate(jk) if not k or i-jk[k-1] > fps*.3]
    add("jerks", ", ".join(T(i) for i in first[:5]) or "none", "LOOK" if first else "ok")
    moved = abs(X[-1])+abs(Y[-1])+abs(Z[-1]) > .12
    add("light from first to last second", f"brightness {dl[0]:+.0f}, red-green {dl[1]:+.0f}, yellow-blue {dl[2]:+.0f}"+(", but the camera moved" if moved else ""), "ok" if (moved or np.linalg.norm(dl) < LIMIT["drift"]) and np.hypot(*dl[1:]) < 6 else "LOOK")
    # boiling surfaces: lay three frames on top of each other, look at parts where nothing moves
    vals = []
    for i in range(2, n-2, max(1, n//40)):
        if any(near(k) for k in (i, i+1)): continue
        def lay(k, back):
            z, th = (C[i+1, 2], C[i+1, 3]) if not back else (1/C[i, 2], -C[i, 3]); dx, dy = (-C[i+1, 0], C[i+1, 1]) if not back else (C[i, 0], -C[i, 1])
            c, s_ = z*np.cos(np.radians(th)), z*np.sin(np.radians(th)); cx, cy = W/2, G[0].shape[0]/2
            M = np.float32([[c, -s_, cx-c*cx+s_*cy+dx*W], [s_, c, cy-s_*cx-c*cy+dy*W]]); return cv2.warpAffine(B[k], M, (W, G[0].shape[0]), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        p, c0, q_ = lay(i-1, True), B[i].astype(np.float32), lay(i+1, False); acc = np.abs(2*c0-p-q_)/2; mot = np.abs(q_-p); m = (min(acc.shape[0]//20, 18), 32)
        t = lambda x: cv2.resize(x, (m[1], m[0]), interpolation=cv2.INTER_AREA).ravel(); tx = t(np.abs(cv2.Laplacian(c0, cv2.CV_32F))); quiet = (t(mot) < 3) & (tx > np.median(tx))
        if quiet.sum() > 8: vals.append(float(np.percentile(t(acc)[quiet], 90)))
    boil = float(np.median(vals)) if vals else 0
    add("surfaces that boil", f"{boil:.2f} levels" if vals else "can't be measured: everything moves", "ok" if boil < LIMIT["boil"] else "LOOK")
    # sharpness, on the sharpest tenth of the picture
    sharp = []
    for i in np.linspace(2, n-3, 9).astype(int):
        l = np.abs(cv2.Laplacian(cv2.cvtColor(F[i], cv2.COLOR_BGR2GRAY), cv2.CV_32F)); t = cv2.resize(l, (32, 18), interpolation=cv2.INTER_AREA); sharp.append(float(np.percentile(t, 90)))
    lo = min(sharp)/max(max(sharp), 1e-6); add("sharpness", f"weakest moment {lo:.0%} of the best, at {T(int(np.linspace(2, n-3, 9)[int(np.argmin(sharp))]))}", "ok" if lo > LIMIT["soft"] else "LOOK")
    # faces, three times a second
    def faces(im):
        s = min(1, 1280/im.shape[1]); im = cv2.resize(im, None, fx=s, fy=s) if s < 1 else im; D.setInputSize((im.shape[1], im.shape[0])); _, f = D.detect(im)
        return [] if f is None else [(R.feature(c := R.alignCrop(im, x)).copy(), float(x[2]*x[14]**4), float(x[2]/im.shape[1]), cv2.cvtColor(np.float32(c[40:92, 30:82]/255), cv2.COLOR_BGR2LAB).reshape(-1, 3).mean(0)) for x in f if x[2] > 38]
    cos = lambda x, y: float(R.match(x, y, cv2.FaceRecognizerSF_FR_COSINE)); idx = sorted({int(x) for x in np.linspace(1, n-2, max(6, int(sec*3)))}); seen = [(i, faces(F[i])) for i in idx]; track = []
    main = refs or None
    if not main:
        big = [(f[1], f[0]) for _, fs in seen for f in fs]
        main = [max(big, key=lambda x: x[0])[1]] if big else None
    if main:
        for i, fs in seen:
            if fs: s_, f = max(((max(cos(r, f[0]) for r in main), f) for f in fs), key=lambda x: x[0]); track.append((i, s_, f[2], f[0], f[3]))
    if refs:
        t = [x for x in track if x[1] >= .3]; low = [x for x in track if x[1] < LIMIT["face"]]
        if len(t) < 3 and len(track) >= 3: add("face against the portrait", f"only other faces, best {max(x[1] for x in track):.2f}: not this person, or turned away all the time", "FAULT")
        elif len(t) < 3: add("face against the portrait", "no face large enough to read", "LOOK")
        else:
            m = float(np.median([x[1] for x in track])); w = min(track, key=lambda x: x[1])
            add("face against the portrait", f"middle {m:.2f}, lowest {w[1]:.2f} at {T(w[0])}, readable in {len(track)} of {len(seen)} looks", "FAULT" if m < LIMIT["face"] else "LOOK" if low or m < LIMIT["face_ok"] else "ok")
    t = [x for x in track if x[1] >= .3]
    if len(t) >= 4:
        e = t[:max(1, len(t)//4)], t[-max(1, len(t)//4):]; s_ = float(np.median([cos(x[3], y[3]) for x in e[0] for y in e[1]]))
        add("same face at start and end", f"{s_:.2f}, face {t[0][2]:.0%} of the width at the start, {t[-1][2]:.0%} at the end", "ok" if s_ >= LIMIT["self"] else "LOOK")
        k = np.mean([x[4] for x in e[1]], 0)-np.mean([x[4] for x in e[0]], 0); add("skin from start to end", f"brightness {k[0]:+.0f}, red-green {k[1]:+.0f}, yellow-blue {k[2]:+.0f}", "ok" if np.hypot(*k[1:]) < LIMIT["skin"] else "LOOK")
    k = [len(fs) for _, fs in seen]; add("faces in the picture", f"{min(k)} to {max(k)}", "")
    # approved pictures
    def pic(p, frame, what):
        im = cv2.imread(p)
        if im is None: add(what, f"can't read {p}", "LOOK"); return
        im = small(im); f = small(frame); im = cv2.resize(im, (f.shape[1], f.shape[0])); o = cv2.ORB_create(2500); (k1, d1), (k2, d2) = (o.detectAndCompute(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), None) for x in (im, f)); M = None
        if d1 is not None and d2 is not None:
            g = [x[0] for x in cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d1, d2, k=2) if len(x) == 2 and x[0].distance < .78*x[1].distance]
            if len(g) >= 12: M, inl = cv2.estimateAffinePartial2D(np.float32([k1[x.queryIdx].pt for x in g]), np.float32([k2[x.trainIdx].pt for x in g]), ransacReprojThreshold=3)
        if M is None or inl.sum() < 12: add(what, "a different picture", "FAULT"); return
        z = float(np.hypot(M[0, 0], M[1, 0])); c = np.array([W/2, f.shape[0]/2]); mv = float(np.hypot(*(M[:, :2]@c+M[:, 2]-c)))/W; L = lambda x: cv2.cvtColor(np.float32(x/255), cv2.COLOR_BGR2LAB); w = cv2.warpAffine(im, M, (f.shape[1], f.shape[0])); on = cv2.warpAffine(np.full(im.shape[:2], 255, np.uint8), M, (f.shape[1], f.shape[0])) > 0
        dc = L(f)[on].mean(0)-L(w)[on].mean(0); add(what, f"moved {mv:.0%}, size x{z:.2f}, brightness {dc[0]:+.0f}, colour {np.hypot(*dc[1:]):.0f}", "ok" if mv < .04 and .94 < z < 1.07 and abs(dc[0]) < 5 and np.hypot(*dc[1:]) < 5 else "LOOK")
    if a.first: pic(a.first, F[0], "first frame and approved picture")
    if a.last: pic(a.last, F[-1], "last frame and approved picture")
    if a.after:
        P, _ = read(a.after); L = lambda x: cv2.cvtColor(np.float32(small(x)/255), cv2.COLOR_BGR2LAB).reshape(-1, 3).mean(0); dc = L(F[0])-L(P[-1])
        add("across the cut", f"brightness {dc[0]:+.0f}, red-green {dc[1]:+.0f}, yellow-blue {dc[2]:+.0f}", "ok" if abs(dc[0]) < 8 and np.hypot(*dc[1:]) < 6 else "LOOK")
    return rows, (F, fps, b, X, Y, Z, track, cuts)

def sheet(path, data, rows, out):
    F, fps, b, X, Y, Z, track, cuts = data; n = len(F); w = 1600; tw = w//5; th = int(tw*F[0].shape[0]/F[0].shape[1]); im = np.full((th*2+150+26*((len(rows)+1)//2)+40, w, 3), 24, np.uint8)
    for k, i in enumerate(np.linspace(0, n-1, 10).astype(int)):
        y, x = (k//5)*th, (k % 5)*tw; im[y:y+th, x:x+tw] = cv2.resize(F[i], (tw, th), interpolation=cv2.INTER_AREA); cv2.putText(im, f"{i/fps:.1f}s", (x+8, y+22), 0, .55, (0, 0, 0), 3, cv2.LINE_AA); cv2.putText(im, f"{i/fps:.1f}s", (x+8, y+22), 0, .55, (255,)*3, 1, cv2.LINE_AA)
    y0 = th*2+10; h = 130; xs = np.linspace(0, w-1, n)
    def line(v, col, lo, hi, x=xs): cv2.polylines(im, [np.int32(np.c_[x, y0+h-np.clip((np.asarray(v)-lo)/(hi-lo+1e-9), 0, 1)*h])], False, col, 2, cv2.LINE_AA)
    line(b, (120, 220, 255), max(0, b.min()-10), b.max()+10); m = max(.05, np.abs(np.r_[X, Y, Z]).max()); [line(v, c, -m, m) for v, c in ((X, (255, 160, 80)), (Y, (120, 255, 120)), (Z, (255, 120, 255)))]
    if track: line([t[1] for t in track], (80, 80, 255), 0, 1, xs[[t[0] for t in track]]); yy = int(y0+h-.45*h); cv2.line(im, (0, yy), (w, yy), (70, 70, 140), 1)
    for x, (t, c) in zip((8, 130, 270, 380, 500), (("brightness", (120, 220, 255)), ("sideways", (255, 160, 80)), ("up/down", (120, 255, 120)), ("in/out", (255, 120, 255)), ("face, line = limit", (80, 80, 255)))): cv2.putText(im, t, (x, y0+h+16), 0, .5, c, 1, cv2.LINE_AA)
    for k, (a, v, r) in enumerate(rows): cv2.putText(im, f"{r or '':5} {a}: {v}"[:100], (8+(k % 2)*(w//2), y0+h+44+(k//2)*26), 0, .46, dict(FAULT=(90, 90, 255), LOOK=(80, 200, 255)).get(r, (200, 200, 200)), 1, cv2.LINE_AA)
    cv2.imwrite(out, im, [1, 90])

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("files", nargs="+"); p.add_argument("--ref", action="append", help="approved portrait; repeat for more angles")
    p.add_argument("--seconds", type=float, help="ordered length"); p.add_argument("--move", help="planned camera: still, in, out, left, right, up, down, or several with a comma"); p.add_argument("--first"); p.add_argument("--last"); p.add_argument("--after", help="the clip before this one in the edit")
    p.add_argument("--cuts", action="store_true", help="cuts inside the clip are wanted"); p.add_argument("--shake", type=float, help="allowed shake, px at 1600 wide"); p.add_argument("--sheet", help="picture with ten frames and the curves (one file, or a folder for many clips)"); p.add_argument("--log", help="add a line per clip to this csv"); a = p.parse_args()
    D = cv2.FaceDetectorYN.create(FC.model("face_detection_yunet_2023mar.onnx"), "", (320, 320), .6, .3, 50); R = cv2.FaceRecognizerSF.create(FC.model("face_recognition_sface_2021dec.onnx"), ""); refs = []
    for r in a.ref or []:
        im = cv2.imread(r); s = min(1, 1280/im.shape[1]); im = cv2.resize(im, None, fx=s, fy=s); D.setInputSize((im.shape[1], im.shape[0])); _, f = D.detect(im)
        if f is None: sys.exit(f"No face found in {r}")
        refs.append(R.feature(R.alignCrop(im, max(f, key=lambda x: x[2]*x[14]**4))).copy())
    worst = 0
    for f in a.files:
        rows, data = check(f, a, D, R, refs); bad = [r for r in rows if r[2] == "FAULT"]; look = [r for r in rows if r[2] == "LOOK"]; worst |= bool(bad)
        print(f"\n{os.path.basename(f)}: "+(f"{len(bad)} fault, " if bad else "")+f"{len(look)} to look at"); [print(f"  {r or '':5} {x:34} {v}") for x, v, r in rows]
        if a.sheet and data: sheet(f, data, rows, os.path.join(a.sheet, os.path.splitext(os.path.basename(f))[0]+".jpg") if os.path.isdir(a.sheet) else a.sheet)
        if a.log:
            new = not os.path.exists(a.log)
            with open(a.log, "a", newline="", encoding="utf-8") as h:
                w = csv.writer(h); new and w.writerow(["clip", "measured", "faults", "look at", "watched by", "verdict", "best seconds", "why", "credits"]); w.writerow([os.path.basename(f), data and f"{len(data[0])/data[1]:.2f} s", "; ".join(f"{x}: {v}" for x, v, _ in bad), "; ".join(f"{x}: {v}" for x, v, _ in look), "", "", "", "", ""])
    sys.exit(1 if worst else 0)
if __name__ == "__main__": main()
