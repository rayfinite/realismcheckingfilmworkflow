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

**So, in this order:**
1. Fill in the Checks table in `project.md` on every film. Keep the bad pictures; people usually delete them, and they are the valuable half.
2. Run the checks with a ready-made model and measure it: how many of the user's faults does it find, and how many false alarms?
3. At a few hundred labelled pictures from more than one film (a working estimate, not a rule), train a small model on them. Hold back a fifth, and one whole film, for the test.
4. Use it only if it beats step 2 on the held-back pictures. Otherwise keep collecting.

**Training the picture model instead** (a LoRA for a character, place or look) is another job. It helps when reference pictures stop holding a face or a place. It ties the film to a model that can be trained, so compare it with the approved one first. Train only on invented faces or on people who have agreed.

Quote the cost and wait for a yes before any training run.
