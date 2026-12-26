#!/usr/bin/env python3
"""Clean 1960s widescreen lens look: soft edges, a little barrel bend, warm tan palette, blue skies, fine grain,
tiny film-gate jitter. No dust, scratches, red wash or heavy shake.

  python3 vintage_look.py in.mp4 out.mp4                 # keeps the picture size and the sound
  python3 vintage_look.py in.mp4 out.mp4 --scope 0.5     # also crop to 2.39:1 (0 = keep top, 1 = keep bottom)
  python3 vintage_look.py in.mp4 test.jpg --at 1.5       # before/after still: always check this first
Options: --amount 0-1 (default 1), --jitter px at 1600 wide (default 0 = none; 0.33 is a hint of film gate).
Run it once, on the finished cut without titles. Running it twice doubles everything.
"""
import argparse, subprocess, sys, os
import cv2, numpy as np
class Look:
    def __init__(s, W, H, amount=1., jitter=0.):
        s.W, s.H, s.a = W, H, amount; s.rng = np.random.default_rng(11); k = W/1600
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u = (xx-W/2)/(W/2); v = (yy-H/2)/(W/2); rr = u*u+v*v
        def m(ca):
            q = (1+.030*rr+ca*rr)/1.018; return cv2.convertMaps(((u*q+1)*W/2).astype(np.float32), (v*q*(W/2)+H/2).astype(np.float32), cv2.CV_16SC2)
        s.M = [m(c) for c in (-.0009, 0, .0009)]; r2 = u*u+((yy-H/2)/(H/2))**2*.5
        e = np.clip((np.sqrt(r2)-.62)/.6, 0, 1)**1.6*.42; s.ED = cv2.merge([(255*e).astype(np.uint8)]*3); s.EI = 255-s.ED
        s.FL = cv2.merge([np.clip(255*(1-.075*r2), 0, 255).astype(np.uint8)]*3); s.G = []; s.k = k
        for _ in range(8):
            g = cv2.GaussianBlur(s.rng.normal(0, 1, (H+64, W+64)).astype(np.float32), (0, 0), max(.5, .8*k)); s.G.append(np.clip(128+g/g.std()*3.2, 0, 255).astype(np.uint8))
        j = s.rng.normal(0, 1, (960, 2)); j = .6*j+.4*np.roll(j, 1, 0); s.J = j/j.std()*jitter*k
        def cv(lo, hi, g):
            a = (np.arange(256)/255.)**g; return np.clip(255*(lo+(hi-lo)*(.66*a+.34*a*a*(3-2*a))), 0, 255).astype(np.uint8)
        s.L = [cv(.030, .935, 1.02), cv(.022, .945, 1.), cv(.024, .985, .95)]
    def __call__(s, src, i=0):
        W, H = s.W, s.H; f = cv2.merge([cv2.remap(c, *s.M[n], cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE) for n, c in enumerate(cv2.split(src))])
        b = cv2.GaussianBlur(f, (0, 0), 2*s.k); f = cv2.add(cv2.multiply(f, s.EI, scale=1/255.), cv2.multiply(b, s.ED, scale=1/255.))
        q = cv2.resize(f, (W//4, H//4), interpolation=cv2.INTER_AREA); f = cv2.addWeighted(f, .945, cv2.resize(cv2.GaussianBlur(q, (0, 0), 6*s.k), (W, H)), .055, 0)
        h, sa, v = cv2.split(cv2.cvtColor(f, cv2.COLOR_BGR2HSV)); t = np.ones(180, np.float32); t[:28] = t[173:] = 1.10; t[89:125] = 1.12; t[34:86] = .72
        sh = np.arange(180); sh[89:125] -= 1; sh[34:86] -= 5; pad = lambda x: np.concatenate([x, np.zeros(76, x.dtype)])
        sa = cv2.min(cv2.multiply(sa, cv2.LUT(h, pad(t*100).astype(np.uint8)), scale=.01), 235); h = cv2.LUT(h, pad(sh).astype(np.uint8))
        f = cv2.cvtColor(cv2.merge([h, sa, v]), cv2.COLOR_HSV2BGR); f = cv2.merge([cv2.LUT(x, l) for x, l in zip(cv2.split(f), s.L)]); f = cv2.multiply(f, s.FL, scale=1/255.)
        if s.a < 1: f = cv2.addWeighted(f, s.a, src, 1-s.a, 0)
        y, x = s.rng.integers(0, 64, 2); f = cv2.addWeighted(f, 1, cv2.merge([s.G[s.rng.integers(8)][y:y+H, x:x+W]]*3), s.a, -128*s.a)
        jx, jy = s.J[i % 960]; z = 1.004; return cv2.warpAffine(f, np.float32([[z, 0, -(z-1)*W/2+jx], [0, z, -(z-1)*H/2+jy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("src"); p.add_argument("out")
    p.add_argument("--scope", type=float); p.add_argument("--amount", type=float, default=1.); p.add_argument("--jitter", type=float, default=0.); p.add_argument("--at", type=float); a = p.parse_args()
    if os.path.abspath(a.src) == os.path.abspath(a.out): sys.exit("Write to a new file, never over the original")
    V = cv2.VideoCapture(a.src); w, h = int(V.get(3)), int(V.get(4)); fps = V.get(5)
    if not w: sys.exit(f"Cannot read {a.src}")
    ph = min(h, int(round(w/2.39/2)*2)) if a.scope is not None else h; y = int((h-ph)*(a.scope or 0)); L = Look(w, ph, a.amount, a.jitter)
    if a.at is not None:
        V.set(cv2.CAP_PROP_POS_MSEC, a.at*1000); ok, f = V.read(); ok or sys.exit("No frame at that time"); f = f[y:y+ph]
        cv2.imwrite(a.out, np.vstack([f, np.zeros((12, w, 3), np.uint8), L(f)]), [1, 94]); return
    rate = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", a.src], capture_output=True, text=True).stdout.strip() or str(fps)
    tmp = os.path.splitext(a.out)[0]+".part.mp4"
    P = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{ph}", "-r", rate, "-i", "-", "-i", a.src, "-map", "0:v", "-map", "1:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    n = 0
    while True:
        ok, f = V.read()
        if not ok: break
        P.stdin.write(cv2.cvtColor(L(f[y:y+ph], n), cv2.COLOR_BGR2RGB).tobytes()); n += 1
    P.stdin.close()
    if P.wait() or not n: sys.exit("The render failed; the original is untouched")
    os.replace(tmp, a.out); print(f"{n} frames -> {a.out}")
if __name__ == "__main__": main()
