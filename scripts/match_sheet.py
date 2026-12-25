#!/usr/bin/env python3
"""Do several pictures show the same person in the same clothes? Lays the same parts side by side.

  match_sheet.py master.png shot1.png shot2.png ... --out match.jpg

First column: the approved master. One row for each part: head and hat, collar and chest, waist and hands,
feet. A part that isn't in a picture stays empty. Go along each row and count: buttons and which one is odd,
buttonholes, pockets, stripes, collar points, hat ribbon and dents, belt end, sleeves, stubble, ears. Then
write down every difference that the story doesn't explain. Faces are measured with face_check.py.
It only cuts out the pictures. The looking is yours.
Needs: pip install mediapipe opencv-python-headless numpy (Apache 2.0).
"""
import argparse, os, sys
os.environ["GLOG_minloglevel"] = "3"
import cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def body(im):
    import mediapipe as mp
    from mediapipe.tasks.python import vision, BaseOptions
    from motion_sheet import task
    L = vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=task()), num_poses=3, min_pose_detection_confidence=.3))
    r = L.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(im[:, :, ::-1]))); L.close(); h, w = im.shape[:2]
    P = [(np.array([[a.x * w, a.y * h] for a in p]), np.array([a.visibility for a in p])) for p in r.pose_landmarks]
    return max(P, key=lambda q: np.linalg.norm(q[0][11] - q[0][12])) if P else None

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("files", nargs="+"); a.add_argument("--out", default="match.jpg"); a.add_argument("--size", type=int, default=520); a = a.parse_args()
    cols = []; S = a.size
    for f in a.files:
        im = cv2.imread(f); b = body(im) if im is not None else None; name = os.path.splitext(os.path.basename(f))[0]
        if im is None: sys.exit("Can't read " + f)
        if b is None: print(name, "no person found: left out"); continue
        P, V = b; H, W = im.shape[:2]; sh = P[[11, 12]].mean(0); hip = P[[23, 24]].mean(0); T = max(np.linalg.norm(hip - sh), 1.1 * np.linalg.norm(P[11] - P[12]))
        feet = P[[27, 28, 31, 32]].mean(0); down = (hip - sh) / max(np.linalg.norm(hip - sh), 1)
        parts = [("head", P[0] - [0, .12 * T], .52 * T, True), ("chest", sh + down * .42 * T, .56 * T, True), ("waist and hands", sh + down * 1.02 * T, .56 * T, True), ("feet", feet - [0, .05 * T], .5 * T, V[[27, 28]].min() > .5)]
        col = []
        for t, c, r, there in parts:
            x, y, r = int(c[0] - r), int(c[1] - r), int(2 * r); inside = max(0, min(W, x + r) - max(0, x)) * max(0, min(H, y + r) - max(0, y)) / r ** 2
            if not there or inside < .4: k = np.full((S, S, 3), 235, np.uint8)
            else: k = cv2.resize(cv2.copyMakeBorder(im, r, r, r, r, cv2.BORDER_CONSTANT, value=(235, 235, 235))[y + r:y + 2 * r, x + r:x + 2 * r], (S, S), interpolation=cv2.INTER_AREA if r > S else cv2.INTER_CUBIC)
            col.append(k)
        top = np.full((44, S, 3), 255, np.uint8); cv2.putText(top, ("MASTER: " if not cols else "") + name[:30], (8, 31), 0, .8, (0, 0, 0), 2); cols.append(np.vstack([top] + col))
    if not cols: sys.exit("Nobody found in any picture")
    h = np.hstack(cols); keep = [0] + [i for i in range(4) if (h[44 + i * S:44 + (i + 1) * S] != 235).any()]  # drop rows that are empty everywhere
    cv2.imwrite(a.out, np.vstack([h[:44]] + [h[44 + i * S:44 + (i + 1) * S] for i in keep[1:]]), [1, 90]); print("saved", a.out)
if __name__ == "__main__": main()
