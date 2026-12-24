#!/usr/bin/env python3
"""Does each clip or still show the same person as the approved portrait?

  python3 face_check.py --ref mara.jpg clips/*.mp4 stills/*.jpg
  python3 face_check.py --ref mara_front.jpg --ref mara_side.jpg --frames 16 --sheet faces.jpg clips/07.mp4

Prints one line per file: median and lowest score of the best-matching face, and a verdict.
  >= 0.50 same person    0.45-0.50 look closely    0.30-0.45 drifted    < 0.30 not found
"Not found" means only other faces were readable: this person is hidden, turned away, tiny, or was
replaced completely. Look at the picture to see which.
Scores fall on side views, tiny faces and deep shadow, so look at the sheet before rejecting.
Compares a film's own invented characters. It is not for identifying real people.
Needs: pip install opencv-python-headless numpy. Downloads two public OpenCV models (39 MB) once.
"""
import argparse, hashlib, os, sys, urllib.request
os.environ.setdefault("OPENCV_LOG_LEVEL", "ERROR")
import cv2, numpy as np
BASE = "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/models/"
MODELS = {
 "face_detection_yunet_2023mar.onnx": ("face_detection_yunet/", "8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4"),
 "face_recognition_sface_2021dec.onnx": ("face_recognition_sface/", "0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79")}
CACHE = os.path.expanduser(os.environ.get("FACE_MODELS", "~/.cache/ai-film-workflow"))

def model(name):
    p = os.path.join(CACHE, name); folder, want = MODELS[name]
    ok = lambda: os.path.exists(p) and hashlib.sha256(open(p, "rb").read()).hexdigest() == want
    if not ok():
        os.makedirs(CACHE, exist_ok=True); urllib.request.urlretrieve(BASE + folder + name, p)
        if not ok(): os.remove(p); sys.exit(f"{name}: the download is not the expected file, so it was deleted")
    return p

def frames(path, n):
    im = cv2.imread(path)
    if im is not None: return [im]
    v = cv2.VideoCapture(path); total = int(v.get(cv2.CAP_PROP_FRAME_COUNT)); out = []
    if total < 1: return out
    for i in sorted({int(x) for x in np.linspace(min(2, total-1), max(total-3, 0), n)}):
        v.set(cv2.CAP_PROP_POS_FRAMES, i); ok, f = v.read()
        if ok: out.append(f)
    return out

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("files", nargs="+"); a.add_argument("--ref", action="append", required=True, help="approved portrait; repeat for more angles")
    a.add_argument("--frames", type=int, default=12); a.add_argument("--sheet", help="save a picture of every compared face"); a = a.parse_args()
    D = cv2.FaceDetectorYN.create(model("face_detection_yunet_2023mar.onnx"), "", (320, 320), .6, .3, 50)
    R = cv2.FaceRecognizerSF.create(model("face_recognition_sface_2021dec.onnx"), "")
    def faces(im):
        s = min(1, 1280/im.shape[1]); im = cv2.resize(im, None, fx=s, fy=s) if s < 1 else im
        D.setInputSize((im.shape[1], im.shape[0])); _, f = D.detect(im)
        return [] if f is None else [(R.alignCrop(im, x), x[2] * x[14] ** 4) for x in f if x[2] > 38]  # a big doubtful box (a horse) loses to a sure face
    refs = []; tiles = []
    for r in a.ref:
        fs = [f for im in frames(r, 1) for f in faces(im)]
        if not fs: sys.exit(f"No face found in {r}")
        if len(fs) > 1: print(f"note: {len(fs)} faces in {r}; using the clearest")
        c = max(fs, key=lambda x: x[1])[0]; refs.append(R.feature(c).copy()); tiles.append(("REF", c))
    rows = [tiles]; bad = 0
    for p in a.files:
        best = []
        for im in frames(p, a.frames):
            sc = [(max(float(R.match(e, R.feature(c), cv2.FaceRecognizerSF_FR_COSINE)) for e in refs), c) for c, _ in faces(im)]
            if sc: best.append(max(sc, key=lambda x: x[0]))
        if not best: print(f"{os.path.basename(p):32} no readable face"); continue
        s = [b[0] for b in best]; m = float(np.median(s))
        v = "too few faces to judge" if len(s) < 3 and cv2.imread(p) is None else "same person" if m >= .5 else "look closely" if m >= .45 else "DRIFTED" if m >= .3 else "NOT FOUND (hidden, tiny or someone else)"; bad += v.startswith(("DRIFTED", "NOT FOUND"))
        print(f"{os.path.basename(p):32} median {m:.2f}  lowest {min(s):.2f}  frames {len(s):2}  {v}")
        rows.append([(f"{x:.2f}", c) for x, c in best[:12]])
    if a.sheet:
        w = max(len(r) for r in rows); img = np.zeros((len(rows)*136, w*116, 3), np.uint8)
        for y, r in enumerate(rows):
            for x, (t, c) in enumerate(r):
                img[y*136+2:y*136+114, x*116+2:x*116+114] = cv2.resize(c, (112, 112)); cv2.putText(img, t, (x*116+4, y*136+131), 0, .5, (255,)*3, 1, cv2.LINE_AA)
        cv2.imwrite(a.sheet, img)
    sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
