#!/usr/bin/env python3
"""Bring sunlight that can't be there down to the shade around it, and keep the texture.

  python3 relight.py in.jpg out.jpg --area "0.24,0.80 0.34,0.62 0.82,0.77 1,1 0.2,1" --colour 120,90,62

--area    corners of the patch, as parts of the width and height (0 to 1), generous
--colour  R,G,B of the same floor or wall in shade, picked from the picture next to the patch
Only things brighter than that colour change. Look at the result at full size: pure white has
no texture left to keep, so such a spot turns flat and is better redrawn.
"""
import argparse
import cv2
import numpy as np


def shade(img, poly, colour_bgr, feather=30, edge=.12, scale=.25):
    h, w = img.shape[:2]
    f = img.astype(np.float32) / 255
    mask = np.zeros((h, w), np.uint8)
    cv2.fillPoly(mask, [np.int32(poly)], 255)
    mask = cv2.GaussianBlur(mask, (0, 0), feather).astype(np.float32)[..., None] / 255
    small = cv2.resize(f, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA).max(2)
    low = cv2.bilateralFilter(cv2.bilateralFilter(small, 0, edge, 14), 0, edge, 14)
    low = cv2.resize(low, (w, h), interpolation=cv2.INTER_LINEAR)
    t = np.float32(colour_bgr) / 255
    gain = np.clip(t.max() / np.maximum(low, 1e-3), 0, 1)[..., None]
    out = f * gain
    k = np.clip((1 - gain) * 1.1, 0, 1) * .55          # bleached parts get their colour back
    out = out * (1 - k) + out.max(2, keepdims=True) * (t / t.max()) * k
    out = f * (1 - mask) + out * mask
    return np.clip(out * 255 + .5, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("source"); p.add_argument("out")
    p.add_argument("--area", required=True); p.add_argument("--colour", required=True)
    p.add_argument("--feather", type=float, default=30)
    a = p.parse_args()
    im = cv2.imread(a.source)
    if im is None:
        raise SystemExit(f"can't read {a.source}")
    h, w = im.shape[:2]
    pts = [(float(x) * w, float(y) * h) for x, y in (q.split(",") for q in a.area.split())]
    rgb = [float(v) for v in a.colour.split(",")]
    cv2.imwrite(a.out, shade(im, pts, rgb[::-1], a.feather), [cv2.IMWRITE_JPEG_QUALITY, 95])
    print("saved", a.out)
