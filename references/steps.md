# The steps in detail

Contents: 1 Loglines · 2 Story · 3 Treatment · 4 Screenplay · 5 Cast · 6 Locations · 7 Props · 8 Storyboard · 9 Filming · 10 Edit · Films inside a film

## 1. Loglines
Write 3 to 5 that differ in kind, not in decoration. Each is one or two plain sentences: who, what they want, what is in the way, and why it has to be now. Under each, add one line on why it could only be this film, and one on what will be hard to make with AI.

Check: can you see the main character in one room, wanting one thing? Does the deadline have a cause? Is the title already a known film? Search before showing it.
AI-friendly signs: few faces, few places, a reason for odd lips or odd acting. AI-hard signs: crowds, fights, long unbroken dialogue, children, animals doing tricks, readable text.

Give your own pick and the reason. Then stop.

## 2. Story
One page, in plain past or present tense, with the ending. Then a short list of "why" questions, each with its answer: why them, why now, why don't they just leave, who pays for it, who knows what.

A story passes when no answer is "because the plot needs it". If two answers contradict each other, fix the story now, not in the script.

Then three tests that reviews don't replace:
1. **Who do we root for, and why?** One sentence, about a want anyone can feel: "she wants her brother to answer the phone before he moves away". If it needs the plot explained first, there is nobody to root for yet.
2. **Retelling.** Write it the way you'd tell a friend in five sentences. If the friend would ask "wait, who?", simplify. Use everyday words.
3. **Three-picture sample.** The main person wanting something, the funniest moment, the last image. Cheap stills, rough is fine. People can't judge a look or a character from prose, and a wrong direction found here costs cents. Pictures of people go through the lookalike check first.

## 3. Treatment
Scene by scene: place, time, who is there, what changes, and the one image to remember. For each scene give an honest length in seconds.
Start the continuity sheet here from `assets/continuity-sheet.md`: dates, ages, clothes, props, clocks, who knows what. Every later step is checked against it. Fill in two of its tables now, because both change the story: **world** (place, weather, atmosphere, feeling for every scene, see `world.md`) and **set up and pay off** (`writing.md`).
Cut any scene where nothing changes.

## 4. Screenplay
Write in Fountain (plain text). Read `writing.md` first. Then:
1. Run `script_tools.py check`. Length = spoken words at about 150 a minute, plus the silent time you add up scene by scene. Page count overestimates short comic scenes badly.
2. Read every line aloud in the head of the person saying it. If two people could swap lines, rewrite one.
3. Go through the continuity sheet line by line. Every noticeable object has a second use, and every scene has weather that somebody feels.
4. Outside review (`reviews.md`), fix, and review again in a new chat.
5. Send the PDF for reading and the .md for other tools. Say which lines you are least sure of.

**If the user wants to hear it first** (many do, and they are right): make a read-through. Temporary voices over one still per scene or shot, captions, a picture number in the corner so notes are easy, simple sounds, and a line saying what is temporary. Ask three things only: did you follow it, who did you root for, where were you bored? Do this only when the story has passed step 2. It is a test of the script, not a repair for an unclear story.
What works: narrator plus one clearly different voice per person, the line on screen with the speaker's name, a scene number and picture code in the corner, close crops of the same stills so the picture changes every few seconds, and a machine transcript of every line to catch words nobody can understand. It runs about half as long again as the film, because the action is read out: say so.

If the answer is "I didn't understand it", go back to step 2. Don't polish the script.

After the user approves it, the script is frozen. Later changes are listed and shown, never slipped in through the storyboard.

## 5. Cast and looks
Read `casting.md` first. In this order: real references, picture model, the lead, everyone else, lookalike check.

For each person: a neutral head-and-shoulders portrait, a three-quarter view and a full-length picture in costume, on a plain background with even light. Show 2 or 3 candidates per lead and let the user choose. Don't pre-pick, even when one seems obvious.
- Uneven skin, ordinary teeth, a face with a history. Beautiful and symmetrical reads as AI, and so does carved, over-detailed skin.
- **Real beside new.** Lay every face next to real photographs of such people at the same size, and measure it: `realism.md`, `scripts/realism_check.py`. Show the user that sheet.
- **Eyes and ears**: one approved close-up of each per person, then used as references everywhere. Fill in the life card (`eyes.md`).
- **Can the eyes act?** For each lead draw four to six moments from the script without dialogue, each with another look. If someone who hasn't read the script can't guess the thought, choose other words or another face.
- Make the cast easy to tell apart: age, build, hair, silhouette.
- **Lookalike check before the user sees anyone.** `lookalike_crops.py`, then a reverse image search, then the result in the project file. An empty cell there means the picture can't be shown yet. Ask the user as well.
- One outfit per person per story day, written down exactly, *with its wear*: what is faded, mended, stained and by what. The sheet is the wording you paste into prompts.
- **Then one locked picture of that outfit**, full length, built from dated photographs. Every later picture uses it: `costumes.md`. Prove it with `match_sheet.py` before you show the cast.
- One line on how each person walks and one habit of the hands: `movement.md`.
- After every batch, recheck the whole cast (`casting.md`).
- Keep a lead across films only if the user wants the same actor. Then use the *same picture file*, not a new one "like" it.

## 6. Locations
A master wide of each place, the reverse angle, and a small floor plan saying where the doors, windows and main light are. Pick places the people in the story could really get or afford. Reuse beats variety: one set redressed three ways is cheaper, and in a film about cheap films it is also a joke.

Do this before any picture with people in it. Without a master, the model invents a new town behind every face.

1. **Ask the user what they remember** of places like this (`world.md`). Then **look at the real place.** At least two real photographs for *every* place, also one that is on screen for ten seconds, and also when the place is invented (use its real-life parents). Photos of that place *in that year*, for the ground, rock and plants, the height and shape of houses, wall materials, roofs, wires, boats, vehicles. Note the source of each.
2. **List what each building must do in the script**: a roof somebody stands on, a window something comes through, a door, a way round the back. Then **draw the master wide, empty**, no people. Say what stands on the left and right, near to far.
3. **Draw the other angles from the master**, not from words. Then walk round it: from the reverse angle left and right swap; from the side, near and far become left and right. Models get this wrong often, so check every building against the floor plan.
4. **Check against the script.** Nothing may be there that the story says is gone, broken or not affordable.
5. **Too perfect?** Real places are mended, uneven and used (`world.md`). A place that looks like a postcard fails, however beautiful.
6. **Period check** (`casting.md`), zoomed in on edges, ground and horizon, where litter, plastic, pipes and modern vehicles hide.
7. **Work out the sun.** Decide which side of the plan is north, then run `scripts/sun.py` for the hour of every daytime scene and write the arrows on the plan. Check shadows in every view, which walls are lit, who sits in shade, and any line in the script about shade or light.
8. **Walk every scene through the plan** with the script in hand, before showing anything. Who sits where, and what is behind them? Which wall does the window or the falling man need? What does somebody see from there? Where does the camera stand, so that a rider comes in from the side the script says? What is lying there that only arrives in a later scene?
9. **Make the opposite view of every place**, rooms too, with its own camera point on the plan. Say in the prompt what is left, right, near and far from there; models like to mirror it. Then compare inside and outside with both pictures open at full size, one door and one window at a time, and count the steps from the corner.
10. **Lay all pictures of one place side by side**: same hills, same ground colour, same buildings, same sun. Sun where it can't be: after two failed edits, `scripts/relight.py`.
11. **No open lines.** Go back to the checklist until every line is a yes or honestly doesn't apply, before the props.

## 7. Props
Start from the set-up and pay-off table: a prop that is drawn must be on it.
Run the period check in `casting.md` on props *and* costumes, also on things the model added. Then, only for props that matter to the story or appear in more than one shot: a clean picture, who owns it, where it lives, and its state in every scene (full, broken, wet, missing). Avoid readable words inside generated pictures; add signs, letters and posters in the edit.
Draw props in groups by owner, not one by one. Order papers, dials and signs blank and letter them yourself (`lessons.md`). Send one sheet with all of them, each state next to the other, and a table: prop, owner, states in story order. An animal is a prop and a cast member: both sides, marks written down, tack for each scene.

## 8. Storyboard
One still per shot, made with the approved portraits, places and props. Under each: shot number, script line, size, one action, one camera move, seconds, sound.
First join neighbouring shots into moving takes where a person can lead the camera (`picture.md`, "Moving takes"). A moving take gets two to four stills: where it starts, what it passes, where it ends.
**Cheaper first boards.** Six very wide frames on one sheet (two columns, three rows, each described in its own line, with cast and place pictures as references) cost one picture and keep faces and light alike. Cut them apart afterwards. Good for a read-through or a rough board. Redraw the key frames alone for the final one.

Check it in this order:
1. **Script.** Every line and action of the script has a shot, and no shot invents one.
2. **Side by side.** For each cut: clothes, hair, hands, props, light, screen direction, clock.
3. **Faces.** `face_check.py` on the stills. A weak still becomes a weaker clip. Then the lookalike check on every clear face, because faces drift.
4. **Period.** The check in `casting.md`, zoomed in, on each picture.
5. **Story in the frame.** Cover the caption. Can you still tell who wants what? If not, change the picture (`picture.md`).
6. **Rhythm.** Add up the seconds. Look for the same size of shot three times in a row.
7. **Expressions.** Lay all the faces next to each other. If two match, change one.
8. **World.** The five checks at the end of `world.md`, then the "too perfect" and "crowds" lists in `picture.md`.
9. **Checklist.** `checklist.py sheet --step B`, every line marked.

Send the full board with the total credits and wait. Never film from a still that is nearly right: motion makes its faults worse.

## 9. Filming
1. Film three test shots first: the hardest face, a wide, and a hand cut-in. Show them.
2. After the yes, film in small batches. Save each clip with its shot number.
3. Before each order fill in `assets/take-card.md`: what each person wants and what changes it (`acting.md`), and weight, order, speed and what settles for moving shots (`movement.md`).
4. Measure each clip with `clip_check.py`, then watch it once for each kind of fault: the eight passes in `shots.md`. Hands with `hand_sheet.py`, spoken lines with `speech_check.py`. A clean measurement is not a "keep".
5. Cut it between its neighbours, then give the verdict and log it: keep, keep seconds, retake or back to the board, and the credits used.
6. On a retake change **one** thing. After three failed tries the shot is wrong, not the prompt: split it, move the camera or cut it.

## 10. Edit
Rough cut with temporary sound first, for pace. Then dialogue, effects, music, titles, look, final sound.
- Give every scene its weather in sound: one bed and one sound only this weather makes.
- Start each shot late and leave it early. Hold extra-wides about 3 s.
- Stay at 24 frames a second everywhere. A clip slowed to fill time looks wrong at once; use a shorter shot.
- Period dubbing can be slightly loose on purpose. Everyone must still be easy to hear: check quiet words, the last minute most of all, and lower music under speech.
- Watch the whole film once with sound and once without before sending it.
- Say plainly in the message: length, credits spent, the weakest shots.

## Films inside a film
- Write the outer story first. Each inner film must change something in it. If an inner film can be removed without harm, it isn't in the story yet.
- Give each world its own rules (picture shape, light, sound, acting), and write them down, so we always know where we are.
- Inner films can be cheap, badly dubbed and overacted. The outer film cannot.
- Plan them as fragments. We need the best forty seconds of the vampire film, not its plot.
- Keep a table: inner film, what we see, what it does to the people outside.
