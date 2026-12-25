#!/usr/bin/env python3
"""The film checklist, by real film departments.

  checklist.py count                               how many lines at each level
  checklist.py list --step B --level 1             lines for one step (S C L P B F E X)
  checklist.py list --dept COS,BRK --level 2       lines for some departments
  checklist.py sheet --step B --level 1 --out board-check.md     a sheet to fill in
  checklist.py read board-check.md                 what failed, what is still unmarked
  checklist.py md --out references/checklist.md    the whole list, readable
Mark each line in the sheet: y (yes), n (no), or - (doesn't apply, with the reason).
"""
import argparse, os, re, sys, collections
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "checklist.txt")
STEPS = dict(S="Story and script", C="Cast", L="Places", P="Props and costume", B="Board and pictures", F="Filming", E="Edit", X="Release")

def load():
    out, dept, n = [], None, 0
    for line in open(SRC, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line or line[0] == "#": continue
        if line[0] == "@":
            dept, n = line[1:].split("|"), 0; continue
        steps, level, text = line.split("|", 2); n += 1
        out.append(dict(id=f"{dept[0]}{n:02d}", dept=dept[0], name=dept[1], who=dept[2], steps=steps, level=int(level), text=text))
    return out

def pick(a):
    d = [x.strip().upper() for x in a.dept.split(",")] if a.dept else None
    return [i for i in load() if i["level"] <= a.level and (not a.step or set(a.step.upper()) & set(i["steps"])) and (not d or i["dept"] in d)]

def groups(items):
    g = collections.OrderedDict()
    for i in items: g.setdefault((i["dept"], i["name"], i["who"]), []).append(i)
    return g

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("do", choices=["count", "list", "sheet", "read", "md"]); p.add_argument("file", nargs="?")
    p.add_argument("--step", default=""); p.add_argument("--dept", default=""); p.add_argument("--level", type=int, default=None); p.add_argument("--out")
    a = p.parse_args()
    if a.level is None: a.level = 3 if a.do == "md" else 1
    if a.do == "count":
        L = load(); print("departments", len(groups(L)))
        for v in (1, 2, 3): print(f"level {v}: {sum(i['level'] <= v for i in L)} lines in all")
        for s, n in STEPS.items(): print(f"  {s} {n}: {sum(s in i['steps'] and i['level'] == 1 for i in L)} at level 1")
        return
    if a.do == "read":
        t = open(a.file, encoding="utf-8").read(); rows = re.findall(r"^\| (\w{3}\d\d) \| (.*?) \| *(\S*) *\| *(.*?) *\|$", t, re.M)
        if not rows: sys.exit("No checklist lines found in " + a.file)
        bad = [r for r in rows if r[2].lower() == "n"]; open_ = [r for r in rows if r[2].lower() not in ("y", "n", "-")]; noreason = [r for r in rows if r[2] == "-" and not r[3]]
        print(f"{len(rows)} lines: {sum(r[2].lower() == 'y' for r in rows)} yes, {len(bad)} no, {sum(r[2] == '-' for r in rows)} don't apply, {len(open_)} not marked")
        for title, rs in (("NO", bad), ("NOT MARKED", open_), ("DOESN'T APPLY, BUT NO REASON GIVEN", noreason)):
            if rs: print("\n" + title); [print(f"  {r[0]} {r[1]}" + (f"  -> {r[3]}" if r[3] else "")) for r in rs]
        sys.exit(1 if bad or open_ or noreason else 0)
    it = pick(a); o = []
    if a.do == "list":
        for (d, n, w), xs in groups(it).items(): o += [f"\n{n} ({d})"] + [f"  {i['id']} {i['text']}" for i in xs]
        o.append(f"\n{len(it)} lines")
    elif a.do == "sheet":
        o = ["# Checklist: " + (", ".join(STEPS[s] for s in a.step.upper()) if a.step else "all steps") + f", level {a.level}", "", f"{len(it)} lines. Mark y, n or -. Write what was wrong, or why it doesn't apply.", ""]
        for (d, n, w), xs in groups(it).items(): o += [f"## {n}", "", "| Line | Check | y / n / - | Note |", "|---|---|---|---|"] + [f"| {i['id']} | {i['text']} |  |  |" for i in xs] + [""]
    else:
        L = load(); c = [sum(i["level"] <= v for i in L) for v in (1, 2, 3)]
        o = ["# The film checklist, by department", "", "Made by `scripts/checklist.py md` from `assets/checklist.txt`. Change that file, not this one.", "",
             f"{len(groups(L))} departments. Level 1, the bare minimum: {c[0]} lines. With level 2, more real: {c[1]}. With level 3, as real as possible: {c[2]}.", "",
             "## How to use it", "",
             "1. Agree the level with the user. Everybody starts at level 1. Add level 2 or 3 for faces, close-ups and key scenes first, because that is where people notice.",
             "2. Make a sheet for the step you are on and mark it while looking at the picture, clip or page at full size. Answer from what is there, not from what you asked the tool for.",
             "3. `y` yes, `n` no, `-` doesn't apply, with the reason. A line you can't judge is a `n`, with a note on who could judge it.",
             "4. Fix each `n`, or tell the user before they find it. Then look for the same fault in every other picture.",
             "5. For a batch, mark one sheet for the batch and name the pictures that fail in the note. Main faces and key frames get a sheet of their own.",
             "6. A new kind of mistake becomes a new line, in the department whose job it would have been.", "",
             "The departments follow how real crews are divided (ScreenSkills' job checklists and production family tree, and the British national standards for costume and props work). Transport, catering and set security are left out because nothing they do is seen. Two departments don't exist on a real set: *Anatomy* and *Computer faults*.", "",
             "Letters after a line are the steps it belongs to: " + ", ".join(f"{k} {v.lower()}" for k, v in STEPS.items()) + ".", ""]
        for (d, n, w), xs in groups(it).items():
            o += [f"## {n} ({d})", "", f"On a real set: {w}.", ""] + [f"- **{i['id']}** {i['text']} `{i['steps']}`" + ("" if i["level"] == 1 else f" *level {i['level']}*") for i in xs] + [""]
    t = "\n".join(o)
    if a.out: open(a.out, "w", encoding="utf-8").write(t + "\n"); print(f"{len(it)} lines -> {a.out}")
    else: print(t)
if __name__ == "__main__": main()
