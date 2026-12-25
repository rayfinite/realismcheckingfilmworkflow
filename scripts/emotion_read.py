#!/usr/bin/env python3
"""A second opinion on what a face says: scores about 40 feelings with LAION's Empathic-Insight-Face (small).

  emotion_read.py stills/*.webp

Give it several pictures of the same person: the useful line is "more than in the other pictures",
because every face has its own habit of looking sad or stern. Compare it with the sentence you wrote for
the shot *before* running it. When it disagrees, look again; the user's eye decides, not the model.
Limits: it was trained on generated faces with posed expressions, sees one still, knows nothing of the
story, and its authors offer it for research. For invented characters only, never to judge real people.
Needs: pip install torch transformers mediapipe opencv-python-headless pillow. Downloads about 5 GB once
and wants 6 GB of memory. Model CC BY 4.0 (LAION), image encoder SigLIP 2, Apache 2.0 (Google).
"""
import json, os, sys, urllib.parse, urllib.request
REPO = "laion/Empathic-Insight-Face-Small"; KEEP = os.path.join(os.path.expanduser(os.environ.get("FACE_MODELS", "~/.cache/ai-film-workflow")), "empathic-small")
SKIP = {"sexual_lust", "arousal", "valence", "dominance", "pleasure_ecstasy", "infatuation"}  # not useful for reading a scene

def fetch():
    os.makedirs(KEEP, exist_ok=True)
    if len([f for f in os.listdir(KEEP) if f.endswith(".pth")]) < 40:
        for f in json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{REPO}/tree/main")):
            n = f["path"]
            if n.endswith(".pth") and "/" not in n and not os.path.exists(os.path.join(KEEP, n)):
                urllib.request.urlretrieve(f"https://huggingface.co/{REPO}/resolve/main/{urllib.parse.quote(n)}", os.path.join(KEEP, n))
    return sorted(f for f in os.listdir(KEEP) if f.endswith(".pth"))

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"): return print(__doc__)
    import cv2, torch
    from PIL import Image
    from transformers import AutoImageProcessor, AutoModel
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from realism_check import load, find; from face_check import model
    N = torch.nn; heads = {}
    for f in fetch():
        q = N.Sequential(N.Linear(1152, 128), N.ReLU(), N.Dropout(0), N.Linear(128, 32), N.ReLU(), N.Dropout(0), N.Linear(32, 1))
        q.load_state_dict({k.replace("layers.", ""): v.float() for k, v in torch.load(os.path.join(KEEP, f), weights_only=True, map_location="cpu").items()})
        if f[6:-9] not in SKIP: heads[f[6:-9]] = q.eval()
    mid = "google/siglip2-so400m-patch16-384"; pre = AutoImageProcessor.from_pretrained(mid); net = AutoModel.from_pretrained(mid, dtype=torch.bfloat16, low_cpu_mem_usage=True).eval()
    D = cv2.FaceDetectorYN.create(model("face_detection_yunet_2023mar.onnx"), "", (320, 320), .6, .3, 50); R = {}
    for p in sys.argv[1:]:
        i = load(p); f = None if i is None else find(D, i)
        if f is None: print(os.path.basename(p), "no face found"); continue
        x, y, w, h = f[:4]; r = int(h * .75); j = cv2.copyMakeBorder(i, r, r, r, r, cv2.BORDER_REPLICATE); cx, cy = int(x + w / 2) + r, int(y + h / 2) + r
        with torch.no_grad():
            e = net.get_image_features(**{k: v.to(torch.bfloat16) for k, v in pre(images=Image.fromarray(j[max(0, cy - r):cy + r, max(0, cx - r):cx + r, ::-1]), return_tensors="pt").items()})
            e = getattr(e, "pooler_output", e).float(); e = e / e.norm(); R[os.path.basename(p)] = {k: q(e).item() for k, q in heads.items()}
    say = lambda d, plus="": ", ".join(f"{k.replace('_', ' ')} {plus}{v:.1f}" for k, v in sorted(d.items(), key=lambda t: -t[1])[:5])
    for n, r in R.items():
        print(n, "\n   strongest:", say(r))
        if len(R) > 2: print("   more than in the other pictures:", say({k: v - sum(o[k] for m, o in R.items() if m != n) / (len(R) - 1) for k, v in r.items()}, "+"))
if __name__ == "__main__": main()
