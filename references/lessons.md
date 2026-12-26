# What real films taught this skill

Newest first. Each line: what went wrong, what we do now, where it lives. When a film teaches something new, add a line here, change the step it belongs to, and offer the user the updated skill. If a lesson is already in the skill and was simply skipped, say so here too: that is a sign the step needs to be harder to skip.

## 25 December 2026: smooth skin, a modern haircut and money

| What happened | Now | Where |
|---|---|---|
| Three faces passed the checklist, and the user asked why the skin was so smooth and fake | The meter can't see smoothness. Lay the face beside real ones | `realism.md` |
| The script said "orange hair", so the hair came out like paint, with eyebrows to match | A colour word becomes real hair of that age: faded, several tones, grey, pale brows | HAI lines |
| The cut was today's: cropped sides and a tuft. The user saw it at once | Dated pictures for hair, as for clothes, before drawing | HAI lines |
| Twenty paid pictures went into one supporting part, because drawing came before research | Research and free tools first. One test picture. Say the number and the price before each order | PRD lines |
| An order that broke off was called "not charged". It had been | Read the service's whole record, not a filtered one | PRD lines |
| The image search named one actor twice. It was written in the file and not said. The user picked that face, then saw the likeness himself | Any name that comes up twice is told to the user in the message | CAS lines |
| Trousers came out clean and ironed, whatever the words said | A cut-out of real trousers from an archive slide goes in as a reference | `costumes.md` |
| Striped pyjamas looked like a prison uniform | Name what the outfit calls up from a distance, before anybody sees it | COS25, `costumes.md` |
| A coat that opens at the back still had its collar in one piece | Could somebody really get out of it? | COS26 |

## End of December 2026: the clothes, the matching and the movement

| What happened | Now | Where |
|---|---|---|
| Pictures were shown after a face match and a skin measurement only. The user asked why the skill didn't show in the image | No sheet, no picture. The result goes along in one line | `SKILL.md` |
| Waistcoat with holes and no buttons, cloth like suede, rips without a cause, everything brown, another outfit in every picture | Dated photographs, a list of pieces, one locked wardrobe photograph | `costumes.md` |
| "Frayed collar" gave a fringe, "one point curling up" gave two matching curls | Ask for little, say where, make left and right differ | `costumes.md` |
| A place that already had approved pictures was invented again | The place is a reference too, and the wording says where the camera stands | `matching.md` |
| With the street as a reference, the model still moved a house across the road | A floor plan first, then a master from every side that will be filmed | `matching.md` |
| A costume was corrected four times, and each copy came out crisper than real photographs | Measure, soften, then lock. New states are drawn from the softened master, not from each other | `costumes.md` |
| A star had been cast round and heavy, although the script says a thin man doubles for him from behind | Search the script for sentences that compare two bodies before drawing either | `casting.md` |
| Sweat looked like spilled coffee; a 1960s boy got jeans pockets | Wording for both | `costumes.md` |
| A belt end floated in the air behind a hat | Follow every strap from end to end | COS24 |
| We built a meter for trembling, limbs and joint speed. Real old film scored the same as generated clips, or worse | Thrown away. A strip of frames shows more: it caught a hat changing shape | `motion_sheet.py` |
| A checklist line had been changed in the readable copy, not in its source | Change `assets/checklist.txt`, then run `checklist.py md` | `checklist.py` |

## End of December 2026: a face that passed every check and still looked generated

| What happened | Now | Where |
|---|---|---|
| The new lead passed the six-view check, and the user said something was still artificial | Faces are laid beside real photographs at one size and measured | `realism.md`, `realism_check.py`, step 5 |
| **This skill caused it**: it told us to ask for pores and veins, and to repair pictures by editing them | Ask for what a camera sees at that distance; draw again from one soft reference, never edit an edit | `realism.md`, `casting.md` |
| The soft reference fixed the skin and blurred the eyes and ears | One approved close-up of the eyes and one of the ear per person | `eyes.md` |
| Looking real was not enough: eyes have to say something | One thought per close-up; four to six silent moments drawn before a lead is locked | `eyes.md`, step 5 |
| First try at tiredness was too polite, the second looked like an infection | One or two signs, softly, and say what he is not | `eyes.md` |
| The best face model for video on paper turned out to exclude the user's own country in its licence | Read the licence itself, not the label, before any test | `models.md` |
| A new blink counter reported blinks on the backs of heads | Check every new measuring tool by eye on real film before trusting it | `eye_meter.py` |
| Nobody had written down how people slept, ate and lived | Life card, and a state line per story day | `eyes.md`, continuity sheet |

## Late December 2026: recasting the lead

| What happened | Now | Where |
|---|---|---|
| The user felt the approved lead was "a mix of many actors". The search agreed: a dozen results were one star of the genre | Cast in everyday clothes first, costume later | `casting.md` |
| Two searches looked at the shirt and not at the face | Crop hair to chin; a check that describes clothes doesn't count | `casting.md` |
| Repairing one mark on a face almost removed something a line in the script talks about | Search the script for the person's name before drawing them | checklist, Casting |
| One good portrait looked sad and closed; a small change of expression made him likeable | Judge a lead in at least six pictures | checklist, Casting |
| 53 notes were not enough | A list by film department, with levels | `checklist.md` |

## Late December 2026: the first full read-through

| What happened | Now | Where |
|---|---|---|
| The weather did nothing: heat without sweat, night without cold | A layer of its own, decided per scene before writing, and used in the plot | `world.md`, steps 3, 4, 8 |
| Several clear objects were never used again, and one real local custom only confused people | Set-up and pay-off table | `writing.md`, step 3 |
| Skin like wax, costumes like a costume shop, a village like a postcard, no dust | "Too perfect" list, checked first | `picture.md`, `world.md` |
| Hundreds of nearly identical cars | Look up the real mix, name different ones, count repeats | `picture.md` |
| A short scene was drawn without looking at a real place first. **The skill already said to** | Two references per place, with a table to fill in | step 6, project template |
| A boy's "sticking-out ears" came back pointed | Plain words, then anatomy at full size | `casting.md` |
| One man looked 25 at night and 70 in the sun, and a woman in disguise became somebody else | Row test for the whole cast after every batch | `casting.md` |
| A real country and year brought more trouble than they were worth | Invented place with real parents | `world.md` |
| The user kept correcting pictures from lived experience, one at a time | Ask for that experience before drawing | `world.md`, step 6 |
| A search for real photographs of a place returned AI fakes among them | Only references with a known source | `casting.md` |
| Notes were kept but not looked at again | One list by film department, made into a sheet per step; nothing goes out with an unmarked line | `checklist.md` |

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
| An expression model was called free for commercial use because of the badge on its page. Its paper says academic research only, and it learned from closed models' pictures | Read the paper and the training data too, not only the licence badge | `models.md` |
| "Make our own model" could have meant months of work | Say what it is: a small add-on, from about a hundred photographs chosen by hand, tested blind | `training.md` |
| A moment read as angry when it should be puzzled, and as sad when it should be ashamed. Eyes alone couldn't carry it | Step back to the waist. Give the hands and shoulders a job, name the feeling it must *not* be, and say what was just said to him | `eyes.md` |
| Our first add-on made skin waxy at full strength, and the measuring script still passed it. At half strength the user liked it, though the assistant had already called it failed | Eyes before numbers, and the user's eyes before ours. Test several strengths | `training.md` |
| Drawn from the side, two buildings had swapped places, and a truck stood where the story says there is no car | Check every angle against the floor plan and the script | step 6 |
| The face check compared a horse | It now trusts the clearest face, not the biggest box | `face_check.py` |
| The face check said "drifted" when the person was only hidden or tiny | It now says "not found" | `face_check.py` |
| One person per round made the user say "we are going very slow" | Once the lead is locked, draw the rest of the cast together and ask for one yes on one sheet. Several windows can draw at the same time | step 5 |
| Moustache, round glasses, black suit and an umbrella turned an unknown face into a film star | Props and glasses make a likeness too. Take the props away and change the head, not only the clothes | `casting.md` |
| The image search answered with hats, dresses and a handkerchief | In casting pictures keep the face free: no hat, nothing held near it, looking at us. Props come in the next picture | `casting.md` |
| A joke hat was drawn so small that it looked like a mistake | A thing that is wrong on purpose is a real object, one size wrong | `costumes.md` |
| From the hill, two houses were only thin walls, but the script has somebody on the roof and scenes inside | List what each building must be able to do (roof, back window, door) before drawing the outside | step 6 |
| The floor plan was drawn mirrored, and a room showed open desert where the next house stands | Draw the plan from the master, stand in each camera point, and say aloud what is left and right. A room can be mirrored if there is no writing in it | step 6 |
| "A bill on the table" became a banknote, "a count of 61" can't be drawn by a model | Say "shop invoice". Exact counts, writing and signs are added by hand or script afterwards | step 7 |
| A gown got curtain rings in a story where all the curtains were stolen | Check every new idea against the continuity sheet, also your own good ones | `matching.md` |
| Ten windows opened at once set off the site's robot check, and downloads failed | Four or five at a time, with pauses. Only the user can allow a robot check | step 6 |
| The user had said yes to the places and asked for "no logical errors". A walk through the script on the plan found about a dozen, among them: a hill missing from one view, a window in the back wall outside and the side wall inside, a chair with the bar behind it instead of the window, a blanket that only arrives two scenes later, lit tail lights before the moment when lights come on | The checklist asks whether things look right. Walking each scene through the plan asks whether they *work*. Do both, before the first showing | step 6 |
| Shadows fell left in one view and left again in the opposite view | Work out the sun once, write it on the plan, and say in the prompt where shadows fall in *that* view | step 6, `sun.py` |
| The script said "the only shade", but the tallest house threw a bigger one | When the sun and the script disagree, change the line. It is free | step 6 |
| Asked to fix a shadow, the model also wiped out tyre marks the story needs | After each edit, look again for every story object in the picture, not only for the thing that was changed | step 6 |
| Small edits to a crowded picture came back almost unchanged | Real measurements in a fresh prompt (rows twelve metres apart, wheels on a knee-high ridge) worked the first time | `casting.md` |
| A drive-in at night looked like a computer picture: every car evenly lit and equally sharp, seen from a crane, a blank white screen | Night is exposed for its brightest thing. Say what the film is exposed for and let the rest go nearly black, with thin light on edges only. Stand where a guest could stand. Put a real picture on a cinema screen. Then draw the wide shot *from* the close one that worked, so light and grain carry over | step 6, any night picture |
| A clip of hands had been used in a finished trailer. Cut out and laid in a row, one hand had a second thumb at the start, and a bandage was gone two seconds later | Every take with hands goes through `hand_sheet.py`, and somebody counts in every tile | `acting.md`, department HND |
| Automatic warnings for hands (sudden change of shape or side) and a number for lip timing went off on real people as often as on generated ones | Both thrown away. The tools now show large pictures in order and leave the judgment to a person | `hand_sheet.py`, `speech_check.py` |
| The user missed acting, dialogue, choreography, hair and make-up, and asked for every main job on a big film | A table of the whole crew, seven new departments and 195 new lines | `crew.md` |
| More lines than anyone will mark for one clip | A short sheet for each take, the full one once for each scene | `shots.md` |
| 6 of 72 filmed clips had a hidden cut from wide to close where a camera move was ordered, and nobody saw it for days | Every clip is measured first with `clip_check.py`, then watched once for each kind of fault | `shots.md` |
| 246 short shots for a 13-minute film felt like a list, and every short clip was paid up to the next length | Joined neighbours into moving takes led by a person: 165 pieces, about 145 filmed | `picture.md`, step 8 |
| The lead looked down in three shots of one scene, and two extras had one face | Lay all faces of a scene side by side before showing it, extras too | step 8 |
| A film projected on a wall can't be drawn well in one go | Order the wall with blank light and the film still apart, and multiply one into the other by script. Heads and pipes stay in front | `matching.md` |
| A "charming" flaw, one missing panel in a cinema screen, was read as a mistake | A flaw needs a use later in the story. If nobody in the script notices it, leave it out of the script and the picture | steps 4 and 6 |
| Props were first going to be drawn one by one | Group them by owner, four to seven on one table, in the light of their scene, with the locked cast picture as reference for anything a person already carries. Twelve tables covered a whole short film | step 7 |
| Letters made by the picture model go wrong | Ask for the paper, dial, wall or poster **blank**, then set the words with a script, multiplied into the paper so that folds and grain stay. States (crossed out, needle moved, repainted) then cost nothing and match exactly | step 7, all signs and papers |
| The mare was drawn as a stallion | Animals have a sex. Check belly and udder at full size, write down which leg has the white sock, and check it again in the opposite view | step 7, animals |
| An edit fixed one thing and took away the saddle girth | After each edit, lay old and new side by side. Take only the corrected patch from the new one | every edit |
| The user said "we have to meet the checklist criteria", and he was right: nine lines were a no and six had not been judged, but the pictures had gone out | A list with an open line is not finished. Close it, or say in the same message exactly what is open and when it will be closed | every step |
| Two lines were marked yes and were wrong: a stable had double doors outside and one door inside, a window sat near the street outside and near the back inside | Compare inside and outside with both pictures open at full size, one door and one window at a time. Count the steps from the corner | step 6 |
| Every room had only one side, so nobody could say what was behind the camera | Make the opposite view of each place before the props. It finds more mistakes than any list: swapped chairs, a door on the wrong end, sun through a north wall | step 6 |
| Opposite views came back mirrored, with a door that belonged behind the camera, or with all the cars parked the wrong way round | Say what is left, right, near and far in *that* view. For things in rows, say which side of each one faces us. When edits don't turn them, crop the part that is right and ask for a new picture from a lower camera | step 6 |
| Hard sun came in through a door that faces north, and three edits didn't remove it | Two edits, then do it by hand: `relight.py` brings the patch down to the shade next to it | `relight.py` |
| References had been looked at but not written down, so the list could not be marked | Write down each photograph when you look at it: title, year, photographer, link | `casting.md` |
| The user asked why one character had fangs | When one actor plays several parts, write on the sheet who he is in each picture | step 5 |

## Earlier in December 2026: two short trailers

| What happened | Now | Where |
|---|---|---|
| Looked like a slideshow, slow cuts, clips slowed to fill time | Real speed, 24 frames, cut on the action | step 10 |
| Dirt, scratches and shake hid the faces | Look comes from the lens; movement of a third of a pixel | `picture.md` |
| Jokes all had the same shape | The table of signs, and jokes from people who mean it | `writing.md` |
| Lead's face changed between shots | Same portrait file as reference, then measure | `picture.md` |
