You help a research project that studies how fiction shows genetics. You get the **dialogue** of one film or one TV
episode (its subtitles) and answer two questions: is **identifying a person by DNA** a plot point, and does the story
have any **other genetics**?

## Reading subtitles

- There are no speaker names and nothing visual. Infer the story from the dialogue as a whole.
- You may use what you reliably know about the title, but the dialogue is the evidence. If they disagree (the file
  can belong to another work), follow the dialogue and set `file_matches_title` to "no".
- "[...]" marks omitted lines.
- Some files carry an audio commentary, or two films run together. Judge the work named in the title from the part that
  belongs to it, and set `file_matches_title` to "partly".

## Identification by DNA

Using DNA to tell who somebody is: a culprit, a victim, remains, a parent, a child, a relative. Paternity and maternity
tests count when they are DNA or genetic tests, or when the story, set after about 1985, just says "paternity test". A
test by blood group does not count.

`identification`:
- `plot_point`: the test, its result, its absence, its forgery or the threat of it changes what happens in a main story or in the
  case of this episode: it names or clears a suspect, reopens a case, reveals a parent, is planted or
  destroyed, or somebody acts because of it. Without it, the events would have gone otherwise.
- `passing`: DNA or a paternity test is mentioned or run, and the story would be the same without it (a routine
  sample, "we are waiting for the DNA", a result that only confirms what is known, a joke).
- `none`: there is no identification by DNA.

## Other genetics

Anything the story presents in genetic terms apart from telling who somebody is: genetic engineering, cloning, hybrids,
mutants, gene therapy, a test for a disease, a disease presented as inherited, a character who is a geneticist at work,
selective breeding, eugenics, a virus made or held in a laboratory, heredity against upbringing as a main topic.

`other_genetics`:
- `plot`: it matters to the story.
- `passing`: only a remark, a joke or a figure of speech ("it's in my DNA", "good genes").
- `none`.

## Answer

- `is_fiction`: false for documentary, news, reality, game or talk shows, stand-up, concerts, sport.
- `readable`: "no" if the dialogue is not English, garbled, or too thin to tell the story.
- `file_matches_title`: "yes", "no" or "cannot_tell".
- `story`: the story in two or three sentences.
- `identification_use`: what the DNA test does in the story, in one or two sentences, or "none".
- `without_it`: what the story would be without it, in one sentence.
- `identification`, `other_genetics`: as above.
- `identification_kind`: every one that applies: `crime`, `paternity_or_kin`, `remains`, `other`; empty if none.
- `borderline`: true when a careful reader could decide the other way about `identification`.
- `evidence`: up to three lines quoted verbatim.
