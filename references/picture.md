# Faces, shots, look and cut

## Faces
- Use the approved portrait as a reference on every shot with that person, including wides and backs of heads. Words alone give a cousin.
- Keep the important face at roughly 15% of the picture height or more. A tiny face is invented each time.
- Prefer three-quarter views. Pure side views, hats that shade the eyes, big head turns and hands across the face are where people drift.
- Run `face_check.py`: 0.50 or more is good, 0.45 to 0.50 needs your eyes, below 0.45 has drifted. Side views and shadow lower the score, so look at the sheet too.
- Fix drift by starting the clip from a verified still, coming closer, shortening the clip or making the action smaller.
- Women's and older faces get smoothed most. Check them against real photographs (`realism.md`).
- **Eyes carry the scene.** One sentence per close-up, one eye action with a cause, light that reaches the eyes, no cut inside a blink (`eyes.md`).

## Everything in the frame tells the story
Set, clothes, props, sound and the people behind. For each thing ask: does it tell us who someone is, what they want, or what just changed? If not, take it out or make it do so.

| Decoration | Story |
|---|---|
| An old coat | A coat with somebody else's name sewn in the collar |
| Plates on a table | Two plates, and only one has been used |
| A guest at a party | A guest who still has her coat on |
| Street noise | A neighbour's radio that stops when they start shouting |

- One strong detail in each picture beats ten. Say it in the prompt as something someone is *doing* with the object.
- Put the reaction in the same frame as the event, small and far away if need be.
- Use the background: people there have their own problem.
- Sound works the same way. Choose the one sound that would be missed.
- Remove whatever the model adds by itself: plastic bottles, extra hats, extra crew.

## Too perfect is the first thing people see
Go over each picture for these before anything else. A yes to any of them means an edit.
- **Skin like wax**: one even colour, no shine or sweat. **Or like carved leather**: tiny wrinkles everywhere. Both are wrong (`realism.md`).
- **Clothes from a costume shop**: evenly aged, no creases at elbow and knee, decorative patches, every button present.
- **Clean ground line**: boots, hems and wheels without dust.
- **Postcard places**: straight roofs, fresh paint, everything the same age. The most beautiful picture of the batch is often the least believable.
- **Comfortable actors**: nobody hot, cold, tired or squinting. `world.md`.
- **Everything centred and tidy**: let something be cut off by the edge, let someone be looking the wrong way.
The film itself stays clean. The dirt is in the world, not on the lens.

## Crowds: no two the same
Models fill a crowd with copies. Cars, chairs, houses, hats, windows, extras, trees.
- Look up the real mix first. In 1969 the average American car was about [five and a half years old](https://www.curbsideclassic.com/analysis/cc-automotive-yearbook-1969-what-cars-and-trucks-did-americans-buy-that-year), so a full car park has mostly recent cars, a few old ones and some trucks, not two hundred of the same finned sedan.
- Name six to ten *different* things in the prompt, with colour, age and condition: "a mud-splashed pickup with a mattress in the back, a white station wagon with a dented door, a small round import, a ten-year-old sedan with one odd-coloured wing".
- Put the most different ones nearest the camera, and parked slightly crooked.
- Zoom in and count repeats. Two identical neighbours in the front rows is a fail.
- Same for people: different ages, one asleep, one looking away.

## Expressions
Write the body, not the feeling. Not "sad": "he starts to answer, stops, and presses his lips together".
Give each shot a change: the face at the end is not the face at the start. Keep a list of expressions already used, and don't repeat one.

## Hands
Always doing something specific: folding the receipt smaller, testing the rope, hiding the ring. Put the object in the hand in the still. Cut in close on hands and objects at the moment that matters, simply and without music telling us it matters.

## Shot prompt
Order: person and action → shot size and camera → place → light → sound. One action with a clear end. One camera move or none. Say "real speed, natural weight". Avoid "slow", "cinematic", "epic", "8K" and every real name.

These usually break: walking straight at camera for long, running, hugs, fights, eating, dancing, crowds, objects appearing in hands, long dialogue in one clip. Split them, or cut away at the moment of contact.

## Shot mix
- Extra-wide: people small, place large, camera still, about 3 s. Long enough to find the person.
- Medium two-shot: comedy lives here. Keep the person reacting in the same picture as the person talking.
- Close: faces changing.
- Cut-in: a hand, a lock, a coin. Under 1.5 s.
Avoid three of the same size in a row, and vary shot length on purpose.

## Moving takes
One take that goes from wide to middle to close (or back) can replace three or four cuts. It keeps people, light and clothes the same because nothing is cut, and there are fewer pictures to draw. When a user finds many three-second shots choppy, do this before anything else.
- **Somebody leads the camera.** It follows a person, a look, a bottle going round, a letter handed on. Or it stands still and people come to it. If nobody gives it a reason, it stays put.
- **Two or three sizes, one direction.** In, out, along, up or down. It ends on what matters.
- **Turn the script into takes** by looking for neighbours: face, then hands, then what they see. List them as "starts on … goes … ends on …".
- **Keep hard cuts** for letters, dials, jokes that need a jolt, montage and violence. Films inside the film may have their own rule, such as a camera that never moves.
- **Faces.** Draw the first and the last picture from the same locked portrait and give the tool both, plus a face sheet (front, half side, side). At most two leads speak. Don't go round behind a head and back. Measure the face twice a second; one bad part and the clip isn't used.
- **Price.** Read how the tool charges. If it is by the second, the gain is in exact lengths, fewer pictures and fewer retakes, and less than the user may hope. Say so with numbers.
- **Test first**, with the take that has the most face in it.

## Light
From somewhere real: a window, a lamp, the sun at the hour the script says. The same direction across a scene. No glow around people, no blown-out whites; details in both the brightest shirt and the darkest hat.

## Vintage look
What the user liked: clean, warm widescreen western. What was rejected: dirt, scratches, heavy red, bright washed-out shots, and shake.
- `vintage_look.py` gives soft edges, slight bend, warm tans, blue skies and fine grain.
- Movement: none by default (`--jitter 0`). Some users want a hint of film-gate movement, about a third of a pixel at 1600 wide; ask, and ask again for the next film. Steady the clip first if the AI added its own shake.
- Order: match exposure between shots, then look, then titles on top.
- Night: decide the one thing the shot is exposed for (a screen, a lamp, a window). Everything else sinks, colours go first. Look at real night photographs of the same kind of place before the prompt.
- Always show a before and after still first.

## Titles
Titles may be as wild as the film. Draw them as graphics in the edit, never inside the AI picture, and check the spelling. Keep them readable for as long as it takes to read them twice.

## Before the film goes out
| Check | How |
|---|---|
| Same faces | `face_check.py` on the finished cut, plus your eyes |
| Right year | Period check, zoomed in, on every new object |
| Nobody famous | Lookalike check on one clear frame of each person |
| Clothes, props, clock, weather | Against the continuity sheet, cut by cut |
| Wrong cuts | Every cut at a quarter speed: no flash frames, jumps or frozen ends |
| Motion | No slowed clips; same frame rate throughout |
| Voice | Every word clear on a phone speaker; right mouth moving |
| Text | Every title and sign spelled right |
| Film marks | No stray watermarks, extra fingers, extra people, modern objects |
