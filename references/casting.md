# References, casting and the lookalike check

Contents: Look before you draw · Period check · Choosing the picture model · The lead · Faces that aren't generic · Lookalike check · Keeping the look while editing

## Look before you draw
For any film set in a real time or place, look at real pictures *before* the first prompt. Otherwise every costume is a costume shop.

1. **Photographs of the time**: archives, museums, local newspapers, family blogs, the work of photographers who were there. They show how clothes closed, how they were held up, what was worn out and what people did with their hands.
   **Beware of fake old photographs.** An ordinary image search now returns many AI pictures labelled "1965". Signs: no photographer, archive or date behind it, a social-media page as the source, rows of the same car, everyone neat and evenly lit. Use a picture as a reference only when it comes from an archive, museum, library, newspaper or known photographer, or from somebody's own album. A fake reference brings back exactly the look you are trying to lose.
2. **Stills from films of that kind** (IMDb, still libraries): colour, light, how close the camera is. Take the light. Never take a face, a costume or a composition.
3. **People's own accounts**: what they were paid, what they ate, what went wrong. The best jokes and props are in here, because nobody would invent them.

Write each find as fact, source, how we use it (`borrowed/vision-art-creator/historical-evidence-table.md`). In prompts name the garment and the material, never "period clothes": "off-white cotton shirt with a soft collar, buttoned down the front, wide wool trousers held by braces". Also name what must not appear: zips, belt loops, plastic bottles, digital watches, modern teeth.

Watch for two times in one picture. A 1969 crew filming 1870 needs a rule for who wears which year.

## Period check: every object, every picture
Research before drawing isn't enough. Image models quietly put today's version of a thing into an old scene, and it looks right at first glance. So check the finished picture too, before the user sees it.

1. **Zoom in.** Crop hands, chest, head, feet, tables and background, and look at each piece large. Most mistakes can't be seen at full size.
2. **List every object and garment**, also the ones the model added by itself.
3. For each, ask: did it exist that year? In that *shape*? Would *this* person own it, at their age and with their money? Look up the ones you aren't sure of.
4. Fill in the table. No row may stay "unsure" in a close-up.

| Object | In the picture | In that year | Source | Fix |
|---|---|---|---|---|

What models get wrong again and again:

| Thing | Drawn as | Check |
|---|---|---|
| Cowboy hats, 1870s | Curled brim, creased crown | Smooth round crown, flat brim |
| Work shirts, 1800s | Buttons all the way down | Pulled over the head, buttons at the neck only |
| Neckties | 1990s width and pattern | Width changes by the decade, and older people lag behind fashion |
| Film cameras, radios, phones | Modern body, rods, cables, screens | Name the maker and model, and describe its outline |
| Coats | Patch pockets and flaps from a uniform | Name the cut: frock coat, sack coat, shawl collar |
| Drums, bottles, bags | Steel drums, plastic, zips | Barrel, glass with a cork, buckles |
| Pins, buttons, clasps | Coloured plastic | Steel, bone, cloth-covered |
| Rich or church clothes on poor people | Lace, pearls | What they would wear on a Tuesday |

Fix them in one edit: "Keep the face, pose, place and light exactly. Correct only these things", then each object by name, shape and material, with what it is *not*. Afterwards run `face_check.py` to be sure the person is still the same.

Look for the prop that belongs to the job. Trades had their own tools and signs, and one of them often turns out to be the best prop in the story.

## Choosing the picture model
Models change every month, so don't trust an old favourite or a ranking.
- Take two pictures from your own film: the hardest face, and the busiest place.
- Send the *same* prompts to two or three models. Quote the price first, and stay under the limit the user gave.
- Lay them side by side with letters. Judge faces, hands, whether objects make sense, and period. Say which you would pick and what is still wrong with it.
- The user picks. Write down the model, the date and the price for each picture.

## The lead
A supporting part can be a wonderful odd face. A lead is somebody we want to look at for the whole film.
- **Show two or three different men or women. Never choose the lead for the user.** Same clothes, light, size and action in each, so only the person changes.
- Ask of each one: do I like them within three seconds? Can I read the eyes? Could this face be frightened, funny and proud? Does it fit how the story *ends*, not only how it begins?
- If the first idea is gaunt, blank or grotesque, it is a background face. Keep it for the background.
- **Draw five, check all, show three.** Put them through close-ups, the image search and the sheet first, and repair only the ones that survive. Say which ones were dropped and why.
- One sentence about the past gives a face faster than ten features: "he was a boy star once and has kept a boy's face into middle age".
- Run the lookalike check *before* showing them, or the user falls for a face you have to take away.

## Faces that aren't generic
"Weathered man, 50" gives the average of every film still, and that average often looks like a star. Give each person:
- **Bones**: head shape, distance between the eyes, nose, jaw, ears. Choose combinations nobody would cast for beauty.
- **One thing life did**: a burn, a missing tooth, a wedding ring that no longer comes off.
- **One thing they are doing about a problem right now**, with their hands.
- **One exact age.** Models draw people about ten years too young. Ask for the signs of age, not only the number.
- **Skin.** Between wax and leather. Ask for what the camera would see at that distance: uneven tan, one mole, stubble in patches, "only the folds that belong to him". Asking for pores and wrinkles gives carved skin (`realism.md`). Then weather on top (`world.md`).
- **A life card**: how this person sleeps, eats, drinks, works and worries, and which one or two signs of it we see (`eyes.md`).
- **Hair greys unevenly**: temples and chin first.
- **Exaggerated words give monsters.** "Sticking-out ears" came back pointed, like an elf's. Say "ordinary ears, a little large" and look at them.
- Everyday colour. Words like "sunburnt" or "red-faced" come out as paint. Say "light natural tan".
Avoid sets of features that belong to one famous role (that hat, that scarf and that tooth together).

## Lookalike check
For every new face, before the user sees it. And again on the finished storyboard, because a face can drift towards somebody known.

1. `python3 scripts/lookalike_crops.py cast/*.png --out crops`
2. Put each crop through a reverse image search, such as Google Images. It means uploading the picture there, so tell the user once. Cut from the hairline to the chin, without collar or background: with a white shirt in the picture, the search returned white shirts. Many different names mean a type; the same name again and again means a likeness. No face search on children. If the results are necks or jaws, cut again from the brow to just under the lip. If they are hats, glasses or cloth, the test hasn't happened yet: draw a bare face of the same person and search that. A repeated name counts when it comes up in about a third of the first dozen results.
3. Look at what the search says **and** at the photos under it.

| Result | Meaning | Do |
|---|---|---|
| Describes the face, or says there is no clear match | Pass | Log it |
| Names someone, and the photos show that person | Fail | Change the face |
| Names someone from the same kind of film or the same years | Fail, even if you can't see it | Change the face |
| The same name comes up twice | Fail | Change the head shape, not the hair |
| Names someone, but the photos are of different people | Weak | Try the `--tight` crop, then let the user decide |
| Describes a hat, a dress or a chin | It didn't read the face | Crop again with `--tight` |

The search is noisy. On one film it named somebody in 12 of 22 checks of invented faces, and seldom the same person twice. So a name is a warning and no name isn't proof. Always ask the user too: "does anybody here remind you of someone?"

**Search the head alone.** With a shirt or a background in the crop, the search looks at the shirt. If the overview talks about a collar, that check doesn't count: cut again from hair to chin.

**The genre makes the lookalike.** Stubble, wild hair, a gapped grin and a costume from the genre add up to the star of that genre, whatever the bones are. Cast people in their own everyday clothes, at home or at work, and write "no film look" in the prompt. Put them in costume afterwards. Results that are mostly documentary portraits of unknown people are the best sign.

**Editing a failed face keeps its marks.** A scar or a lock of hair carried over brings the same actor back. List what must go, not only what is new.

When a face fails, change the bones and the build. New hair or glasses give you the next actor along. The least ordinary faces passed most easily.

Don't do this with children: ask the user's eye instead. Never do it with a photo of a real private person.

## Recheck the whole cast after every batch
A good portrait doesn't protect the tenth picture. After each batch, before showing it:
1. **Row test.** Crop every appearance of one person at the same size and lay them in a row. Same bones, same *age*, same hair. Models make people younger at night and older in sun.
2. **Anatomy at full size:** ears (`eyes.md`: place, folds, narrow from the front), teeth, both eyes looking at one point with the same reflection, hairline, neck, number and length of fingers.
3. **Disguises.** A plain person dressed up as someone glamorous usually comes back as a different, prettier person. Keep the brows, nose, jaw and build; let the wig sit badly.
4. **Lookalikes again**, small parts too. A child who reminds the user of an actor is redrawn; don't search a child's face.
5. When the user finds one fault, look for the same fault on everyone else before answering.

## Keeping the look while editing
Editing a picture again and again changes it a little each time, and sharpens the skin every time until the face looks carved. **For faces, don't edit an edit**: draw again from the soft reference and the eye close-up (`realism.md`). For everything else:
- Colours grow stronger and skin gets redder. After about three edits go back to the master, or calm the colour at the end (`eq=saturation=0.8` in ffmpeg).
- A small change can swap the whole face. Check the face again after every edit, even one that only changed a hat.
- Say what stays before what changes: "Keep the picture, both people and the street. Change only…"
- For a scene with several people, give each approved portrait as a numbered reference and describe who is who. Then run `face_check.py`. Hidden or tiny faces come back as "not found", so check those with your eyes.
- The reference must be a clear front view. A cast picture where someone looks down makes a poor master.
