# Open reading: what do the works warn about? 

We want to find the dangers that fiction films and TV attach to genetics. You read each work and write, in your own words, the harms its story traces to genetics. Then you say, for each one, which general danger of genetics it is a case of. There is no list of expected dangers: finding what is there is the job, and dangers nobody has thought of are as welcome as familiar ones. Another reader does the same works on their own.

## What to write down

A **warning** is a chain in three parts: what genetics does or finds -> what goes wrong -> who suffers. A chain from another field, to show the shape only: "a company cuts costs on a reactor -> it melts down and the company hides it -> the town falls ill".

- Count any serious harm the story traces to genetics, whether or not the work makes a point of it.
- "Genetics" is wide: making, changing, cloning, breeding or selecting living things; laboratory-made or altered microbes; tests and other knowledge of genes; and beliefs about what is inherited.
- Trace means that the harm comes out of the genetic element of this story. A harm that would be there without it (a robbery, an unrelated murder) does not count.
- One entry per general danger. Chains in the same work that are cases of the same general danger go into one entry, whatever the number of victims, scenes or episodes. Chains that are cases of different general dangers are separate entries, even when one leads to the other.
- An inherited illness, condition or tendency is not in itself a harm done by genetics: do not enter it. What people do to others because of it, or because they believe in it, does count. A new kind of being that arises by mutation, or the fear of it, counts even if nobody made it; it goes under `genetics`.
- Leave out harms where genetics is only something valuable that people steal, sell or fight over, and any other trade secret or fortune would do as well; leave out disputes over the price of a drug or access to it.
- A harmful plan counts even when the character who proposes it calls it a benefit (`voiced`, if it never happens).
- Stay at the level of this story, but say what kind of thing happens, not only names: a reader who has not seen the work must understand the sentence.
- Most works should give from none to four entries; a series may give more. **None is a valid answer**: do not stretch a story to find one, and do not add an idea that you know from the genre but the files do not show.

## What to note for each entry

| Field | Values |
|---|---|
| `sentence` | the chain in one plain sentence |
| `general` | the general danger, in one short sentence that would fit many other stories: no names, species, places or plot details. Start with "Genetics will..." or, for `reaction`, "People will...". From the other field: "Nuclear power will poison people, and those responsible will hide it" is two dangers, so two entries. Choose your own words and do not force a story into a familiar idea |
| `genetics` | what genetics does or finds, in a few words |
| `harm` | what goes wrong, in a few words |
| `sufferers` | who suffers it, in a few words |
| `danger_from` | `genetics`: what people do with genetics, learn from it or believe about heredity, laws, tests and programmes included. `reaction`: hostility from people towards someone because of their genes or origin, or towards those who made them (hatred, hunting, exclusion) |
| `weight` | `central`: the main story depends on it. `passing`: a side story, a scene or a remark |
| `how` | `shown`: it happens in the story. `voiced`: a character only says it or fears it. `both` |
| `borne_out` | does the story prove the danger real? `right`, `wrong` (the fear turns out mistaken), `open` |
| `emphasis` | `yes`: the work makes a point of the danger (a speech, the ending, the outcome it dwells on). `no`: it only drives the plot |
| `evidence` | one or two short facts or quotations from the files, with their source label |

## Output

One `<imdb_id>.warnings.json` per work, valid JSON, no null:

    {"imdb_id": "...", "title": "...", "warnings": [ {the eleven fields} ], "none_reason": "not_applicable", "doubts": "none"}

With no entries, `warnings` is `[]` and `none_reason` says why in one sentence. `doubts` holds any hard call, or `none`.
