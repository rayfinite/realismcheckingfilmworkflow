#!/usr/bin/env python3
"""Screenplay helper for plain Fountain files.

  python3 script_tools.py check film.fountain             # length, scenes, habits that read as AI
  python3 script_tools.py pdf film.fountain film.pdf --title "OUT OF TIME" --by "A Writer"
  python3 script_tools.py md  film.fountain film.md       # easier for another AI to review
"""
import argparse, collections, re, textwrap
HEAD = re.compile(r"^(INT|EXT|INT\./EXT|I/E)[\. ]"); TRANS = re.compile(r"^[A-Z ]+(TO:|TO BLACK\.|OUT\.)$")
def blocks(path):
    out = []
    for b in re.split(r"\n\s*\n", open(path, encoding="utf-8").read().replace("\r", "").strip()):
        L = [l.rstrip() for l in b.split("\n") if l.strip()]
        if not L: continue
        h = L[0].strip(); name = re.sub(r"\(.*?\)", "", h).strip()
        if HEAD.match(h): out.append(("scene", L))
        elif TRANS.match(h) and len(L) == 1: out.append(("cut", L))
        elif len(L) > 1 and name and name == name.upper() and re.search("[A-Z]", name): out.append(("talk", L))
        else: out.append(("action", L))
    return out
def check(path):
    B = blocks(path); who = collections.Counter(); lines = []; act = []
    for k, L in B:
        if k == "talk":
            t = " ".join(l for l in L[1:] if not l.strip().startswith("(")); n = re.sub(r"\(.*?\)", "", L[0]).strip(); who[n] += len(t.split()); lines.append((n, t))
        elif k == "action": act.append(" ".join(L))
    w = sum(who.values()); aw = sum(len(x.split()) for x in act)
    print(f"Scenes {sum(k=='scene' for k,_ in B)}   spoken words {w}   talk time about {w/150:.1f} min at 150 words a minute"); print(f"Action words {aw}. Silent time is not in that figure: add it scene by scene. Page count overestimates.")
    print("Words by voice: "+", ".join(f"{n} {c}" for n, c in who.most_common()))
    punch = [(n, t) for n, t in lines if len(S := re.split(r"(?<=[.!?])\s+", t.strip())) > 1 and len(S[-1].split()) <= 3]
    if lines: print(f"\nSpeeches ending on a 1-3 word tag: {len(punch)} of {len(lines)}"+("  <- the same joke shape too often" if len(punch) > max(2, len(lines)*.15) else ""))
    for n, t in punch[:12]: print(f"   {n}: ...{t[-70:]}")
    A = " ".join(act)
    for label, rx in (("'looks at' in action", r"\blooks? (at|to|up|down|back)\b"), ("'A beat' / 'beat'", r"\b(a )?beat\b"), ("'not X, but Y' shapes", r"\bnot (just |only )?[^.,;]{2,40}, but\b"), ("em dashes", "\u2014"), ("'suddenly'", r"\bsuddenly\b"), ("smiles / nods / sighs / shrugs", r"\b(smiles?|nods?|sighs?|shrugs?)\b")):
        n = len(re.findall(rx, A+" "+" ".join(t for _, t in lines), re.I)); n and print(f"{label}: {n}")
    st = collections.Counter(" ".join(x.split()[:2]).lower() for x in act if len(x.split()) > 3); rep = [f"'{a}' x{c}" for a, c in st.most_common(5) if c > 2]; rep and print("Action openings that repeat: "+", ".join(rep))
    print("\nThese are places to look, not faults. A repeated shape can be right when it is on purpose.")
def md(path, out):
    o = []
    for k, L in blocks(path):
        if k == "scene": o += ["## "+" ".join(L), ""]
        elif k == "talk": o += ["**"+L[0].strip()+"**  "]+[("*"+x.strip()+"*" if x.strip().startswith("(") else x.strip())+"  " for x in L[1:]]+[""]
        else: o += ["\n".join(L), ""]
    open(out, "w", encoding="utf-8").write("\n".join(o))
def pdf(path, out, title, by):
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    W, H = letter; F = "Courier"; c = canvas.Canvas(out, pagesize=letter); c.setTitle(title); c.setFont(F, 12); c.drawCentredString(W/2, H-260, title)
    if by: c.drawCentredString(W/2, H-296, "Written by "+by)
    c.showPage(); c.setFont(F, 12); st = {"y": H-72, "p": 1}; bad = set()
    def new(): c.showPage(); st["p"] += 1; st["y"] = H-72; c.setFont(F, 12); c.drawRightString(W-72, H-36, f"{st['p']}.")
    def put(t, x, right=False):
        if st["y"] < 60: new()
        bad.update(ch for ch in t if ord(ch) > 255 and ch not in "\u2018\u2019\u201c\u201d\u2013\u2014\u2026"); (c.drawRightString if right else c.drawString)(x, st["y"], t); st["y"] -= 12
    for k, L in blocks(path):
        if k == "talk":
            rows = [(L[0].strip(), 266)]
            for l in L[1:]: rows += [(x, 223) for x in textwrap.wrap(l.strip(), 26)] if l.strip().startswith("(") else [(x, 180) for x in textwrap.wrap(l.strip(), 35)]
            if st["y"]-12*min(len(rows), 4) < 60: new()
            for t, x in rows: put(t, x)
        elif k == "scene":
            if st["y"] < 132: new()
            st["y"] -= 12; [put(t, 108) for t in textwrap.wrap(" ".join(L), 60)]
        elif k == "cut": put(L[0], W-72, True)
        else: [put(t, 108) for l in L for t in textwrap.wrap(l.strip(), 60)]
        st["y"] -= 12
    c.save(); print(f"{st['p']} pages -> {out}"+(f"   characters Courier cannot print: {''.join(sorted(bad))}" if bad else ""))
if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("do", choices=["check", "pdf", "md"]); p.add_argument("src"); p.add_argument("out", nargs="?"); p.add_argument("--title", default="UNTITLED"); p.add_argument("--by", default=""); a = p.parse_args()
    if a.do != "check" and not a.out: p.error("give an output file")
    check(a.src) if a.do == "check" else md(a.src, a.out) if a.do == "md" else pdf(a.src, a.out, a.title, a.by)
