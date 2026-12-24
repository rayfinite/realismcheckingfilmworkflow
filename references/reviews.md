# Outside reviews

You wrote it, so you are the worst judge of it. Use another strong model (Gemini, or whichever the user names) for steps 1 to 4.

## Asking
- A new chat for every review, one script in each. Old chats remember earlier scores and go easy.
- Give a file (.md is safest), not a long paste.
- Use the same prompt and the same scale every time, or the numbers mean nothing.
- Don't say which option you prefer, who wrote it or that it was fixed.

Prompt that worked:

> You are a hard-to-please script editor. Read the attached script. Score 1 to 10, where 5 is average and 8 is ready to film: story, logic inside its own world, comedy, characters, ending. Then list the five weakest moments. Quote each line and say why it fails. List anything that contradicts something else: time, clothes, props, who knows what. Say which lines sound written by AI. Don't praise. Don't rewrite.

For loglines: ask it to rank them, to name the weakest assumption in each, and to say which is most practical to make with AI video.

## Reading the answer
- Scores move by about one point between identical runs. A rise from 7 to 8 is not proof. The *notes* are the value.
- A note that comes back in two separate chats is real. Fix it.
- A note that appears once: check it against the script. Reviewers invent scenes and misread jokes.
- Reviewers like tidy, uplifting endings and explained motives. Often the film is better without them.
- Stop after two or three rounds, or when new notes contradict old ones.

- A good score doesn't mean a viewer will care. One story went through three reviews and the first real viewer still had nobody to root for. Ask the reviewer directly: "Who do we root for, and why, in one sentence? What is confusing on a first read? Which existing film is this too close to?"

Tell the user the scores, the notes that mattered, and which you rejected and why. The user decides, not the reviewer.

## Working in the Gemini website
- Attach the file, send, and wait for the *whole* answer before touching the page. Reloading early loses it.
- If the strongest model keeps giving an error, use the next one and tell the user which model it was.
- If it answers with an error or an odd refusal, start one new chat. If that also fails, say so.
- Before sending, check that the file is the *latest* version. An old draft reviewed twice wastes a round.
