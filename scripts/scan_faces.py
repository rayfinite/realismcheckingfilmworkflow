#!/usr/bin/env python3
"""Finds photos in an archive folder whose faces are large and sharp enough to learn from or to look at.

  scan_faces.py --base ARCHIVE --out faces.csv loc=photos-loc/jpg anefo=photos-anefo
  scan_faces.py --base ARCHIVE --out faces.csv --sheet sheet.jpg --min 200 --colour loc=...     best faces, side by side

Reads only; writes the csv and the sheet. Run it again and it goes on where it stopped.
fh = face height in pixels, sharp = how crisp the face is, grey = 1 for black and white.
Afterwards a person must look: no children, nobody famous, no soft or retouched portraits, no film stars.
Needs: pip install opencv-python-headless numpy. Downloads one public OpenCV model once.
"""
import argparse, csv, glob, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_check import model
K = ["set", "file", "w", "h", "faces", "score", "x", "y", "fw", "fh", "eye_gap", "sharp", "grey"]
read = lambda p: cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)  # also works with accents in Windows paths

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("sets", nargs="+", help="name=folder, relative to --base"); a.add_argument("--base", required=True); a.add_argument("--out", required=True)
    a.add_argument("--sheet"); a.add_argument("--min", type=int, default=200); a.add_argument("--colour", action="store_true"); a.add_argument("--count", type=int, default=60); a = a.parse_args()
    D = cv2.FaceDetectorYN.create(model("face_detection_yunet_2023mar.onnx"), "", (320, 320), .7, .3, 50); done = set()
    if os.path.exists(a.out): done = {r["file"] for r in csv.DictReader(open(a.out, encoding="utf-8"))}
    new = not os.path.exists(a.out); F = open(a.out, "a", newline="", encoding="utf-8"); W = csv.DictWriter(F, K); n = 0
    if new: W.writeheader()
    names = [s.split("=", 1) for s in a.sets]
    for name, d in names:
        for p in sorted(p for e in ("jpg", "jpeg", "png", "webp", "tif") for p in glob.glob(os.path.join(a.base, d, "**", "*." + e), recursive=True)):
            rel = os.path.relpath(p, a.base)
            if rel in done: continue
            try: i = read(p)
            except Exception: i = None
            if i is None: continue
            s = min(1, 1280 / max(i.shape[:2])); sm = cv2.resize(i, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else i
            D.setInputSize((sm.shape[1], sm.shape[0])); _, f = D.detect(sm); r = dict(set=name, file=rel, w=i.shape[1], h=i.shape[0], faces=0 if f is None else len(f))
            if f is not None:
                b = max(f, key=lambda z: z[2] * z[3]); x, y, w, h = (max(0, int(v / s)) for v in b[:4]); c = i[y:y + h, x:x + w]
                if c.size:
                    q = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(float); g = cv2.resize(cv2.cvtColor(c, cv2.COLOR_BGR2GRAY), (256, 320))
                    r.update(score=round(float(b[14]), 2), x=x, y=y, fw=w, fh=h, eye_gap=round(float(np.hypot(b[4] - b[6], b[5] - b[7]) / s), 1),
                             sharp=round(float(cv2.Laplacian(g, cv2.CV_64F).var()), 1), grey=int(np.hypot(q[:, :, 1] - 128, q[:, :, 2] - 128).mean() < 4))
            W.writerow(r); n += 1
            if n % 200 == 0: F.flush(); print(n, "photos", flush=True)
    F.close(); R = list(csv.DictReader(open(a.out, encoding="utf-8")))
    for name, _ in names:
        t = [r for r in R if r["set"] == name]; b = [r for r in t if r["fh"]]
        print(f"{name}: {len(t)} photos, {len(b)} with a face |", *[f"{m} px or more: {sum(int(r['fh']) >= m for r in b)}" for m in (100, 200, 300, 500)], f"| in colour, 200 px or more: {sum(int(r['fh']) >= 200 and r['grey'] == '0' for r in b)} | largest picture {max((int(r['w']), int(r['h'])) for r in t) if t else '-'}")
    if a.sheet:
        P = [r for r in R if r["fh"] and int(r["fh"]) >= a.min and (not a.colour or r["grey"] == "0")]; P = sorted(P, key=lambda r: -float(r["score"]) * min(int(r["fh"]), 500))[:a.count]; T = []
        for r in P:
            i = read(os.path.join(a.base, r["file"])); x, y, w, h = (int(r[k]) for k in ("x", "y", "fw", "fh")); m = int(h * .35)
            c = i[max(0, y - m):y + h + m, max(0, x + w // 2 - h // 2 - m):x + w // 2 + h // 2 + m]; c = cv2.resize(c, (200, 200), interpolation=cv2.INTER_AREA)
            cv2.putText(c, f"{r['fh']} {os.path.splitext(os.path.basename(r['file']))[0][-14:]}", (3, 194), 0, .4, (0, 255, 255), 1, cv2.LINE_AA); T.append(c)
        if T:
            T += [np.zeros((200, 200, 3), np.uint8)] * (-len(T) % 10); cv2.imencode(".jpg", np.vstack([np.hstack(T[k:k + 10]) for k in range(0, len(T), 10)]), [1, 88])[1].tofile(a.sheet); print("sheet with", len(P), "faces")
if __name__ == "__main__": main()
