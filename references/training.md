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

**Training the picture model instead** (a LoRA for a character, place or look) is another job. It helps when reference pictures stop holding a face or a place. It ties the film to a model that can be trained, so compare it with the approved one first. Train only on invented faces or on people who have agreed.

If the user already has a training machine, join the end of its queue. Never pause another project's run. Quote the cost and wait for a yes before any training run.
