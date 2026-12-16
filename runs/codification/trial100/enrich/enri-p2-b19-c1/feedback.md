# enri-p2-b19-c1 feedback (Heroes, tt0813715)

## What was done
- Series file `works/dossiers/tt0813715.enrichment.md`, and 25 episode dossiers in `works/dossiers/episodes/`: S1E1, E2, E4, E8, E9, E10, E12, E13, E16, E18, E19, E21; S2E1, E2, E6, E10; S3E1, E4, E5, E6, E7, E9, E12, E13, E23.
- I judged the premise genetic (Chandra's "genetic marker", "the genetic mutation that causes these abnormalities"), so every episode is due a dossier. There are 78 episodes, so the 25 most central are written. The other 53 are listed in the series file as "no dossier yet", with notes on the genetic lines in six of them (S1E20, S2E7/9/11, S3E19, S3E22, S3E24, S4E9).
- 48 pages saved. Series: 4 Wikipedia season pages and 4 fandom pages, as `works/sources/tt0813715/enrich_1..8`. Episodes: Wikipedia episode articles and Heroes fandom pages, as `works/sources/<episode_id>/enrich_1..2`.
- I wrote the series file. The 25 episode dossiers were written by four forks of this agent, working in parallel on groups of 6 or 7 episodes. I spot-checked their quotes and labels.
- Time: about 35 minutes in all.

## Brief: what was unclear or did not fit
- **Premise series with more than 25 episodes.** The brief asks for "the 25 most central", but in Heroes the genetics is concentrated in three arcs: Chandra's list, the Shanti virus and the formula. Seasons 3b and 4 are close to genetics-as-setting. I chose by arc centrality and genetic dialogue density. A rule saying whether the other 53 should ever be written would help.
- **Scratchpad.** The session scratchpad (`/private/tmp/...`) is shared with other agents running at the same time. My first context file there was overwritten by another agent's output (Riverdale). Agents should be told to use only their own `scratch/` folder.
- **zsh word-splitting.** `uv run code/subtitle_corpus.py get $ids` with a space-separated variable passes one argument under zsh. The brief could say to pipe the ids through `xargs`.
- **Episode-article redirects.** Several Wikipedia episode articles redirect to the season page; `webget.py` gives no sign of this except the page title.

## Titles with thin sources
- The Heroes fandom wiki has stubs for S1E12 "Godsend", S2E6 "The Line", S2E10 "Truth & Consequences" and S3E9 "It's Coming". For S1E10, S1E13, S1E16, S1E18, S1E19 and S1E21, Wikipedia redirects to the season page. Those dossiers rest on one wiki page plus the dialogue.
- heroeswiki.com does not resolve.

## Dialogue files that do not match (for the session to apply)
| File | Verdict |
|---|---|
| `tt0861136` (S1E6) | another work: Toulon, General Carteaux |
| `tt0917146` (S1E14) | a copy of S1E13 "The Fix" |
| `tt0853636` (S1E5) | identical to the S4E4 file (Emma, Samuel) |
| `tt0928267` (S1E15) | identical to the S3E15 file (Danko, Rebel) |
| `tt1582860` (S4E18) | identical to the S4E17 file, with no finale scene |

Pairs with identical files that I did not resolve: S4E6/S4E7 and S4E14/S4E15.

The series-level `works/sources/tt0813715/dialogue/opus_en.txt` is the pilot (S1E1).

## Questions for the curator
- **S1E19 ".07%" (tt0969430).** It has a dossier but little genetics. Peter dies and Claire revives him, Mohinder joins the Company, and Linderman's ".07%" speech is about sacrificing part of the population, not about genes. Should it give way to S1E20 "Five Years Gone"? In that future, people with abilities are "hard coded in their DNA" and the President announces "a treatment ... to reverse the genetic code".
- **Volume Four "Fugitives" (S3E14–S3E25) and season 4 "Redemption" (S4E1–E18).** These are a government round-up and Samuel's carnival, with only scattered genetic lines: "Sometimes these things skip a generation" (S3E19), Sylar's "absorb people's DNA" (S3E24), Chandra's Coyote Sands reels (S4E9). Is genetics-as-setting enough to give these episodes dossiers in a later pass, or should they be marked as not needing one?
- **Unaired Premiere Episode (tt1179366).** It is a longer, unaired version of the pilot. Should it get its own dossier, or be pointed to S1E1?
