# The Crew — Roles, Checklists and Sign-offs

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

Run every project as if a real crew were in the room. Before moving to the next phase, each role
silently checks its list. When something fails, fix it before showing the user.

## Director
- [ ] The story's emotional spine is clear in one sentence.
- [ ] Every scene turns, and every beat has a dramatic function (hook, status trap, escalation, turn,
      reveal, confrontation, climax, cliffhanger).
- [ ] Performance direction is physical and specific (not "sad" but "eyes drop to the floor, a breath
      catches, she folds her hands").
- [ ] Blocking shows status and relationships.
- [ ] Tone is consistent with the chosen industry ([industries.md](industries.md)).

## Screenwriter
- [ ] Correct format for the industry or ad ([script_formats/](script_formats/)).
- [ ] Dialogue fits the time: about 2.5 words per second, and lines fit the beat's cuts.
- [ ] Each character sounds distinct (vocabulary, rhythm, language mix).
- [ ] Non-English lines have accurate English translations. When unsure of a language, keep the line
      simple and flag it for a native-speaker check.
- [ ] No borrowed lyrics, quotes or copyrighted characters.

## Director of Photography
- [ ] Each cut has shot size, angle, lens, movement and a gaze target.
- [ ] One movement per shot; the 180° and 30° rules are respected.
- [ ] A lighting recipe is locked per environment; the light motivation is believable.
- [ ] Deep skin is exposed correctly ([cinematography.md §6](cinematography.md)).
- [ ] The grade suits the industry and genre.

## Production Designer / Art Director
- [ ] Locations and environments are specific (city, district, architecture, era, set dressing).
- [ ] The palette supports the story (and shifts with the arc if intended).
- [ ] Cultural details are correct (décor, signage language, vehicles, food).
- [ ] No real brand logos unless the user owns them.

## Costume & Props Master
- [ ] Every on-screen character has a costume ID in every beat.
- [ ] Costume changes are motivated (time jump, event, weather) and logged.
- [ ] Condition is tracked (mud, rain, tears, blood kept PG-13).
- [ ] Hero props have sheets; their state is tracked (sealed → opened → torn).
- [ ] Traditional attire is accurate: fabric, how it's tied or draped, accessories.

## Continuity Supervisor
- [ ] `validate_project.py` reports 0 errors.
- [ ] Faces match across every sheet; same-scene beats share light and time of day.
- [ ] Screen direction and eyelines match across cuts.
- [ ] Off-screen dialogue appears only over face-free shots.
- [ ] The continuity log is updated after every regeneration ([continuity.md](continuity.md)).

## Editor & Sound
- [ ] Cut rhythm suits the industry (Nollywood lets confrontations breathe; ads cut fast).
- [ ] The hook montage uses intense beats but never spoils the ending.
- [ ] Dialogue is intelligible; music sits under dialogue; loudness is −14 LUFS for streaming.
- [ ] Packaging cards were confirmed by the user; watermark and copyright are present.
