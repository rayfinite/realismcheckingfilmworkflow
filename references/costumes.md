# Clothes that look worn, and stay the same

Contents: What gives fake clothes away · What real working clothes show · The locked outfit, step by step · Wording · Wear with a cause · Checks · Sources

Write down what each person wears, then **draw it once, get it approved and copy it for ever**. Without a master the model invents a new waistcoat in every picture, and the audience feels it before they can say why.

## What gives fake clothes away
Look at the clothes alone, at full size, with the face covered.

| Fault | What a real one does |
|---|---|
| Buttonholes without buttons, or buttons without holes | As many holes as buttons, on opposite edges, at the same heights. In men's clothes made for the West the buttons are usually on the wearer's right |
| One material for everything: cloth like suede or thick paper | Each cloth has a weave and a weight. Cotton creases sharply, wool hangs and rounds, corduroy has ribs that go pale on the folds |
| Everything the same brown | Clothes were bought years apart. Each piece has its own colour and its own age |
| Rips, holes and fringes everywhere | Rare. People mended. Most wear is cloth gone thin, pale, soft or shiny |
| Dirt painted on in streaks | A slow change of tone over a whole area |
| "Peasant" clothes: laced fronts, collarless smocks, rope belts | What the photographs show, which is usually plainer |
| Stripes that wander or change width | Straight along the cloth, broken only at seams and folds |
| Left and right collars, pockets or lapels of different kinds | The same pattern both sides, worn differently |
| Both collar points curled the same way | One out, one tucked in |
| Straps, belts and chains that start or end nowhere | Follow each one with a finger from end to end |

## What real working clothes show
Find **at least three dated photographs** of people with the same work, place and decade, and make a list from them before writing a prompt. Costume dramas and other AI pictures don't count.

An example, from press photographs of the Spanish countryside in 1960 and 1965 and American farm photographs of 1939 to 1944:
- ordinary shirts that button all the way, soft collars, a chest pocket, sleeves rolled
- old suit jackets as work jackets, a handkerchief in the breast pocket
- wide trousers worn high, pleated, turned up at the hem, a belt that is too long with the end hanging
- medium-brimmed felt hats, straw hats, caps and berets, each dented in its own way
- low leather shoes or canvas shoes with rope soles
- few waistcoats, and hardly a collarless shirt anywhere
- a safety pin where a button was; the shirt darkest where the hands wipe
This was right for those people. Do the same for yours.

## The locked outfit, step by step
1. **List** each piece: cloth, colour, how it closes, how old, what is wrong with it, what is in the pockets. Include one thing that doesn't match, such as an odd button. It makes the outfit easy to check.
2. **Draw a wardrobe photograph**: full length, standing square, arms hanging, plain wall, daylight. No action and no mood. Use the approved face as a reference.
3. **Zoom in** on collar, closing, belt, pockets, hems and shoes. Correct *one or two* things, by asking for "the same photograph again, everything identical, change only...".
4. **Measure the sharpness, and soften before locking.** Every correction draws the cloth and skin a little crisper: in one case 1.8, 2.3, 2.7, where real photographs end at 2.0 (`realism_check.py measure`). Blur the last version slightly and make *that* the master.
5. **Get it approved** and lock it. Cut a second picture out of it, from head to hips and enlarged.
6. **From then on every picture uses, in this order:** the full outfit, its close-up, the approved face, the eyes, the place. Say which picture is for what: "pictures 1 and 2 are the wardrobe record: copy every garment exactly, piece by piece".
7. **Face references should show no other clothes.** Cut them at the neck, or old shirts creep back in.
8. A changed state (wet, torn, sleeves down, the jacket off) is a new master made from the first, with the same check.
9. **Lay the parts side by side:** `python3 scripts/match_sheet.py master.png shots/*.png --out match.jpg`. Go along each row and count.

## Wording
Name the garment, the cloth, how it closes and what use has done to it. Say what isn't there.

> greyish cream cotton shirt with a soft unstarched collar, small flat white buttons down the front and one brown odd one; open charcoal wool waistcoat with a faint chalk stripe, five black buttons on one edge and matching buttonholes on the other. The cloth has a visible weave and hangs with weight. Faded on the shoulders, darker under the arms. No tears, no smears, no loose threads.

- "Frayed", "worn", "ragged" and "dirty" are taken literally and overdone. Say *where* and *how little*, or leave them out.
- Say "limp" or "washed many times" for age.
- **Sweat**: "the same cloth, only darker and greyer, like cloth dipped in clean water, not brown and not a stain". "Sweat patch" alone gives coffee stains. Under the arms and inside the collar; leave the front dry.
- **Trousers before jeans**: "straight pockets in the side seams, no curved front pockets, no rivets". Otherwise working trousers get jeans pockets.
- Give a costume that belongs to the story (the bandit's hat) as an exception: "all other clothes are the same as in pictures 1 and 2".
- Hidden things come back as inventions. If the belt is behind the hat, say that nothing sticks out from behind it.

## Wear with a cause
Costume workshops age clothes from the inside of the life outwards:
- **rubbing**: collar fold, cuffs, elbows, knees, seat, pocket edges, buttonholes, the outside of folds
- **sun**: shoulders, top of the hat, upper side of the sleeves
- **sweat and skin**: inside the collar, hat band, under the arms, a soft edge and a dried line
- **hands**: pocket mouths, the front of the thighs, the hat where the fingers take it
- **ground**: shoes, hems, one knee
- **weight**: pockets that sag from what is always in them
Ask of every mark: what did this, and when? Two people never wear out the same clothes in the same way.

## Show the model real cloth
Words such as "baggy" and "worn" gave neat trousers with an ironed crease. A cut-out from a real photograph gave real ones. Cut out the garment alone, without the face, put two or three side by side, and say which one to copy and how that cloth behaves. Then name the wear and its cause: pale thighs, a darn on the knee he kneels on, dust from the ground up.
The first picture may still have a pressed crease and clean turn-ups. Ask for those two in one correction, then measure that the face hasn't moved.

## What the outfit says from ten steps away
Broad grey-blue stripes on a thin man in front of a ruined wall were meant as pyjamas and looked like a camp uniform. Before a costume is shown, squint at it and say the first thing it reminds you of. If that isn't the scene, change the cloth, not the description.
Then ask whether the pattern can say something about this person. A small print, a badge or a colour that touches what they fear or want is worth more than a neutral cloth, as long as nobody on screen remarks on it.
A garment that opens in the story needs a real way in and out: follow the opening from edge to edge, collar included.

## Checks
Departments COS and BRK in the checklist, CON for matching. Fill them in while looking at the zoomed-in clothes, and note the number of buttons.

## Sources
- Netherlands National Archives, Anefo collection, press photographs of Spain 1960 and 1965 (public domain or CC0): nationaalarchief.nl
- Library of Congress, FSA/OWI colour photographs 1939 to 1944: loc.gov/collections/fsa-owi-color-photographs
  Search it without a browser: `https://www.loc.gov/collections/fsa-owi-color-photographs/?q=court+day&fo=json&c=40`. Each result has an `image_url`. In that address, change `service` to `master` and the ending `v.jpg` to `u.tif` for the full scan, about 5,000 pixels wide.
  Words that find whole people standing about in ordinary clothes: court day, auction, commodities, fair. Portraits stop at the chest and don't show how trousers hang.
- A guide to spotting generated pictures, with clothing details and atypical garments: arXiv 2406.08651. A taxonomy of such faults: arXiv 2502.11989
- Left and right that don't agree, impossible seams, cloth unlike any known fabric: arXiv 2610.23144
- Where costumes are worn first: *Costume Craftwork on a Budget*, chapter 24; notes by costume makers at alleycatscratch.com
