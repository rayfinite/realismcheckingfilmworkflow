#!/usr/bin/env python3
"""Cut out faces in the shape a reverse image search reads properly.

  python3 lookalike_crops.py cast/*.png --out crops
  python3 lookalike_crops.py street.png --only 1 --out crops     # only face 1, numbered from the left
  python3 lookalike_crops.py mara.png --tight --out crops        # when the search describes the hat

Writes one picture per face (street_1.jpg, street_2.jpg...) and sheet.jpg with all of them.
The crop is slightly wider than tall and close to the face. Tall crops, hats and clothes make the
search describe a chin, a scarf or a dress instead of the person.
Only for invented characters. Leave out children (use --only) and never use it on photos of real people.
Needs: pip install opencv-python-headless numpy. Uses the same face finder as face_check.py.
"""
import argparse, os, sys
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from face_check import model

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("files", nargs="+"); a.add_argument("--out", default="crops")
    a.add_argument("--only", type=int, action="append", help="face number from the left; repeat for more")
    a.add_argument("--tight", action="store_true", help="cut closer, to lose hats and collars")
    a.add_argument("--min", type=int, default=60, help="skip faces narrower than this many pixels"); a = a.parse_args()
    D = cv2.FaceDetectorYN.create(model("face_detection_yunet_2023mar.onnx"), "", (320, 320), .6, .3, 50)
    os.makedirs(a.out, exist_ok=True); tiles = []
    for p in a.files:
        im = cv2.imread(p)
        if im is None: print(f"{p}: can't read it"); continue
        H, W = im.shape[:2]; s = min(1, 1280 / W); small = cv2.resize(im, None, fx=s, fy=s) if s < 1 else im
        D.setInputSize((small.shape[1], small.shape[0])); _, f = D.detect(small)
        f = sorted((x[:4] / s for x in f if x[14] >= .75), key=lambda b: b[0]) if f is not None else []
        stem = os.path.splitext(os.path.basename(p))[0]; done = 0
        for n, (x, y, w, h) in enumerate(f, 1):
            if a.only and n not in a.only: continue
            if w < a.min: print(f"{stem} face {n}: too small to check ({int(w)} px)"); continue
            ch = min(h * (.92 if a.tight else 1.18), H); cw = min(ch * 1.12, W)
            x0 = int(np.clip(x + w / 2 - cw / 2, 0, W - cw)); y0 = int(np.clip(y + h / 2 - ch / 2, 0, H - ch))
            c = im[y0:y0 + int(ch), x0:x0 + int(cw)]; c = cv2.resize(c, (784, 700), interpolation=cv2.INTER_AREA if cw > 784 else cv2.INTER_CUBIC)
            if cv2.Laplacian(cv2.cvtColor(cv2.resize(c, (224, 200), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY), cv2.CV_64F).var() < 60: print(f"{stem} face {n}: too blurred to check"); continue
            name = f"{stem}_{n}.jpg"; cv2.imwrite(os.path.join(a.out, name), c, [cv2.IMWRITE_JPEG_QUALITY, 93]); done += 1
            t = np.zeros((280, 280, 3), np.uint8); t[:250] = cv2.resize(c, (280, 250)); cv2.putText(t, name[-30:], (6, 270), 0, .45, (255,) * 3, 1, cv2.LINE_AA); tiles.append(t); print(os.path.join(a.out, name))
        if not done: print(f"{stem}: no face saved")
    if tiles:
        while len(tiles) % 5: tiles.append(np.zeros((280, 280, 3), np.uint8))
        cv2.imwrite(os.path.join(a.out, "sheet.jpg"), np.vstack([np.hstack(tiles[i:i + 5]) for i in range(0, len(tiles), 5)]))
if __name__ == "__main__": main()
