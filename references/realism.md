# Making a face look photographed

Contents: Why faces look generated · The method · Words that work · Measuring · Traps · Sources

"Almost good, but something still makes him look generated" was the filmmaker's verdict on a face that had passed every check in this skill. The reason only became clear when it was laid beside real photographs at the same size. Do that first.

## Why faces look generated
Compared with 1940s colour slides of working people, same face height:

| | Real slides | Rejected face | After this method |
|---|---|---|---|
| Fine skin detail (`realism_check.py`) | 0.7 to 1.9 | 3.0 to 4.4 | 0.4 to 2.5, most under 1.9 |
| Wrinkles | A few, where the face folds | Tiny ones all over, like leather | A few |
| Light | One source, one side really dark | Even, both sides readable | One source |
| Hair | One mass with a rough edge | Drawn strand by strand | One mass |
| Eyes in sun | Narrowed, often shaded | Wide open | Narrowed |

- **Asking for texture makes it worse.** "Visible pores, veins, deep lines" gives carved skin. A camera three metres away doesn't see pores.
- **Every edit sharpens.** 3.5 became 4.1, then 4.4. An edited picture is never the source for the next one.
- **Too average.** Generated faces are prettier and easier to forget than real ones. Keep what is odd about a face.
- **Too good.** Perfect framing, everybody lit, every object in focus.

## The method
1. **Collect 5 to 10 real photographs** of people of that age, work and time, as large scans from a public archive. The Library of Congress colour slides of 1939 to 1944 are free to use. They are the yardstick, not a face to copy.
2. **Make one soft reference** from the approved portrait: `realism_check.py soften portrait.webp --out reference.jpg`. This keeps the bones and throws away the generated texture.
3. **Make the eye and ear close-ups** (`eyes.md`). A soft reference also blurs eyes and ears, so without them the model invents both. Soften the eye close-up a little as well (`--width 1600 --blur 1`), or its sharpness comes back into the skin.
4. **Draw every picture new** from those two references. Never edit an edit. When something is wrong, change the words and draw again.
5. **Write a photograph, not a face**: who took it, with what, where, what just happened. The person is doing or thinking something and isn't posing.
6. **One real light** with a direction, and real shade on the other side. Soft, even light is the hardest, because it comes back smeared or orange. Do it last.
7. **Measure and look**: `measure` beside the real photographs, `sheet`, `eyes` and `ears` at full size, then `face_check.py`, then the lookalike search on the head alone.
8. Show the user the new faces **next to the real ones**. That comparison convinces, or shows what is left.

Accept about one picture in two. Each redraw costs cents, and a wrong master costs the film.

## Words that work
| Instead of | Write |
|---|---|
| ultra realistic, 8K, hyper detailed, cinematic | a colour slide taken by a travelling photographer around 1960 |
| visible pores, weathered, deep wrinkles | plain skin at this distance, with only the folds that belong to him, no fine wrinkles |
| detailed hair | hair as one mass |
| beautiful light | late sun from the left, the other side in real shade |
| warm tones | quiet neutral colours, not orange |
| sharp focus | slightly soft old lens at a wide aperture, slight film grain |
| sad, worried | what he looks at, what he has just heard, what the lids do |

## Measuring
`python3 scripts/realism_check.py measure --real archive/*.tif --new cast/*.webp`

Use your own real photographs, because lenses, film and age change the numbers. A beard, rain or grain raises the detail; blur lowers it. If a picture only passes after blurring or heavy grain, the picture is wrong: draw it again. Grain goes on last and lightly, more in the shadows than in the highlights.

## What the meter can't see

A user looked at three faces that had passed and asked why the skin was so smooth and fake. He was right, and the meter had said they were fine. We then measured detail in five sizes, with and without film grain, plus shine, beard shadow and colour spread, on 30 real men and our own faces. No number told them apart: a real man in soft light scores as low as a waxy one. So the meter only finds faces that are too carved. Smoothness has to be seen:

- Put the face beside three real ones of the same age, cut to the same size. Look at the cheeks, forehead and jaw first.
- Real faces have several colours at once: red nose and ears, a paler forehead, brown spots, grey where the beard grows. A single peach tone from ear to ear is the sign.
- Real light leaves shadows with edges. Even light over the whole face looks like powder.

What fixed it: hard sun from one side, every colour of the face named with its place, beard shadow, a closer frame so the face has more pixels, and the old face given to the model as a **black and white cut without hair**. The model then takes the bones and has to find new skin and hair colours.

## Traps
- "Pale-brown spots" came out *lighter* than the skin. Say darker or lighter **than what**.
- A list of eight signs of tiredness gave an eye infection; three clear brown spots gave a leopard. Name **one or two** signs, softly, and say what he is *not*: "healthy, only worn out".
- **Marks that must stay** (age spots, a mole, a scar) don't come from words. Paint them once, faintly, on the two reference pictures, like a make-up chart, and write "keep the skin marks exactly as they are, no more, no larger, no darker". Tested: after three failed tries with words, the painted marks came back in the right place and size at the first try.
- "Pink rims" and "red" turn into blood. Write "dull, not red".
- "A pale rectangle in both eyes" gave a hard white tick. Write "soft-edged patch".
- A very wide-eyed prompt gives madness. "Only a little more open than usual, the upper lids still touch the irises."
- **The pale band where a hat sat** is true to life, but it comes out as a hard stripe that looks like a mistake. Leave it out unless the user wants it, and write "the forehead has the same even colour as the face, no tan line". Saying nothing isn't enough once the mark is on a reference.
- "One small bump on the ear" gave a wart. Leave rare details out.
- A night picture on film stock looks like a film still, and the lookalike search answers with actors. Test faces in daylight.

This is about looking right to an audience. It isn't for hiding that a film was made with AI: keep the labels, and say so when the platform asks.

## Sources
- Cloudinary, *How to make AI images look real*: brief it like a photographer, light that exists, small faults that fit the scene.
- Kamali and others, Northwestern University, 2024 (arXiv 2406.08651): signs people notice, such as waxy skin, too perfect, too cinematic, a face lit differently from the place.
- Corvi and others, 2023 (arXiv 2304.06408): generated pictures differ from real ones in fine detail.
- Own measurements on seven public-domain slides and some forty generated pictures of one face, December 2026.
