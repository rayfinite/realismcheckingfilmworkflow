#!/usr/bin/env python3
"""Does this face look photographed? Measures faces beside real photographs, at one scale.

  realism_check.py measure --real archive/*.jpg --new cast/*.webp       numbers, and what is out of range
  realism_check.py sheet --real archive/*.jpg --new cast/*.webp --out compare.jpg     faces side by side
  realism_check.py eyes cast/*.webp --out eyes.jpg                      both eyes of every picture, large
  realism_check.py ears cast/*.webp --out ears.jpg                      both sides of every head, large
  realism_check.py soften portrait.webp --out reference.jpg             the soft reference to draw from

--real: scans of real photographs of people of that age, work and time, from an archive (large files,
faces at least 200 pixels high). Without --real the ranges from 1940s colour slides are used.

fine     detail one or two pixels wide when the face is 520 pixels high. Too much is the carved,
         leathery look of generated skin. Real slides gave 0.7 to 1.9; faces a filmmaker rejected as
         "artificial" gave 3.0 to 4.4, and more after every edit.
range    difference between the light and the dark side. Under about 20 the light is flat.
chroma   strength of the skin colour. Compare it with your own real photographs.

A number is a warning, not a verdict: beards, grain and rain raise "fine", blur lowers it. Look at the
sheets at full size. The aim is a picture that looks right to an audience. This does not tell you
whether a detector will recognise it, and AI labels stay on.
Needs: pip install opencv-python-headless numpy. Downloads one public OpenCV model once.
"""
import argparse, glob, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_check import model

SLIDES = dict(fine=(0.7, 1.9), range=(20, 60))
GREY = (90, 90, 90)

def load(p):
    i = cv2.imread(p, cv2.IMREAD_UNCHANGED)
    if i is None: return None
    if i.dtype == np.uint16: i = (i >> 8).astype(np.uint8)
    if i.ndim == 2: i = cv2.cvtColor(i, cv2.COLOR_GRAY2BGR)
    return i[:, :, :3]

def find(D, i):
    s = min(1, 1200 / max(i.shape[:2])); sm = cv2.resize(i, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else i
    D.setInputSize((sm.shape[1], sm.shape[0])); _, f = D.detect(sm)
    return None if f is None else max(f, key=lambda x: x[2] * x[3])[:14] / s

def scaled(i, k, pad):
    j = cv2.resize(i, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    return cv2.copyMakeBorder(j, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=GREY)

def crop(i, f):
    k = 520 / f[3]; j = scaled(i, k, 420); x, y = int((f[0] + f[2] / 2) * k) + 420, int((f[1] + f[3] / 2) * k) + 420
    return j[y - 400:y + 400, x - 400:x + 400]

def numbers(c):
    L = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32); l = L[:, :, 0] / 2.55
    m = np.zeros(l.shape, np.uint8); cv2.ellipse(m, (400, 410), (175, 225), 0, 0, 360, 1, -1); m = m > 0
    lo, hi = np.percentile(cv2.GaussianBlur(l, (0, 0), 8)[m], [10, 90])
    return dict(fine=float((l - cv2.GaussianBlur(l, (0, 0), 1.5))[m].std()), range=float(hi - lo),
                chroma=float(np.hypot(L[:, :, 1] - 128, L[:, :, 2] - 128)[m].mean()))

def label(im, t):
    cv2.putText(im, t, (10, 30), 0, .8, (0, 0, 0), 5, cv2.LINE_AA); cv2.putText(im, t, (10, 30), 0, .8, (255, 255, 255), 2, cv2.LINE_AA); return im

def grid(tiles, n):
    h, w = tiles[0].shape[:2]; tiles = tiles + [np.full((h, w, 3), 30, np.uint8)] * (-len(tiles) % n)
    return np.vstack([np.hstack(tiles[i:i + n]) for i in range(0, len(tiles), n)])

def files(names):
    return [q for n in names or [] for q in (sorted(glob.glob(n)) or [n])]

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sub = a.add_subparsers(dest="do", required=True)
    for n in ("measure", "sheet"):
        s = sub.add_parser(n); s.add_argument("--real", nargs="+"); s.add_argument("--new", nargs="+", required=True)
        if n == "sheet": s.add_argument("--out", required=True)
    for n in ("eyes", "ears"):
        s = sub.add_parser(n); s.add_argument("files", nargs="+"); s.add_argument("--out", required=True)
    s = sub.add_parser("soften"); s.add_argument("file"); s.add_argument("--out", required=True); s.add_argument("--width", type=int, default=1280); s.add_argument("--blur", type=float, default=.9)
    a = a.parse_args()

    if a.do == "soften":
        i = load(a.file)
        if i is None: sys.exit(f"Can't read {a.file}")
        i = cv2.resize(i, (a.width, round(i.shape[0] * a.width / i.shape[1])), interpolation=cv2.INTER_AREA)
        cv2.imwrite(a.out, cv2.GaussianBlur(cv2.fastNlMeansDenoisingColored(i, None, 7, 7, 7, 21), (0, 0), a.blur), [1, 93]); return print("saved", a.out)

    D = cv2.FaceDetectorYN.create(model("face_detection_yunet_2023mar.onnx"), "", (320, 320), .6, .3, 50)
    def each(names):
        for p in files(names):
            i = load(p); f = None if i is None else find(D, i)
            if f is None or f[3] < 60: print(f"{os.path.basename(p)[:34]:36} no face large enough to judge"); continue
            yield os.path.basename(p), i, f

    if a.do in ("eyes", "ears"):
        rows = []
        for n, i, f in each(a.files):
            if a.do == "eyes":
                k = 2300 / f[3]; j = scaled(i, k, 700); at = [(f[4], f[5]), (f[6], f[7])]; w, h = 340, 170
            else:
                k = 900 / f[3]; j = scaled(i, k, 700); y = (f[5] + f[9] + f[7] + f[9]) / 4; at = [(f[0], y), (f[0] + f[2], y)]; w, h = 260, 300
            c = [j[int(y * k) + 700 - h:int(y * k) + 700 + h, int(x * k) + 700 - w:int(x * k) + 700 + w] for x, y in at]
            rows.append(label(np.hstack([cv2.resize(q, (2 * w, 2 * h)) for q in c]), n))
        if not rows: sys.exit("nothing to show")
        cv2.imwrite(a.out, grid(rows, 1 if len(rows) < 6 else 2)); return print("saved", a.out)

    real = [(n, crop(i, f)) for n, i, f in each(a.real)]; new = [(n, crop(i, f)) for n, i, f in each(a.new)]
    R = [numbers(c) for _, c in real]; N = [numbers(c) for _, c in new]
    lim = {k: (min(r[k] for r in R), max(r[k] for r in R)) for k in SLIDES} if len(R) >= 4 else dict(SLIDES)
    if R and len(R) < 4: print("note: fewer than 4 real faces, so the slide ranges are used")
    if a.do == "sheet":
        t = [label(cv2.resize(c, (480, 480), interpolation=cv2.INTER_AREA), f"{g} {q['fine']:.1f}  {n[:22]}") for g, s, Q in (("REAL", real, R), ("NEW", new, N)) for (n, c), q in zip(s, Q)]
        if not t: sys.exit("nothing to show")
        cv2.imwrite(a.out, grid(t, 4)); return print("saved", a.out)
    print(f"{'':36} {'fine':>6} {'range':>6} {'chroma':>6}"); bad = 0
    for (n, _), q in zip(real, R): print(f"{n[:34]:36} {q['fine']:6.2f} {q['range']:6.1f} {q['chroma']:6.1f}  real")
    for (n, _), q in zip(new, N):
        w = []
        if q["fine"] > lim["fine"][1] * 1.05: w.append("too much fine detail: start again from the soft reference and ask for less")
        if q["fine"] < lim["fine"][0] * .5: w.append("very smooth: blurred or waxy, look at it")
        if q["range"] < min(20, lim["range"][0]): w.append("flat light")
        bad += bool(w); print(f"{n[:34]:36} {q['fine']:6.2f} {q['range']:6.1f} {q['chroma']:6.1f}  {'; '.join(w) or 'inside the real range'}")
    print(f"real range used: fine {lim['fine'][0]:.2f} to {lim['fine'][1]:.2f}; light-to-dark in the real ones {lim['range'][0]:.0f} to {lim['range'][1]:.0f}")
    sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
