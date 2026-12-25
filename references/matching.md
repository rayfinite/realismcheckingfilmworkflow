# The same from picture to picture, and from frame to frame

Two different faults with two different cures.

## From picture to picture
The model forgets. It has to be given the same things every time.

| Keep the same | With |
|---|---|
| Face | The approved portrait, softened, and its close-ups (`realism.md`) |
| Clothes and hat | The locked outfit and its enlarged top half (`costumes.md`) |
| Place | The approved master picture of the place, and a floor plan |
| Things that matter | One approved picture each |
| Light | Story time and sun direction from the scene log, and one still from the scene as colour reference |

- **Say which picture is for what**, by number.
- **Never draw from the last shot.** Small changes add up, like a copy of a copy. Go back to the masters.
- **Say where the camera is standing** and what is therefore left, right and behind. "The same street" isn't enough: models swap houses to fill the frame. Name what must *not* be in the picture as well.
- **A place looked at from the other side** needs its own master, checked against the plan.
- Then lay the parts side by side, `scripts/match_sheet.py`, and measure faces, `scripts/face_check.py`. Write down each difference and its reason. "Same person" from the face check says nothing about buttons.
- Compare with the master, not only with the neighbour.

## From frame to frame
The model redraws the world 24 times a second. What it can't see for a moment it invents again.

- **Start from a finished still** that has passed every check. A fault in it is in every frame.
- **Give an end frame** where the tool allows, drawn from the same masters.
- Short clips drift less. Cut a long action into two shots.
- **Faults come after hiding**: a hand behind a back, a turn of the head, a passer-by, dust, blur. Look there first.
- Fine patterns swim. For moving shots choose plain cloth, or a wide stripe.
- Compare first, middle and last frame: face, hat, buttons, fingers, number of people, houses. `scripts/motion_sheet.py` does it in one picture.
- Look at the parts that should be still: walls, sky, shadows. Anything that shimmers or breathes there will be seen on a big screen.
- Researchers measure flicker by moving one frame onto the next and subtracting. It works for a fixed camera; film grain and dust spoil it, so use it to find a moment, not to pass a clip.
- One repair at a time. Repairing a face in the finished clip often moves something else.

## Sources
VBench (subject and background likeness, flicker on still frames); World Consistency Score, arXiv 2508.00144 (difference after moving one frame onto the next); EvalCrafter (the same, and faces).
