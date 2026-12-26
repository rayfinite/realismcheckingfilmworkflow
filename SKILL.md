---
name: realismcheckingfilmworkflow
description: "Makes an AI film step by step, with an approval at every gate and a realism check of 742 points by film department: logline, story, treatment, screenplay, cast and looks, locations, props, storyboard, filming, edit. Use whenever the user wants to make, plan, write, storyboard, cast, block, film, fix or recut a short film, trailer, fake or period film with Google Flow, Veo, Kling or fal.ai, even if they name only one step. Use it too when they say faces drift, a character looks like a real actor, props or costumes look wrong for the year, a face looks generated, eyes look dead, clothes look fake or change, hands or fingers are wrong, feet slide, acting is weak, a line is badly spoken, a dance or fight needs choreography, hair or make-up doesn't match, skin or places look too perfect, weather has no effect, jokes sound like AI or the cut feels slow, or when they ask what a crew member would check."
---

# Realism-checking film workflow

Take a film from one sentence to a finished cut. Each step makes one thing, gets it reviewed, and stops until the user approves it. A change to a sentence is free, a change to a picture is cheap, and a change to filmed shots costs real credits. So every problem should be caught at the earliest step that could show it.

## The ten steps

| # | Step | What the user gets | It passes when |
|---|---|---|---|
| 1 | Loglines | 3 to 5 options, one sentence each, with your pick | The user picks one |
| 2 | Story | One page, with the ending, and three sample pictures | Every "why would they do that?" has an answer, and we know who to root for |
| 3 | Treatment | Scene by scene, plus the first continuity sheet | Every scene changes something |
| 4 | Screenplay | Script as PDF and .md, with real length | Outside review, then the user's read |
| 5 | Cast and looks | Real references, then portraits and clothes; 2 or 3 choices for each lead | The user chose the lead; every face has a logged lookalike check |
| 6 | Locations | An empty master picture per place, other angles made from it, and a floor plan | It looks like the real place that year; buildings and light agree between angles |
| 7 | Props | Pictures of every prop the story depends on | Each has an owner, a place, a state per scene and the right year |
| 8 | Storyboard | One picture for every shot, in order, with the credit cost | It matches the script line by line; no continuity error |
| 9 | Filming | Test shots first, then the rest | Every clip checked and logged |
| 10 | Edit | Rough cut, then the finished film | Watched end to end with sound |

Cast, locations and props come before the storyboard because the board is drawn *with* those approved pictures. Drawing it first means drawing it twice. If the user prefers another order, follow theirs and say once what it costs.

Start at the step the user is on. Someone with a finished script starts at 5; someone with one bad clip needs step 9 only. Read `references/steps.md` for the step you are doing. It has what to make, the checks and the known traps.

## How each step runs

1. **Look back.** Read the project file (below) and everything already approved.
2. **Make it.** One version you would stand behind. Offer options only at loglines, casting and titles, where choosing is the work.
3. **Check it yourself** against the step's list and the continuity sheet, and fix what you find. Then make the department checklist for this step, `python3 scripts/checklist.py sheet --step B --out check.md`, look at the work at full size, and mark every line. `checklist.py read check.md` must find no "no" and nothing unmarked before the user sees the work. Show the result with the work, in one line: how many yes, and what is still wrong. **No sheet, no picture.** A face match or a skin measurement isn't the checklist: a user once had to ask "I don't see the skill applied to the image?", and he was right.
4. **Get an outside review** for steps 1 to 4, and for the storyboard if it is long. See `references/reviews.md`.
5. **Show the user** the thing itself, then in a few lines: your view, what the reviewer said, what you changed and what it costs next. Ask one clear question.
6. **Wait for a yes.** "Looks good" on a storyboard is not a yes to spending: filming needs its own yes, with a number of credits in it.
7. **Write it down** in the project file, with the reason.

If the user says "keep going" or is away, do the next free step and stop at the first one that spends credits, publishes something or can't be undone.

## Project file

Keep one folder per film, with `project.md` made from `assets/project-template.md`. It holds the approved logline, decisions and reasons, the continuity sheet, approved pictures, the shot log and the credit ledger. A long film outlives any one chat, and this file is what stops the next one from guessing. If the user keeps notes elsewhere (Notion, Drive), save decisions there too. Never save passwords, keys or payment details anywhere.

If the user rejects something, find the *earliest* step that is wrong and go back there. "I don't care about anyone" is a story problem, not a casting problem.

When the user drops a story, mark it dropped and keep it out of the new one, characters included. What they taught you about taste carries over; the plot does not.

## What makes it feel human

These come from real rounds of "it still feels like AI". `references/writing.md` has the detail and examples.

- **Logic of its own world.** Everything on screen needs a reason a person in that world would accept. A producer after quick money doesn't build a factory set; he rents a closed one for a day. Give each expensive thing a cheap reason, or cut it.
- **Real history underneath.** For a period film, find out what was being made, by whom and for how much *before* inventing. Keep facts and invention in separate columns.
- **Comedy from people who mean it.** Nobody in the scene knows it is funny. A setup followed by a three-word punchline, again and again, is the clearest sign of a machine.
- **The picture carries it.** If a line explains what we can see, cut the line.
- **An ending about the people**, not about success.
- **Every noticeable object pays off.** Set-up and pay-off table; one use is decoration.
- **Weather that people feel.** Place, weather, atmosphere and feeling are decided for each scene, and they change what people do (`references/world.md`).
- **Imperfection.** Things half work, for ordinary reasons, and nobody remarks on it.
- **Someone to root for**, for a reason you can say in one sentence.

## What makes the picture hold up

`references/picture.md` has the detail.

- **Everything in the frame tells the story**: set, clothes, props, sound, the people behind. If it doesn't, it goes.
- **The user's own memory is the first reference.** Ask small physical questions about places and people like these before drawing (`references/world.md`).
- **Real references before prompts, and a period check after**: zoom in and question every object and garment (`references/casting.md`). The picture model is chosen by a side-by-side test.
- **Real beside new.** Faces are laid next to real photographs at the same size and measured (`references/realism.md`). Less detail, one real light, never an edit of an edit.
- **Eyes carry the message.** Each close-up has one thought that can be read from the eyes alone. Eyes, ears and the signs of how somebody sleeps, eats, drinks and worries are in `references/eyes.md`.
- **Not too perfect.** Uneven skin, sweat, dust, mended clothes, crooked roofs, and no two cars alike. The film stays clean; the world doesn't.
- **Faces and hands first.** Every face readable, every expression in motion and different from the last, every hand doing something specific.
- **Same person, same clothes, same place, same things.** Lock one approved picture of each and draw every shot from those, never from the last shot. Then lay the parts side by side (`scripts/match_sheet.py`) and measure the face (`scripts/face_check.py`). `references/matching.md`.
- **Clothes come from dated photographs**, are listed piece by piece, and have as many buttonholes as buttons (`references/costumes.md`).
- **Everybody wants something from somebody.** Give people a verb, a task and a moment that changes it, never a feeling word (`references/acting.md`).
- **Bodies have weight.** Feet that stand don't slide, the eyes go first, a hand slows down before it lands. Plan weight, order, speed and what settles for every moving shot (`references/movement.md`).
- **One camera move per shot**, at real speed. "Slow", "calm" and "gentle" give slow motion. A good move can go from wide to middle to close in one take and replace three shots (`references/picture.md`, "Moving takes").
- **Pace.** Cut on the action. Mix close cut-ins of hands and objects with extra-wide shots, and hold the wide ones about three seconds.
- **Period look by lens, not by dirt.** Clean image, old glass, natural light, no shake unless the user wants it: `scripts/vintage_look.py --jitter 0`. Test one still before treating a whole film.

## Rules that protect the user

- **Credits.** Agree a ceiling for the film and quote each batch before running it: shots, credits, what remains. Log what was really spent. Free or cheap stills come before any video. Never use another project's budget or buy more.
- **Blocked prompts.** If a tool refuses a shot, stop that shot and tell the user. Don't reword it to slip past the filter, don't send it again and don't switch tools to dodge it. Change the *idea* with them, or leave it out.
- **Real people.** Nobody in the film should look or sound like a real person who hasn't agreed. Don't put actor or director names in prompts; describe the look instead. Check every new face with a reverse image search before the user sees it (`references/casting.md`), and recast before filming, because by then it is in every shot.
- **Borrowed worlds.** Being inspired by a film is fine. Using its title, characters, footage, music or poster is not, in the film or in its description.
- **Voices.** Suggest a real human voice for anything with a lot of narration or comedy. Clone a voice only with that person's agreement.
- **Publishing.** Upload, schedule or edit a post only when asked. Before a realistic AI film goes up, check the platform's current AI-label rule and tell the user what it asks for.
- **Accounts.** The user signs in. Never type a password or solve a sign-in check for them.
- **Be straight about quality.** Say which shots are weak before they find them. If a review score is only noise, say so.

## Tools in this skill

```
python3 scripts/checklist.py sheet --step C --level 1 --out cast-check.md    # steps S C L P B F E X, levels 1 to 3
python3 scripts/checklist.py read cast-check.md    # what failed, what nobody marked
python3 scripts/script_tools.py check film.fountain    # real length, repeated joke shapes, stock phrases
python3 scripts/script_tools.py pdf film.fountain film.pdf --title "TITLE" --by "NAME"
python3 scripts/sun.py --lat 37 --date 08-23 --left north 7:00 13:40    # where the sun stands and shadows fall, per scene
python3 scripts/relight.py room.jpg out.jpg --area "0.2,0.8 0.8,0.8 1,1 0,1" --colour 120,90,62    # sun that can't be there, back to shade
python3 scripts/lookalike_crops.py cast/*.png --out crops    # faces cut for a reverse image search
python3 scripts/realism_check.py measure --real archive/*.jpg --new cast/*.webp    # too carved, too smooth, flat light
python3 scripts/realism_check.py eyes cast/*.webp --out eyes.jpg    # also: ears, sheet, soften
python3 scripts/eye_meter.py clips/*.mp4    # blinks, glances, frozen eyes
python3 scripts/emotion_read.py stills/*.webp    # second opinion on what the face says (5 GB download)
python3 scripts/scan_faces.py --base archive --out faces.csv --sheet best.jpg photos=folder    # large real faces in an archive
python3 scripts/face_check.py --ref portrait.jpg clips/*.mp4 --sheet faces.jpg
python3 scripts/clip_check.py take.mp4 --ref portrait.jpg --seconds 8 --move in --sheet take.jpg --log takes.csv    # hidden cuts, repeated frames, flicker, camera path, shake, face from start to end
python3 scripts/match_sheet.py master.png shots/*.png --out match.jpg    # head, chest, waist and feet side by side
python3 scripts/hand_sheet.py take.mp4 hands.jpg    # every hand, large, in order: count the fingers
python3 scripts/speech_check.py take.mp4 --says "the line" --lips lips.jpg    # words, speed, tune, mouth over the sound
python3 scripts/motion_sheet.py clip.mp4 sheet.jpg    # the body as a strip, and a trace of the feet
python3 scripts/vintage_look.py cut.mp4 test.jpg --at 12 --scope 0.4    # before and after
python3 scripts/vintage_look.py cut.mp4 final.mp4 --scope 0.4
```

They need Python with `opencv-python-headless`, `numpy` and `reportlab`, plus `ffmpeg`. The eye, hand, matching and movement tools also need `mediapipe`, the speech tool `openai-whisper`. Run any of them with `-h`.

## Which file to read

| When | Read |
|---|---|
| Doing any step | `references/steps.md`, that step only |
| Before showing the user *anything* | `scripts/checklist.py`: a sheet for that step, every line marked. All of it to read: `references/checklist.md` |
| Starting a film, or wondering why a line is on the list | `references/directors-notes.md` |
| Treatment, script, places, costumes, any picture outdoors | `references/world.md` |
| Writing or fixing story, dialogue, jokes | `references/writing.md` |
| Getting a second opinion | `references/reviews.md` |
| Period research and period check, picture model, casting, lookalikes, editing pictures | `references/casting.md` |
| Storyboard, filming, look, edit | `references/picture.md` |
| Starting a film, or finishing one | `references/lessons.md`: read it first, add to it at the end |
| The user asks to automate or train the checks, or wants their own model for faces | `references/training.md` |
| A face looks generated, or before locking any face | `references/realism.md` |
| Choosing or testing another model for faces, eyes or expressions | `references/models.md` |
| Eyes, ears, close-ups, tiredness, hunger, age, drink | `references/eyes.md` |
| Writing or judging acting, dialogue, blocking, a dance or fight, hands and feet | `references/acting.md` |
| Looking for a missing department, or reviewing a whole scene as the crew | `references/crew.md` |
| Filming, or judging any clip | `references/shots.md`, and `assets/take-card.md` before each order |
| Costumes, or clothes that look fake | `references/costumes.md` |
| Any shot in which somebody moves, or a clip that feels wrong | `references/movement.md` |
| Pictures that don't match, or things that change inside a clip | `references/matching.md` |
| Working in Google Flow | `references/google-flow.md` |
| Planning a tricky scene, naming what is wrong with a clip, sound plan | `borrowed/README.md`, which points to one section of a good outside guide |

If a dedicated screenplay skill is installed, use it for pages and format, and keep these gates around it. Load only what the step needs: the borrowed guides are long.
