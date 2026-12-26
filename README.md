# realismcheckingfilmworkflow

A skill for Claude that takes an AI-made film from one sentence to a finished cut, checks it against real life, and stops for your approval at every step. The realism check has 742 points, sorted by the departments of a real film crew.

It used to be called `ai-film-workflow`.

**Logline → story → treatment → screenplay → cast and looks → locations → props → storyboard → filming → edit**

It was written after making real AI trailers and hearing "it still feels like AI" more than once. So it spends its effort on what went wrong:

- jokes that all have the same shape
- things on screen that nobody in that world would pay for
- faces that change from shot to shot
- clothes, props and clocks that don't match
- costumes that change in every picture, and buttonholes without buttons
- people who look right and move wrong
- hidden cuts inside a clip where the camera should have moved
- slow cuts, and vintage looks buried in dirt
- video credits spent before the story was right
- heroes nobody roots for, and leads who look like a famous actor
- costumes and props from the wrong year
- weather nobody feels, skin like wax, streets like postcards
- objects the camera shows and the story forgets

## Install

- **Claude app:** download this repository as a ZIP and add it where you manage your skills, if your plan allows it.
- **Claude Code:** `git clone https://github.com/rayfinite/realismcheckingfilmworkflow ~/.claude/skills/realismcheckingfilmworkflow`

Then ask for something like "I want to make a three-minute fake 1960s spy trailer".

## What's inside

| Folder | What it holds |
|---|---|
| `SKILL.md` | The ten steps, how approvals work, and the rules on credits, real people and blocked prompts |
| `references/` | Details for each step, writing, the world layer (place, weather, atmosphere, feeling), casting and lookalikes, making faces look photographed, eyes, ears and the signs of how a person lives, face models and studies with their licences, outside reviews, picture, Google Flow, costumes, human movement, matching from picture to picture and frame to frame, a checklist of 742 points (847 at the highest level) in 48 film departments, a table of the whole film crew and who checks what, acting, blocking, hands, feet and spoken lines, how to measure and judge every filmed clip, the 64 director's notes behind it, and what real films taught us |
| `assets/` | Project file, continuity sheet and take card to fill in |
| `scripts/` | Checklist sheets per step, script checker and PDF maker, face crops for a lookalike search, face check, side-by-side sheets for clothes, movement strips with a trace of the feet, a clip meter that finds hidden cuts, repeated frames, flicker, shake and drifting faces, every hand cut out large for counting, spoken lines compared with the script, clean vintage lens look, where the sun stands, sunlight back to shade |
| `borrowed/` | Guides from three other projects, unchanged, with their licences |

The scripts need Python with `opencv-python-headless`, `numpy` and `reportlab`, plus `ffmpeg`. The face, eye, hand, movement and speech tools download public models the first time. Use both face tools on a film's own invented characters, not to identify real people.

## Credits

The files in `borrowed/` belong to their authors and are under the MIT licence:

- [DirectorSKILL](https://github.com/wuwangzhang1216/DirectorSKILL) by wangzhang-wu
- [flow-film-director](https://github.com/HassenChaaben/flow-film-director) by Hassen Ben Chaaben
- [vision_art_creator](https://github.com/ilkaydemiralay/vision_art_creator) by İlkay Demiralay

Not connected with Google, Anthropic or any film studio.
