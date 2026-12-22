# enrich-b28-c1 feedback

Title: tt29899148, Jurassic World: Chaos Theory (series, 4 seasons, 39 episodes).

## What was done
- Series file: `works/dossiers/tt29899148.enrichment.md`.
- 39 episode dossiers: `works/dossiers/episodes/<id>.md`, one per episode, all under the premise rule (cloned dinosaurs on screen throughout).
  - Written by four forks (one per season). I checked them for sections, labels and quotes, spot-checking quotes against the saved pages.
- Pages fetched:
  - 8 series pages in `works/sources/tt29899148/` (enrich_1–8).
  - About 2–5 pages per episode in `works/sources/<episode_id>/`: the fandom episode page, the fan transcript, and recaps or reviews (DMTalkies, Ready Steady Cut, Sci-Fi Bulletin) where the transcript page was empty.
- Minutes: about 35 of active work for the whole series. The forks hit the 5-hour usage limit midway and were resumed after the reset; the wall-clock time is longer.

## What in the brief was unclear or did not fit
- **The premise rule gives 39 dossiers here, but only 18 episodes sit in the three genetic arcs, and fewer than half of those show a genetic act or claim.** The other 21 are "setting only": dinosaurs on screen, no genetic scene. The rule says "clones … on screen through the series", and de-extinct dinosaurs fit that literally. But in this series the cloning is mostly backstory, close to the Cordon case ("the genetics is only the backstory of the premise"). Under the Cordon rule the dossiers would be the genetic episodes plus the first and last episode of each arc. I followed the clone wording; see the question below.
- **There are no subtitles; fan transcripts stand in.** None of the 39 episodes is in the OPUS corpus. Jurassic Park Wiki "/Transcript" pages give speaker-labelled dialogue for 14 episodes, and the dossiers quote them as `[enrich_2]` with a dialogue-check line. The brief does not say whether a fan transcript counts as "dialogue"; I treated it as a fetched page that is checked against the episode like a subtitle file.
- **Shell limits slowed fetching.** The permission rules refuse shell variables, loops, braces and helper scripts. Each page has to be saved with `echo URL > file && uv run code/webget.py URL 2>/dev/null >> file`. A `--out FILE` option on webget.py, writing the URL on the first line, would make saving one command.
- **Two stub files stay in the series folder.** The Samuelson and Munnerlyn wiki pages, `enrich_5.txt` and `enrich_6.txt`, are empty stubs. A rename to remove them was blocked, so they stay, listed as "not used".

## Titles whose sources were too thin
- **Pages with no dialogue at all:** the key genetic episodes S2E9, S2E10 (Dr. Sarr), S3E3, S3E6 and S4E3 (Dr. Wu). Their genetics lines are fan-wiki paraphrases. Subtitles or transcripts for these would settle the wording of Sarr's and Wu's statements.
- **Season 3 finale:** S3E10's episode page is a stub; its plot comes from character pages.

## Questions for the curator
- **Do the 21 "setting only" episodes belong?** They are kept only because cloned dinosaurs are on screen:
  - S1E1–S1E10: the Nublar Six are hunted by the Handler's Atrociraptors and uncover corrupt DPW officers smuggling dinosaurs. No genetic scene; only a joke about Dr. Wu cloning the Nublar Six (S1E2).
  - S2E2–S2E7: marooned in Senegal on a rice farm that keeps dinosaurs as livestock; Brooklynn goes undercover with the Broker in Dubai; river travel. No genetic scene.
  - S3E5, S3E8, S3E10: the Malta black market, chases, and Santos's arrest. No genetic scene.
  - S4E5 "Give & Take" and S4E7 "How Strong We Are": dinosaur attacks and fires at Biosyn. No genetic content at all.

  If the curator reads Chaos Theory as a "genetics in the backstory" series (the Cordon rule), these dossiers would drop, except S1E1, the first and last episodes of each arc, and S4E9.
- **Atrociraptor origin:** the sources disagree (bred by Biosyn vs. genetically modified in Santos's lab). Noted under Uncertainties; no decision needed now.
