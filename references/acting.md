# Acting, movement and voice

Read this before writing a shot with people in it, and again before judging the take. A picture can pass every realism check and still be dead, because nobody in it wants anything. Checklist departments: ACT, CHO, HND, FOO, MOV, VOI, EYE.

## 1. Before the order: give them something to do
Write four things on the take card for each person:

1. **Wants**: one verb aimed at somebody. *She wants him to put the bag down.* Not "she is worried".
2. **Tries**: how, in this beat. Asks, jokes, waits him out.
3. **Changes when**: the word or thing that ends the try. A new beat starts when a try fails, news comes in, or the power moves.
4. **Hands and feet**: the small task, where it stops, where they stand at the end.

Then write the prompt from 2 to 4 only, as things a camera can see. The tool turns a feeling word into a mask.

| Instead of | Write |
|---|---|
| He is sad | He folds the letter along its old crease, starts to speak, folds it again |
| She is angry | She keeps wiping the same clean plate and doesn't turn round |
| He is nervous | He answers before she has finished, then checks the door |
| They are in love | He moves his chair out of her sun without mentioning it |

One turn for each take. Two turns in eight seconds usually come out as one blurred one. Put the turn after the middle, so that there is time before it and a reaction after it.

## 2. Weak acting: what it looks like and what to change

| You see | It is | Change |
|---|---|---|
| The face shows the feeling, nothing happens | showing instead of doing | give a verb and a task |
| Sad from the first frame to the last | playing the end | start picture with a neutral or opposite face, end picture with the change |
| The listener waits, still | not listening | write what the listener does at which word |
| All react at the same time | a chorus | one is first, one is late, one missed it |
| The hand acts out the word | illustrating | give the hands work |
| A pause with nothing in it | empty | say what is decided in it, or cut it out |
| Calm again in the next shot | reset | write "still out of breath from before" on the card |
| Big face in a close-up | wrong size | halve it: only the eyes and the breath |
| Everyone equally lively | one energy | one tired, one in a hurry |
| Eyes alive, body dead | face only | shoulders, breath, weight on one foot |

If two retakes don't bring it to life, the fault is mostly in the scene: nobody wants anything there. Go back to the script.

## 3. Blocking and choreography
Draw the floor plan first, then the moves, then the camera. For a dance, fight, crowd or piece of work:

- **Count it out.** Each phrase has a start pose, a path, an end pose and a length. Two to four seconds is what the tools hold well. The end pose of one is the start picture of the next.
- **Four questions about each body**: heavy or light? straight at it or wandering? sudden or drawn out? held back or let go? Two people in one scene should have different answers.
- **What the move does**: nearer, farther, higher, lower, between. If it does nothing, they stay where they are.
- **A little wrong**: one is late, one looks at his feet.
- Kisses, nakedness and children: department WEL, before any picture is made.

## 4. Hands
Fewer is better. Most shots need one hand doing one thing.

- Give the first *and* last picture with the hand already right, large and sharp. The tool keeps what it can see.
- Avoid, or cut around: fingers crossing fingers, tying, dealing cards, playing an instrument, two people's hands together. Show the start, cut to the face, show the result.
- After filming: `python3 scripts/hand_sheet.py take.mp4 hands.jpg`, then count in every tile. It is a magnifying glass, not a judge: the reader draws five fingers on any hand.
- One bad moment of under half a second: cover it with a cut-in, or cut before it.

## 5. Feet
- Ask first if the feet must be seen. Knees up is a normal walking shot.
- In full figure: plain ground with marks, side view, real speed, the distance written down ("four steps, from the well to the door").
- After filming: `python3 scripts/motion_sheet.py take.mp4 feet.jpg`. A standing foot draws an upright bar, a sliding one a slanted bar. Marks on the ground must be upright too, or the camera was guessed wrong.
- Repair in this order: crop to the knees, cut on the step, hide it behind something in front, retake.

## 6. The spoken line
Direct the voice as you would a person: to whom, to get what, how far away, what just happened to their breath. Leave out the feeling word.

- **Three readings of each line that matters**, with three different wants. Not three volumes.
- `python3 scripts/speech_check.py take.mp4 --says "the line" --lips lips.jpg` finds missing and changed words, a flat tune, sentence ends that are all alike, odd speed, an ending that sinks or is cut off. The picture shows the mouth over the sound: lips shut on p, b and m, resting where nobody speaks.
- Then listen with eyes closed and ask: who is it said to, and what does he want? If you can't tell, the reading is wrong, however clean it is.
- **A new voice on old lips**: choose the best performance first, then move it into time. Match breath, effort and distance, then room, then lips.
- Never use the first and last word of a generated line without listening to them alone. That is where they break.

## Where this comes from
Directing actors through wants and listening, and "playing the result" as the main fault, are the common ground of screen acting teaching; Judith Weston's *Directing Actors* is the usual starting point ([a director's notes on it](https://filmdirectingcoach.substack.com/p/take-3-my-notes-on-directing-actors-77d)). The four movement questions are Laban's [effort qualities](https://vimeo.com/427836602). Performance before sync: [ProVideo Coalition](https://www.provideocoalition.com/28-weeks-post-audio-week-1-replacing-dialog/), [Vancouver Film School on dialogue editing](https://vfs.edu/node/8663). Breath and projection in replaced lines: [IndieWire interview](https://uk.news.yahoo.com/why-adr-just-might-filmmakers-130000615.html). The advice on prompts, seconds and retakes is from our own tests and may change with the next model.
