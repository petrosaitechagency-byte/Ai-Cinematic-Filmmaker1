# Nollywood Script Format

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

Nollywood productions use a **scene-numbered screenplay** that sits close to international format but
carries extra production information per scene, because many productions shoot fast, on location, with
lean crews. The renderer (`scripts/render_script.py --format nollywood`) produces this layout from
`script.json`.

## Document Order

1. **Title page:** title, "Written by", production company (default *Petros AI-Tech Agency*), draft
   date, contact.
2. **Logline, genre, languages, runtime/parts, rating.**
3. **Synopsis:** one or two paragraphs, plus a part-by-part outline for multi-part films.
4. **Cast of characters:** NAME — age, role, one-line essence (and relation to others).
5. **Scenes**, each with:
   - `SCENE 12`
   - `INT./EXT. LOCATION — TIME` (DAY, NIGHT, MORNING, EVENING, LATER, CONTINUOUS)
   - *In scene:* characters present
   - *Costume:* who wears what (continuity), *Props:*, *Mood:*
   - Action in present tense, short paragraphs
   - Dialogue: **NAME:** *(parenthetical)* *[language]* line, then `> English: translation`
   - Transitions (CUT TO:, SMASH TO BLACK.)
6. **THE END** / **TO BE CONTINUED IN PART 2**.

## Example

```
SCENE 7
INT. CHIEF OKAFOR'S PARLOUR, ENUGU — NIGHT
In scene: CHIEF OKAFOR, UJU, MAMA NGOZI
Costume: Chief — isiagu with red cap; Uju — blue lace buba; Mama Ngozi — george wrapper
Props: kolanut bowl, the land document

The kolanut bowl sits untouched. UJU (25) kneels before her father. MAMA NGOZI (55) stands
at the doorway, arms folded.

CHIEF OKAFOR: (not looking at her) [Igbo] Onye gwara gị ka ị bata n'ụlọ m?
  > English: Who told you to enter my house?

UJU: (head bowed) Papa, biko... hear me first.
  > English: Papa, please... hear me first.

MAMA NGOZI: [Pidgin] Hear wetin? Na today she remember say she get papa?
  > English: Hear what? Is it today she remembers she has a father?
```

## Writing Rules for Nollywood

- **Open on conflict or spectacle**, such as a wedding interrupted, a slap, an accusation in public, or
  a car pulling into a village compound. Then reveal the world.
- **Status first:** who kneels, who sits on the high chair, who is served first. Write it into the action.
- **Let confrontations run.** Big scenes are the genre's pleasure. Build them in waves: accusation →
  denial → evidence → outburst → silence → a twist line.
- **Language is character.** Pidgin for street truth and comedy; a native language for intimacy, anger
  and proverbs; formal English for business and church. Translate every non-English line.
- **Proverbs:** at most one or two per scene, placed at a turning point.
- **Faith and tradition:** prayers, church, the village shrine and elders' councils are real forces in
  the story. Write them with respect.
- **Comic relief:** a house-help, driver, gateman or market woman can puncture tension. Never mock a
  group.
- **Part endings:** end every part on a revelation, threat, collapse or arrival.

## Hausa (Kannywood) and Yoruba Notes

- **Kannywood:** modest dress codes, Hausa dialogue, songs and dance numbers common; family and romance
  themes. Respect Islamic cultural norms on screen.
- **Yoruba films:** rich oral tradition (oriki, praise poetry), proverbs, Ifa or epic settings; dialogue
  fully in Yoruba with English subtitles is normal.
