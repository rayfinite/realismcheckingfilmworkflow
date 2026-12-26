# Filmed shots: from order to "keep"

Read this at step 9. The board says what a shot should be; this file finds out if it is. On a film set four people look at every take for different things: the operator (frame, move, focus), the script supervisor (story, continuity, words), the data wrangler (is the file whole) and later quality control. With AI clips you are all four, so look four times.

## 1. Before the order: the card
Fill in `assets/take-card.md`. Three questions stop most bad takes:
- **Can a real camera get from the first picture to the last one in this time?** If the end is five times closer than the start, or behind a bench, the tool is likely to cheat with a cut or a morph. Bring them closer together, give it more seconds, or make two takes.
- **Does the action fit?** Say the line and do the movement with a watch.
- **What is likely to break?** Big movement and big camera moves both cost faces and physics. Ask for one of them at a time where the face matters.

Film the hardest take of a scene first. If the tool has a small cheap size, try the movement there.

## 2. Measure
```
python3 scripts/clip_check.py take.mp4 --ref portrait.jpg --seconds 8 --move in --first start.png --last end.png --sheet take.jpg --log takes.csv
```
It gives **ok**, **LOOK** (go to that second and watch) or **FAULT** (don't use as it is). Limits, tried on 72 AI clips from one tool, real footage and clips broken on purpose:

| Measured | Limit | Why |
|---|---|---|
| Cut inside the clip | none | 6 of the 72 had one: the tool jumped from wide to close where a camera move was expected. Nobody had noticed |
| Repeated or frozen frames | none in a row, under 8% in all | slowed clips repeat every third or fourth frame |
| Face against the portrait | middle 0.50, never under 0.45 | same scale as `face_check.py` |
| Face against its own first second | 0.45 | catches slow drift; low also when the head turns away, so look |
| Shake | 1.2 px at 1600 wide | a tripod or dolly gives under 0.5. A person moving close to the lens can fool it |
| Flicker | 1.0 brightness level | real footage and clean clips stay under 0.6 |
| Surfaces that boil | 1.7 levels | real footage 0.4 to 0.6, clean AI clips 0.4 to 1.5 |
| Colour from start to end | 6 | light may change; colour hardly ever does |
| First and last frame | 4% moved, 7% size, 5 in light or colour | more than that and the next clip won't join |

It is blind to hands, feet, things that change, wrong actions and bad acting (for these: `hand_sheet.py`, `motion_sheet.py`, `speech_check.py` and `acting.md`). In a test with 600 clips from strong tools, one of the best AI reviewers found about half as much as people did, and most of its answers were wrong. So a clean measurement means "now watch it", never "keep".

## 3. Watch, once for each kind of fault
A fault usually lasts two or three seconds in one corner. One look for everything misses it.

| Pass | Look only at |
|---|---|
| 1. Full speed, with sound, no notes | Do I believe it? What does each person want? What happened? Is that what the script says, in that order, and nothing more? This is the most common fault of all |
| 2. Faces | same person from small to large and after each turn; eyes, blinks, skin colour |
| 3. Each hand, then the feet | `hand_sheet.py`: count in every tile. `motion_sheet.py`: upright bars for standing feet (`acting.md`, 4 and 5) |
| 4. Things | count them; state (open, full, worn); floating, melting, splitting, appearing, passing through |
| 5. Background and edges | people who join, vanish or walk in step; walls and railings that bend; letters |
| 6. Camera | the path on the card, soft start and stop, focus on the one who matters, each size long enough to read |
| 7. Sound only, then lips | every word, right mouth; lips closed on p, b, m; nothing extra. Sound may be 45 ms early or 125 ms late before people notice. `speech_check.py --says "…" --lips lips.jpg` |
| 8. Between its neighbours | cut it in with the shot before and after: direction, look, hand, light, colour, speed |

For passes 2 to 5 use `motion_sheet.py`, `eye_meter.py` and quarter-size crops. Then the sheets. All 324 filming lines for every take is too much, and nobody marks them honestly, so split them:
- **each take**: `checklist.py sheet --step F --dept SHT,HND,FOO`, plus `ACT` if we see a face, `VOI` if somebody speaks, `CHO` for a dance, fight, crowd or piece of work
- **each finished scene**, all its takes side by side: `checklist.py sheet --step F` once, department by department, with `crew.md` beside it

## 4. Decide
- **Keep**, or **keep these seconds.** Most good shots use part of a clip.
- **Patch**: trim, cover with a cut-in, or repair in the edit. Ask this before paying again.
- **Retake**: change one thing, write down which.
- **Back to the board** after three tries, or at once if the start or end picture is the problem.

After each scene count the faults by kind. If "hands" leads, the next cards have fewer hands crossing. Tell the user the count, also when it is bad.

## Where this comes from
- Fault families: [Skyra](https://arxiv.org/abs/2512.15693), [Artifact-Bench](https://arxiv.org/abs/2605.18984), [Spotlight](https://media.eventhosts.cc/Conferences/ECCV2026/pdfs/8243.pdf) (600 clips; wrong or missing action is the commonest error, body errors the hardest to find), [VBench-2.0](https://arxiv.org/abs/2503.21755).
- Bodies: [HumanScore](https://arxiv.org/abs/2604.20157) (extra limbs, bone length, joint limits, parts passing through each other, speed, smoothness).
- Several shots: [MSVBench](https://arxiv.org/abs/2602.23969) (strong camera moves cost the character's likeness, strong action costs physics; a reference picture helps but holds the start state), [PersonaShot](https://arxiv.org/abs/2608.16717) (states that reset, places that jump, looks that don't meet).
- Finished picture: [Netflix quality control](https://backlothelp.netflix.com/hc/en-us/articles/115000353211-Introduction-to-Netflix-Quality-Control-QC) (soft focus, exposure, repeated or dropped frames, crew in the shot), [MovieLabs fault words](https://movielabs.com/md/qcvocabulary/video).
- Sound and picture: [ITU-R BT.1359](https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf).
- On set: the script supervisor's log (length, direction, looks, best take) and the operator's word after each take.
The limits in the table are ours, from few clips and one tool. Move them when your own clips say so.
