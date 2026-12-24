# What real films taught this skill

Newest first. Each line: what went wrong, what we do now, where it lives. When a film teaches something new, add a line here, change the step it belongs to, and offer the user the updated skill. If a lesson is already in the skill and was simply skipped, say so here too: that is a sign the step needs to be harder to skip.

## December 2026: a comedy with films inside it

| What happened | Now | Where |
|---|---|---|
| A 14-minute read-through was built before anyone knew whether the story worked. The user couldn't follow it and had nobody to root for | Three-picture sample at the story step. "Who do we root for, and why?" is a gate | steps 2 and 4 |
| The story had passed three outside reviews and still failed with a real viewer | Reviews don't replace the retelling test | steps 2, `reviews.md` |
| Costumes and sets looked like no particular year | Real references before the first prompt | `casting.md` |
| Sets were tidy and told us nothing | Every object answers who, what they want or what changed | `picture.md` |
| The usual picture model was no longer good enough | Same prompts on two or three models, side by side | `casting.md` |
| The first hero looked like a famous character. **The skill already said to check, and it was skipped** | Crops made by a script, result written in the project file, no picture shown without it | step 5, `casting.md` |
| The lead was chosen for the user, and it was the wrong face. **Also already in the skill, also skipped** | Two or three leads, always; what a lead needs is written down | step 5, `casting.md` |
| Costumes were researched, drawn, and still wrong: a 1990s tie, a modern film camera, a modern cowboy hat | Period check on the *finished* picture, zoomed in, object by object | `casting.md`, steps 7 and 8 |
| Portraits were drawn before the places, so there was a different town behind every face, in the wrong kind of desert | Empty master per place first, checked against photos of that place and year | step 6 |
| Drawn from the side, two buildings had swapped places, and a truck stood where the story says there is no car | Check every angle against the floor plan and the script | step 6 |
| The face check compared a horse | It now trusts the clearest face, not the biggest box | `face_check.py` |
| The face check said "drifted" when the person was only hidden or tiny | It now says "not found" | `face_check.py` |

## Earlier in December 2026: two short trailers

| What happened | Now | Where |
|---|---|---|
| Looked like a slideshow, slow cuts, clips slowed to fill time | Real speed, 24 frames, cut on the action | step 10 |
| Dirt, scratches and shake hid the faces | Look comes from the lens; movement of a third of a pixel | `picture.md` |
| Jokes all had the same shape | The table of signs, and jokes from people who mean it | `writing.md` |
| Lead's face changed between shots | Same portrait file as reference, then measure | `picture.md` |
