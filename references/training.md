# Training a model for the checks

Read this when the user asks whether the checks can be automated or trained.

**Split the checks first.** Only one of them needs training.

| Check | Best tool | Train? |
|---|---|---|
| Same person | `face_check.py`, which uses a model already trained on faces | No |
| Looks like someone famous | Reverse image search | No. The answer is on the web, and it changes |
| Right year, right place | A strong picture-reading model with real reference photos and looked-up facts beside it | No. A model trained on one film knows that film's year and place, not the next one's |
| Layout between angles, story contradictions | The same model, given the floor plan and the script | No |
| "Would this user reject it?" | A small model trained on the user's own verdicts | Yes, once there are enough |

**What small training runs have shown.** Simple, narrow labels work: [319 photos of scratches, dents and cracks](https://ghost.oxen.ai/how-a-1-qwen3-vl-fine-tune-beat-gemini-3/) took a small model from 54% to 89%, for about a dollar. Judging whether an edited picture stayed true to its source is much closer to our problem, and [there up to 110 examples](https://arxiv.org/pdf/2610.38611) left accuracy at about 52 to 55%, close to a coin toss.

**Check what may be trained on, before collecting anything.** This is where a plan usually breaks.
- Pictures from hosted closed models often can't be used. Read the terms of the model's maker *and* of the service that runs it, on the day. In December 2026, for example, [fal's terms](https://fal.ai/terms) barred training AI models on outputs of third-party models.
- Labels or descriptions written by a closed AI, this assistant included, usually can't be used either. Only the user's own verdicts are safely theirs.
- So make a separate training set: pictures from an open model whose licence allows it, from several different film worlds, each judged by the user. The finished model may still *check* pictures from any model.

**So, in this order:**
1. Fill in the Checks table in `project.md` on every film. It shows which faults keep coming back, so you know what the training set must contain. It isn't the training set.
2. Run the checks with a ready-made model and measure it: how many of the user's faults does it find, and how many false alarms?
3. At a few hundred pictures judged by the user, from more than one film world (a working estimate, not a rule), train a small open model on them. Hold back a fifth, and one whole world, for the test.
4. Use it only if it beats step 2 on the held-back pictures. Otherwise keep collecting.

**Training the picture model instead** is another job: see "Our own add-on for real faces" below.

If the user already has a training machine, join the end of its queue. Never pause another project's run. Quote the cost and wait for a yes before any training run.

# Our own add-on for real faces

Read this when the user wants their own model for skin, eyes and faces.

**Say first what it is.** Nobody trains a picture model from nothing for one film. You train an *add-on* (a LoRA), a small file that pulls an existing open model toward real photographs. It needs dozens of photographs, not millions. It does not hold one character's face from shot to shot, so the approved portraits still do that. It is worth it when the approved picture model keeps failing the realism check, or for casting new faces. Go on with the film meanwhile.

## What published recipes have in common (studied December 2026)
| Add-on | Material | Settings |
|---|---|---|
| fal, Realism People, on MiniMax H3 (video) | 176 live-action clips chosen by hand, slow motion put back to natural speed, one frame rate, captions with a fixed structure | Rank 32, 1,500 steps, high resolution. The winner of 16 runs, compared as with and without, same seed, judged by people |
| Facial Realism CloseUp, on MiniMax H3 (video) | Not described | Rank 16, 2,000 steps, rate 1e-4 |
| FLUX.3 klein skin add-on | 78 pairs of pictures, 1024 x 1024 | Rank 64, best at 5,000 to 5,600 steps |
| Z-Image-Turbo realism | A hand-picked part of an openly licensed photo set | Not described |
| AI Toolkit's own example for Qwen-Image | Your own | Rank 16, rate 1e-4, 2,000 steps (it calls 500 to 4,000 a good range), 512 to 1024 pixels mixed |

- **Choosing the material by hand** is in every good one. A hundred right photographs beat thousands of average ones.
- **Resolution mattered more than size of the add-on or more steps** in fal's tests. Skin lives in the fine detail, so the face must be large *in the original scan*.
- **People judged pairs**, same words and same seed, add-on off and on. No score replaced that.
- You may study a published method from a model you aren't allowed to use. You may not train on its pictures.

## 1. Material
- Public-domain or CC0 photographs, with the source written down for each file. Not film stills, not stock, not pictures from any AI.
- `scripts/scan_faces.py` finds the large faces in an archive folder and lays them side by side. In 1,610 colour photographs of working people (US Library of Congress, 1939 to 1944) it found 626 with a face and 220 large enough, about 540 pixels or more in the original scan. 85 were left after a first look by eye. So expect about 1 usable photo in 20.
- Leave out children, famous people, closed eyes, dark glasses, faded colour, burnt-out flash, and more than two pictures of one person. Press archives are mostly famous people.
- Look for a spread: ages, skin tones, men and women, sun, shade and lamp, front and side, laughing, tired, thinking. What is missing in the set will be missing in the pictures.
- Public domain covers the photograph, not the person in it. The add-on must never give back a real person's face: step 4 tests for that.
- Look again at the *finished* crops, not only at the faces. In our first set, two wide pictures had children beside the chosen man, some faces turned out tiny or blurred, and many scans still had the black film edge, which the model would learn to draw. Cut at least 6% off every side. 85 picks became 66.
- Hold back about ten photographs for the test.
- **Captions name everything you do *not* want it to learn.** If every man wears a cap, helmet or uniform and the caption doesn't say so, every new picture gets one. Name the hat, clothes, place, light, film stock and decade. Leave the skin and the living eyes unnamed, or behind one made-up trigger word. Write them by hand or with an open model whose licence allows it, such as Qwen3-VL-2B, which runs without a graphics card, about 9 seconds a photo. Then read every one beside its picture: ours called a hand drill a hairdryer and a woman a man.

## 2. Base
Pick one whose licence allows training, commercial use and your country, and check it on the day. In December 2026: Z-Image, Qwen-Image-2512 and, for video, Wan 2.2, all Apache 2.0. With Z-Image, train on the full model, not on Turbo, and test with the full model's own settings first.

## 3. First run
Rank 32, rate 1e-4, 2,000 steps, mixed sizes up to 1024 or more, a saved copy every 250 steps. A graphics card with 24 GB is enough. Crop so the face is large, but keep about a third of the photographs wide, or it only learns close-ups. Change one thing per run. A hosted trainer without settings for resolution and rank can only tell you that the material and the test work. See the first trial below: it did not improve skin. Quote the price and wait for the user's yes, with a number.

## 4. The test, written down before training
Draw the "off" pictures first: they show which prompts are badly worded ("bare head" gave bald men and bare shoulders). Fix those before training, then change nothing. Twenty prompts from the real film, up to three seeds, add-on off and at strengths 0.6, 0.8 and 1.0. It passes only if all of these hold:
1. The user, not told which is which, prefers "on" in at least 15 of 20 pairs. Mix in a few of the photographs held back.
2. `realism_check.py measure` puts it inside the range of the real photographs. More pores is not more real.
3. `face_check.py` against every training photograph: no new face is the same person as any of them.
4. No uniforms, caps or 1940s colour where the prompt didn't ask for them.
5. Eyes: `realism_check.py eyes`, then the EYE lines of the checklist.

If it fails, change the photographs before the settings. If two rounds fail, stop and stay with the approved model.

## First trial, December 2026: too strong
66 photographs, 1,800 steps on a hosted trainer for Z-Image Turbo (it chose rank 16, no setting for resolution), about 4.55 dollars with 57 test pictures.
- **Full strength:** waxy, painted-looking skin, people ten to twenty years younger, dark circles gone, plainer modern clothes, heavy contrast. **Half strength:** a little more film colour, skin about the same. The assistant called the trial failed; **the user liked half strength**. So show him the pictures at several strengths before giving a verdict, because his eye decides, not ours.
- It learned the easy thing, the colour and hard light of old slide film, and not the skin.
- **`realism_check.py measure` passed the waxy pictures.** It counts fine detail, and a painted face has plenty. Look at every picture at full size before believing the number.
- No caps or uniforms appeared where nobody asked, so the captions did their job. No real person was copied: the one high face match also came up *without* the add-on, on a downward side view.
- If it is tried again: the full model instead of Turbo, rank 32, 1024 pixels or more, less uniform light in the set, and a saved copy every 250 steps to catch the point where it turns waxy. The film stays with the approved picture model meanwhile, and the photographs are good references for casting.

## Moving faces
Same steps on a video model, later. Collect close shots of 3 to 5 seconds from public-domain films at natural speed and one frame rate, with a blink or a change of look in each (`eye_meter.py` finds them). Check the licence of every film. It costs many times more than pictures, so do it only after the picture add-on has passed.
