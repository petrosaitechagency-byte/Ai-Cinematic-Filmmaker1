# Bollywood (Hindi Film) Script Format

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

Hindi film scripts are usually written as an **English-language screenplay** with **dialogue in
romanised Hindi (Hinglish) and/or Devanagari**. Screenplay, dialogue and lyrics are often separate
credits. `scripts/render_script.py --format bollywood` renders scene numbers, multilingual dialogue,
song picturisation blocks and the **INTERVAL**.

## Document Order

1. Title page (title, story, screenplay, dialogue, lyrics credits, production banner)
2. Logline, genre, languages, certification target (U, U/A 7+/13+/16+, A)
3. Synopsis and **song chart** (song number, situation, type, placement)
4. Cast of characters
5. Scenes: `SC. 14 | INT. RATHORE HAVELI, COURTYARD — NIGHT`
   - action in English
   - **NAME:** *(parenthetical)* romanised Hindi line
     - Devanagari line (optional)
     - *English: translation*
6. Song blocks: **♪ SONG n: "Title"**, with situation, mood, picturisation, locations and costume
   changes, choreography, lyric hook lines (original) with translations
7. `— INTERVAL —` at the midpoint twist
8. Climax, resolution, end credits song (optional)

## Example

```
SC. 14 | INT. RATHORE HAVELI, COURTYARD — NIGHT

Marigold garlands hang ready for the wedding. MEERA (28) stands by the fountain.

MEERA: (not turning) Maa, main shaadi nahi karungi.
  माँ, मैं शादी नहीं करूँगी।
  English: Mother, I won't marry.

♪ SONG 3: "Baarish Ki Boondon Mein"
  Situation: Meera runs into the first monsoon rain; memories of Kabir intercut.
  Picturisation: courtyard in rain / Howrah Bridge flashbacks / mehendi washing away.
```

## Writing Rules for Bollywood

- **Emotion at full volume:** build to big moments with music swells, slow motion and reaction shots.
- **Family is the battlefield:** honour, sacrifice, approval and the joint family. Give every elder a
  stake.
- **Every song earns its place:** each is a story beat (falling in love, separation, celebration,
  defiance), not a pause.
- **The interval twist** flips the second half: a revelation, death, betrayal, identity reveal, or
  marriage fixed to the wrong person.
- **Punch dialogues:** one or two quotable lines per major scene, rhythmic and short.
- **Hero and heroine entries:** design them; they are anticipated moments.
- **Festivals and weddings** are spectacle, plot devices and costume showcases (mehendi, haldi,
  sangeet, baraat, pheras, Holi, Diwali, Navratri).
- **Language:** urban stories in Hinglish; period, rural or poetic stories in purer Hindi or Urdu; add
  regional flavour (Punjabi, Rajasthani, Bhojpuri, Marathi) with translations.
- **Lyrics:** write original lyrics only. Never reuse existing film songs.
