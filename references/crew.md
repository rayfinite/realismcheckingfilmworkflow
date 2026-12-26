# The crew, and who checks what

Every main job on a big film, and where its checks are in the list. Use it in two ways: to see that nobody is missing, and to look at one picture or clip as one person at a time. The eye that looks for everything finds little; the eye of a barber finds the haircut.

```
python3 scripts/checklist.py sheet --step F --dept ACT,HND,FOO,VOI --out acting.md
```

## Writing and directing

| Job | Departments |
|---|---|
| Director | Directing `DIR`, Performance `ACT`, Choreography and blocking `CHO` |
| Screenwriter, script editor | Script `SCR` |
| Storyboard, concept and previsualisation artists | Storyboard and planning pictures `STB` |
| Casting director, crowd casting | Casting `CAS` |
| Acting coach | Performance `ACT` |
| Dialect and voice coach | Voice and speech `VOI` |
| Intimacy coordinator, chaperone, set teacher | Care for performers `WEL` |
| Adviser, researcher | Research `RES` |

## Production office

| Job | Departments |
|---|---|
| Producer, executive producer, line producer | Production `PRD` |
| Unit production manager, coordinator, assistants, runners | Planning and running the day `SCH` |
| Production accountant | Production `PRD` |
| Post-production supervisor | Finishing and files `PST` |
| Legal, clearances | Release `REL` |
| Unit publicist, stills photographer, poster and trailer makers | Release `REL` |
| Catering, craft service, transport, set medic, security | no list: an AI film doesn't need them, and nothing in the picture depends on them |

## Running the set

| Job | Departments |
|---|---|
| First and second assistant director, crowd assistants | Planning and running the day `SCH`, Crowd and timing `ADB` |
| Script supervisor | Continuity `CON`, Filmed shots `SHT` |
| Location manager, scouts | Locations `LOC` |

## Camera

| Job | Departments |
|---|---|
| Director of photography | Camera `CAM`, Light `LIG` |
| Camera operator, Steadicam and drone operators | Camera `CAM`, Camera movement `GRI`, Filmed shots `SHT` |
| Focus puller, second assistant, loader | Camera `CAM`, Camera files `DAT` |
| Digital imaging technician | Camera files `DAT`, Colour and finish `COL` |
| Second-unit director and camera | Camera `CAM`, Stunts and safety `STU` |

## Grip and electric

| Job | Departments |
|---|---|
| Key grip, best boy, dolly and crane grips | Camera movement `GRI` |
| Gaffer, best boy, electricians, board operator | Light `LIG` |

## Art department

| Job | Departments |
|---|---|
| Production designer, art directors, set designers | Production design and building `DES` |
| Construction, carpenters, plasterers, scenic painters | Production design and building `DES` |
| Set decorator, buyer, leadman, dressers | Set decoration `DEC` |
| Props master, prop makers, food stylist | Props `PRO` |
| Graphic designer | Signs, letters and printed things `GRA` |
| Greens | Ground and plants `GRE` |
| Picture vehicles | Vehicles `VEH` |
| Animal wranglers | Animals `ANI` |
| Armourer | Weapons `ARM` |

## People's looks

| Job | Departments |
|---|---|
| Costume designer, supervisor, standby, cutters | Costume `COS` |
| Breakdown artist | Costume wear and dirt `BRK` |
| Hair designer, stylists, wig makers, barber | Hair `HAI` |
| Make-up designer, artists, special make-up effects | Skin and make-up `MUA`, Life on the face `LIF`, Eyes and ears `EYE` |

## Bodies in motion

| Job | Departments |
|---|---|
| Choreographer, movement director | Choreography and blocking `CHO`, Movement `MOV` |
| Stunt coordinator, fight arranger, doubles, riggers | Stunts and safety `STU`, Choreography and blocking `CHO` |
| Hand and foot doubles | Hands `HND`, Feet and ground `FOO` |
| Special effects supervisor | Physical effects `SPF`, Weather and atmosphere `WEA` |

## Sound on set

| Job | Departments |
|---|---|
| Production sound mixer, boom operator | Voice and speech `VOI`, Sound `SND` |

## Picture post

| Job | Departments |
|---|---|
| Editor, assistant editors | Editing `EDT`, Finishing and files `PST` |
| Visual effects supervisor, compositors, matte painters, animators | Computer faults `VFX`, Anatomy `BOD` |
| Colourist | Colour and finish `COL` |
| Title designer | Titles `TIT` |

## Sound post

| Job | Departments |
|---|---|
| Sound designer, sound editors, foley artists | Sound `SND`, Feet and ground `FOO` |
| Dialogue editor, dialogue replacement supervisor, voice cast | Voice and speech `VOI` |
| Re-recording mixer | Sound `SND` |
| Composer, orchestrator, players, music editor, music supervisor | Music `MUS` |

## Release

| Job | Departments |
|---|---|
| Distributor, delivery and quality control | Finishing and files `PST`, Release `REL` |
| Subtitlers, dubbing, audio description | Finishing and files `PST`, Voice and speech `VOI` |

## A review as the crew

For a whole scene, or a film before the final cut, go round the table. Each "person" gets one viewing and may say one sentence: the thing they would be ashamed of.

1. Director: do I believe it, is it clear, do I want to see it again?
2. Script supervisor: what doesn't match?
3. Actors and movement: who wants nothing? whose hands, whose feet?
4. Costume, hair, make-up: who has just come out of a shop?
5. Designer, props, locations: what has no past?
6. Camera, grip, light: where is the camera standing, and where does this light come from?
7. Visual effects: what shows the computer?
8. Sound and music, picture off: where are we, who is speaking, what is missing?
9. Editor: which second can go?
10. Producer: is it what was agreed, and what did it cost?

Write the ten sentences down, repair the three worst, and go round once more. The list of jobs was checked against [Wikipedia's film crew page](https://en.wikipedia.org/wiki/Film_crew) and [Backstage's guide](https://www.backstage.com/magazine/article/film-crew-hierarchy-guide-75132/); names differ between countries.
