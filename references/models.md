# Models and studies for real faces and living eyes

Searched on Hugging Face, GitHub and in papers, December 2026. Models and licences change every month: check the licence page again before using one, and never go by the headline. "Open" on the page is not the same as "allowed in your film".

## In use here (free, tested)
| Tool | What for | Licence | What the test showed |
|---|---|---|---|
| MediaPipe Face Landmarker, in `scripts/eye_meter.py` | Lids, blinks, glances, both eyes agreeing, in clips and stills | Apache 2.0 | Read the direction of planned glances correctly. In two public-domain films of 1949 and 1953 the blinks it found on clear faces were real when checked frame by frame, about 0.2 second long. Blurred, shaded or squinting faces gave false ones, so those are skipped or flagged |
| Empathic-Insight-Face (LAION), in `scripts/emotion_read.py` | Second opinion: what does the face say? | CC BY 4.0, offered for research | On six planned moments it agreed with four, half agreed with one (sad, but no shame) and read one meant as puzzled as angry. It can hardly tell tired from rested |

Four out of six is why it is a second opinion. A person who hasn't read the script is still the real test.

## Worth a side-by-side test
Quote the price and ask the user first.

| Model | What for | Licence | Notes |
|---|---|---|---|
| Z-Image-Turbo or Qwen-Image with a realism add-on (LoRA) | Another picture model for skin | Apache 2.0 for both bases and the two most used add-ons | Add-ons are tuned to add pores: measure with `realism_check.py`, or you get leather |
| Wan 2.2, with FantasyPortrait for expressions | Moving faces, open model | Apache 2.0 | Needs a large GPU |
| Gaze-LLE | Finds *what* in the picture somebody looks at | MIT | For scenes with several people: do they look at each other? |
| RealGen and its detector models | Research on rewarding a model for looking real | Apache 2.0 on the model page | Its aim is to get past detectors. Ours is to look right to people, so use it for ideas |

## Not for a published film, or not without asking
| Model | Why |
|---|---|
| MiniMax H3 and its face add-ons (Realism People, Facial Realism CloseUp) | The best match on paper for close-ups in video. But the community licence **excludes the United States, the European Union, the United Kingdom and South Korea**, also for showing the results. A hosting service may have its own agreement: get that in writing first |
| PixelSmile (turns one expression up or down in steps) | The repository says Apache 2.0, but its paper says it is meant for noncommercial academic research, and it learned from about 60,000 pictures made with Nano Banana Pro and scored by Gemini. Read the paper, not only the licence badge. Ask the authors before using it in a published film, and don't build on it |
| LivePortrait | The code is MIT, but the face detector it ships with is for non-commercial research. Only with another detector |
| MagicFace | Apache on the label, but built on the same research-only detector family. Check first |
| OpenFace 2 and 3 | Noncommercial research only |
| PersonaLive | Apache file, but the page says academic research only |
| FLUX.1 dev skin add-ons | Non-commercial base licence |
| LTX-2 | Allowed for companies under 10 million dollars a year; its output may not train other models |

## What the studies add
- **Miller and others, 2023** (Psychological Science): people called a face human more often when it seemed *alive in the eyes*, and less often when the skin was smooth, which had the strongest effect. Generated faces were more average, more attractive and less memorable than real ones. So cast an odd, memorable face, and spend the effort on the eyes. (Older generator, white faces only.)
- **PortraitGen, 2026** (arXiv 2606.26930): oily skin and body faults are the main signs its judge looks for.
- **TIDE, 2026** (arXiv 2612.06998) and **PAMELA, 2026** (arXiv 2604.07427): models trained to please the average taste drift to smooth, oversaturated pictures. That is where the "AI look" comes from, and why asking for "beautiful" makes it worse.
- **fal's notes on its people add-on**: slow footage was retimed to natural speed before training, and training at high resolution mattered more than a bigger model. Useful for `training.md`.
- **EmoNet-Face, 2025** (arXiv 2505.20033): even experts hardly agree on quiet states such as interest or contemplation, and agree best on tiredness and pain. Quiet feelings need the story around them: the shot before and what he looks at.
- **Li and others, 2018** (arXiv 1806.02877): early face fakes were caught because they didn't blink.

## Gaps
How to train a small add-on of your own: `training.md`, second half.

No open model was found that is made for eyes or ears alone, for dark circles and hunger, or for ageing one invented person over a story. A few skin classifiers exist (one lists dark circles and puffy eyes, and reports 57% accuracy). These still need the life card, painted marks on the reference picture and a person's eye.
