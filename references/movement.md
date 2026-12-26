# How people move

Contents: Why it matters · What goes wrong in generated clips · How a real body moves · Walking · Hands and things · Talking · Feeling and age · Planning a shot · Wording · Checking a clip · What can't be measured · Sources

## Why it matters
Generated people can look right and still move wrong. In one study that scored videos on the body alone, real videos got 96 out of 100 and the best generator 93, but older ones 75, and **how good a clip looked said little about how well it moved**. So judge movement separately from the picture.

## What goes wrong in generated clips
- feet slide, or the person floats just above the ground
- an arm or a leg gets longer, shorter or doubles
- an elbow, a knee or a wrist bends the wrong way or too far
- a hand goes through a pocket, a table, another hand
- parts move on their own, not as one body; or everything moves at one even speed
- a small shiver, or a sudden jump
- hats, buttons and hair change while they are hidden or blurred
- the camera swings round, and hides all this

## How a real body moves
- **It gets ready first.** Muscles that hold the body steady start about a tenth of a second before the arm does. We see it as a small shift of weight, a breath, a foot placed.
- **The eyes usually go first**, then the head, then the shoulders, then the feet. The gap changes with the task, and a fright breaks the order.
- **A reach starts gently, is fastest somewhere near the middle, and slows down to land.** The path is slightly curved, and small corrections come at the end.
- **It settles.** The body goes a little past and comes back. Cloth, hair and bags arrive later.
- **Weight is always somewhere.** You should be able to say which foot carries it in any frame.
- **Standing still isn't still.** Breath, a knee, a shift from one foot to the other.

## Walking
- One foot always stands, and a standing foot doesn't move along the ground.
- Arm and opposite leg go together. Full hands swing less.
- Sand, slope, mud, stairs, heat and bad shoes all change the step.
- Everybody has a walk of their own. Write it on the character sheet in one line: "short steps, toes out, left shoulder lower, one hand always on the hat".

| Walk | What changes |
|---|---|
| Sad | Slower, less arm swing, less up and down in the head, more side to side, slumped |
| Happy, angry | Longer steps, more arm movement |
| Afraid | Less movement, mainly in the forearms |
| Old | Slower, shorter steps, both feet on the ground for longer, steps less alike, turns in several steps |
| Tired | Feet barely lifted, hands on things, weight dropped into chairs |
| Carrying | Body leans against the load, shorter steps, a stop to change hands |

These come from studies with small groups. They are a start for a performance, not a rule about people.

## Hands and things
- The hand opens to the size of the thing before it arrives.
- Heavy things are tested first, then lifted with the legs and back, and they swing.
- Skilled hands don't hurry and don't look. New hands do both.
- Passing something over: both hold it for a moment.
- Finish the action. The cup goes down, the door shuts, the hand lets go.

## Talking
- The strong part of a gesture comes **just before the stressed word, or with it**, never after. Mark the word in the script.
- Hands rest between thoughts. Constant waving is a sign of a machine.
- Listeners nod, look away, breathe in when they want to speak.

## Planning a shot
Write four lines per moving shot before spending credits:
1. **Weight**: where it is at the start and where at the end.
2. **Order**: eyes, head, body, feet, and what touches what.
3. **Speed**: where it is fastest, where it stops, in seconds.
4. **Afterwards**: what settles, and what the other people do meanwhile.

Act it out yourself or ask the user to film themselves on a phone, and time it. Four seconds hold *one* action: he puts the hat on, or he sits down, not both. Choose a still picture in the middle of a movement to start from: weight on one leg, a hand not there yet. A straight pose makes a stiff clip.

Keep faults out by choice of shot: cut away before hands cross, let a wall or a table hide the feet if walking isn't the point, and don't cover bad movement with a swinging camera.

## Wording
Say what the body does, in order, with its weight, at ordinary speed.

> His eyes go to the hat first. He leans, puts his weight on the left foot, takes the brim between finger and thumb and lifts it. Dust falls off. He stops, looks into it, and lets the arm drop. Ordinary speed, 24 frames, the camera doesn't move.

Avoid "gracefully", "smoothly", "slowly", "dynamic motion" and "natural movement". They give floating.

## Checking a clip
1. At full speed, once for the story and once looking only at the feet.
2. Slowly, once per hand.
3. As a strip: `python3 scripts/motion_sheet.py clip.mp4 sheet.jpg`. Compare the first and last picture, count, and read the footprints. A standing foot draws an upright bar, a sliding one a slanted bar. If marks on the ground slant too, the camera was guessed wrong.
4. Faces with `face_check.py`, eyes with `eye_meter.py`.
5. Checklist departments MOV, CHO, HND, FOO, ACT, BOD, CON and VFX. Hands, feet, blocking and weak acting: `acting.md`.

## What can't be measured
We tried. Trembling, limb length and joint speed were measured on about 30 pieces of real film from the 1940s and 50s and on about ten generated clips. The real film, small and shaky as it was, scored the same or worse, so those numbers were thrown away. Published measures also agree only partly with people: about 0.6 where people agree with each other at about 0.7. Use tools to *find* the moment and eyes to judge it, the user's above all.

## Sources
- HumanScore, six measures of the body in generated video: arXiv 2604.20157
- TAG-Bench, how far measures and AI models agree with people: arXiv 2512.01803
- People who look right and move wrong, sliding feet, a moving camera as a mask: Movo, NeurIPS 2025. Floating: PhyMotion, arXiv 2605.14269
- Sad walking: Michalak and others, *Psychosomatic Medicine*, 2009. Walks by feeling: arXiv 2003.11461
- Getting ready before moving: PMC3558633. Eyes and hands: PMC3102292. Reaching: Todorov and Jordan 1998, Desmurget and others 2005
- Gesture and stressed word: McNeill's rule, tested in PMC6137092 and *Frontiers* 2024 (1345906)
- Older walkers: PMC7789726, PMC12871602
- Open tools that read bodies from video: MediaPipe Pose (Apache 2.0, used here); NVIDIA GEM-X (code Apache 2.0, weights under NVIDIA's open model licence); SAM 3D Body by Meta (read its licence). SMPL bodies need a separate licence.
