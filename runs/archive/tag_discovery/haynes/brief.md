# Brief: code scientists with Haynes's types (pilot)

Roslynn Haynes, *From Faust to Strangelove: Representations of the Scientist in Western Literature* (1994), describes recurring types of fictional scientist. The curator wants to know whether they describe the scientists in our genetics films and TV, and whether two coders apply them consistently. This is a pilot: code each character given, and say where no type fits.

## The types (a character can have several, or none)

| Code | Type | What marks it |
|---|---|---|
| `alchemist` | Alchemist | Obsessed or maniacal; driven towards an arcane, quasi-mystical intellectual goal (to create life, conquer death, perfect the species) that justifies anything. The Faust and Frankenstein lineage. |
| `stupid_virtuoso` | Stupid virtuoso | Absent-minded, eccentric, out of touch with the real and social world; usually comic and not very threatening. |
| `romantic` | Unfeeling (Romantic) scientist | Has renounced human relationships or emotions to pursue science: cold, detached, sacrifices family, love or empathy to the work. Haynes traces this stereotype to the Romantics. |
| `heroic_adventurer` | Heroic adventurer | Active, brave scientist-hero who explores, fights or rescues; science as adventure. |
| `helpless` | Helpless scientist | Has lost control of their creation or of how it is used (by the military, a company, the creation itself) and cannot stop the consequences. |
| `idealist` | Idealist | Uses science to solve the world's or humanity's problems: curing disease, ending hunger, saving the species; may be naive or may succeed. |

Use `not_scientist` (alone) when the character is not a scientist, doctor or technician at all (a businessman who funds the work, a police officer who orders a DNA test, a coach); Haynes's types describe scientists.

Use `none` (alone) when the character is a scientist but fits no type, and then describe them in `other` in 3 to 8 words (for example "coerced captive technician", "corporate employee following orders", "scientist-parent experimenting on own child"). Use `other` also when a type fits but something important is missing.

The types describe what kind of scientist the character is, not whether the story sides with them: an alchemist can be tragic, an idealist can cause the disaster. Code what the story shows, not the character's later fate in sequels.

## Material

Your input lists characters with the title, the character's name, and the project's existing note on them. Read the title's dossier `data/dossiers/<id>.md` for the character (raw sources in `data/sources/<id>/` if needed). Do not browse the web; do not use your memory of the work.

## Output

`claude.json` in your folder: an object mapping each input `key` to `{"types": [...], "other": "...", "why": "<one sentence>"}`. `other` is "" when not needed.
