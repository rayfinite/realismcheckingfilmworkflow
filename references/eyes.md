# Eyes, ears and the life on a face

Contents: Why eyes come first · How a real eye looks · What eyes say · How eyes move · Eyes on set and in the cut · Ears · The life card · Signs by cause · Prompts · Sources

## Why eyes come first
People read a mind from the eyes before the mouth, and it works even when the rest of the face says something else. For each close-up write one sentence, "his eyes tell us that ...", before drawing it. If nobody can guess it from the finished eyes alone, the picture isn't done, however real it looks. `scripts/emotion_read.py` gives a second opinion. In a study, faces were called human more often when they seemed alive in the eyes (`models.md`).

## How a real eye looks
- **The wet surface is a mirror.** Both eyes see the same place, so both reflect the same thing at the same spot: sky over a dark horizon, a window, a lamp, a lit film screen. Name what is in front of the person. Different reflections in the two eyes are one of the best-known signs of a generated face.
- **Pupils and irises are round** and equal. Dark eyes hide the pupil, and that is fine.
- **The upper lid covers the top of the iris** (it sits about 3.5 mm above the middle of the pupil; the iris is about 12 mm across) and throws a shadow on the ball.
- **The white isn't white.** Cream or grey, usually darker than lit skin, a few red threads near the corners.
- **Wet line** on the lower lid, pink moist inner corner, short uneven lashes.
- **The two eyes differ** a little in lid and brow.
- **Under a hat at noon** real eyes are slits in shade with no light in them. That is right in a photograph, but a film needs them: push the hat back, turn him to the light, or let pale ground light his face from below.

## What eyes say
How far the lids are open is what people read first. In a study of eye pictures it explained most of what viewers saw.

| Lids | Reads as |
|---|---|
| Wider | Fear, wonder, surprise, interest |
| Narrower | Suspicion, contempt, dislike, judging, looking closely |
| Lower lid pushed up, cheeks lifted, folds at the outer corner | Real pleasure |
| Smile below, eyes unchanged | Politeness, or a lie |
| Upper lids low and still, gaze stopped | Grief, exhaustion, thinking inward |

Add **where**: at the person (wanting something), at an object (a secret), down (shame, respect), quickly there and back (hiding something), nowhere (counting, remembering). Then **what it costs him** to look, or not to look.

Plan it as a table, one row per close-up, and never the same row twice in a scene:

| Shot | He looks at | Lids and brows | The thought | It changes to |
|---|---|---|---|---|

## How eyes move
- They **jump and rest**. They glide only when following something that moves.
- **Eyes first, head after.** For a small glance the head stays.
- Upper lids go up and down with the gaze.
- **Blinks**: about 17 a minute at rest, 26 while talking, 4 to 5 while reading. A short one lasts about 0.2 second, a long one 0.6. People blink at the end of a sentence, on a change of thought and with a turn of the head.
- **A long blink from a listener** tells the speaker "enough, I understand". Use it on purpose.
- **Talking**: the listener looks more than the speaker. The speaker looks away to think and comes back at the end of the sentence. Looks between two people last a couple of seconds, not a whole scene.
- Resting eyes make corrections far too small to see as movement (about a tenth of a degree). Ask for "still, alive", not for trembling.

In a video prompt give one eye action with a cause: "he glances up at the hill, comes straight back, and blinks once". Then run `scripts/eye_meter.py` on the clip and watch it frame by frame: do both eyes land together, do the lids follow, does the reflection stay in place?

## Eyes on set and in the cut
- Light the eyes on purpose, with something that belongs in the place.
- The sharp plane lies on the nearer eye.
- Actors who want power blink less, so an unblinking look means strength or threat. Everybody unblinking looks like dolls.
- Cut just before a blink, not inside it. A blink often marks the end of a thought, and that is where the cut wants to be.

## Ears
They matter less than eyes, but a wrong ear spoils a face.
- **Place**: top level with the brow, lobe level with the bottom of the nose, leaning back 15 to 20 degrees. Adults: about 6 cm long and half as wide, standing 20 to 30 degrees from the head.
- **Inside**: a thin rolled rim; a groove; a second raised fold that splits in two at the top; a deep bowl; a small flap before the hole; a soft lobe. Models flatten the second fold and turn the ear into a smooth cup.
- Ears get longer with age, mostly in the lobe.
- **From the front they are narrow.** Models turn them to the camera like handles.
- **They move, hardly.** Looking hard to one side bends the rim 1 to 4 mm. A big smile or a clenched jaw moves them more than listening does; listening moves them by less than a millimetre. So let them ride along with a laugh, and never animate them on their own.
- Colour does more: red from shame, cold, drink or effort, and glowing against low sun.

## The life card
A face is a record. Before drawing a main person, fill this in from the script, and keep one line per story day on the continuity sheet.

| | Always (years) | This week | Today |
|---|---|---|---|
| Sleep | | | |
| Food and water | | | |
| Drink, tobacco | | | |
| Sun, wind, work | | | |
| Worry, grief, illness | | | |
| Real age, and the age they look | | | |

Choose **one or two visible signs per picture**. The rest is for you. And let somebody in the scene notice.

## Signs by cause
| Cause | In the eyes | On the face | Don't |
|---|---|---|---|
| **No sleep** | Heavier, swollen upper lids; dull; darker below; a little red | Paler, corners of the mouth lower, looks sad | Red like an infection |
| **Hungry for weeks** | Set deeper, dark hollow, loose skin around them | Hollow temples and cheeks, bones show, dull thin hair, cracks at the corners of the mouth | Dirt instead of hunger |
| **Drinking heavily** | Puffy below, glassy | Broken veins on the cheeks, flatter middle of the face, more forehead lines | The comic red nose alone |
| **Smoking for years** | Folds at the corners, puffy or hollow below | Lines around the lips, thinner lips, lines beside the mouth | |
| **Sun and wind for years** | Deep folds from narrowing them | Uneven colour, brown spots *darker* than the skin, coarse folds, leathery neck, pale where the hat sat only if the user wants it | Evenly spread freckles |
| **Worry** * | Stop on nothing, brows never quite let go | Tight jaw, bitten lip, badly shaved | Frowning all the time |
| **Age** | Lids hang, opening gets narrower, lower lid sags | Longer lobes, thinner lips, loose neck | Only wrinkles added to a young skull |
| **Well** * | Clear, lids lifted | Colour in the lips | Everybody poor looking ill |

\* From acting and make-up practice, not from a study.

**Dark circles come in kinds**: brown (skin colour, often inherited), blue or purple (blood showing through thin skin), and a plain shadow in a hollow, which gets worse with light from above and goes away with light from the front. Choose one, because it decides whether they may change between shots.

These signs overlap, and real people differ. They are for telling a story about an invented person, not for judging a real one.

## Prompts
**Eye close-up** (once per person): *very close, hairline to the tip of the nose, both eyes on a person beside the camera, low sun from the left. Heavy upper lids cover the top of each iris and shade the eyeball. Whites dull cream-grey. Each iris a clean round disc, darker at the top. Both eyes mirror the same small pale patch of sky with the dark line of the ground below it. A thin wet line on the lower lids, pink inner corners, short uneven lashes, one lid a little lower.*

**Ear close-up** (once per person): *from the side, light raking across so every fold has a bright crest and a dark side. Thin uneven rim, a deep groove, a second ridge as high as the rim that divides in two near the top, deep bowl, small firm flap, short soft lobe. No spots, no bumps.*

**A thought**: say what he has just heard, what he looks at, what the lids do, what the mouth doesn't know yet. *"He should be watching the film, but his eyes have slipped down to the right to look at her, and he hopes she won't notice."*

**When a feeling is misread**: go wider. Puzzled needs a tilted head, one eyebrow, and a hand looking for something. Ashamed needs drawn-up shoulders, a hat turned in the hands, red ears. Write what it is not: *"no anger, brows not pulled together"*, *"not grief, no tears"*.

**A state**: *"He has lain awake for three nights worrying about money. The upper lids hang lower than usual. Soft bluish shadows under both eyes, the kind anybody gets. The whites are dull, not red. He is healthy, only worn out."*

## Sources
- Lee and Anderson, *Reading What the Mind Thinks From How the Eye Sees*, Psychological Science, 2017: wide and narrow eyes.
- Hu, Li and Lyu, 2020; Guo and others, 2021: reflections and pupils in generated faces.
- Eyelids: PMC10371930 (lid distances by age); van den Bosch and others, 1999 (lids and age).
- Blinks: Bentivoglio and others, 1997 (rates); Hömke, Holler and Levinson, 2018 (short and long blinks).
- Gaze: Kendon, 1967; Bavelas and others, 2002; Ho and others, 2015; PMC5844880 (length of looks).
- Small eye movements: Jörg and others, 2018.
- Cutting on blinks: Walter Murch, *In the Blink of an Eye*, and interviews.
- Ears: PMC3312149 and PMC5550315 (position and angles); PubMed 12900628 (lobe and age); Strauss and others, eLife, 2020 (movement).
- Sleep: Sundelin and others, Sleep, 2013. Drink and tobacco: Goodman and others, 2019 (women, their own answers). Sun: MSD Manual, *Chronic Effects of Sunlight*. Hunger: guides to the nutrition-focused physical exam. Dark circles: PMC4756872, PMC4924417.
