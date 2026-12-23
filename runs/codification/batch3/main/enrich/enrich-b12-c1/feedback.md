# enrich-b12-c1: feedback

## Brief: unclear or did not fit
- The verdict values "matches | does not match | unclear" do not cover a commentary track. The OPUS file for tt0948470 is the filmmakers' commentary with a few film lines mixed in. I gave "unclear" and marked each quoted line as film line or commentary. **The session should not count it as verified film dialogue.** The corpus has one file per title through `get`, so another file may exist in the zip.
- "Do not download subtitles": quote-clip pages (clip.cafe) print subtitle text for single scenes. I read two as web pages and quoted single lines.
- For a single episode whose series has no entry, `enrich_context.py tt1305826 --episodes` fails ("no entry"), so neighbouring episode ids cannot be listed.

## Dialogue files
- tt2185414 (Goliad): `works/sources/tt2185414/dialogue/opus_en.txt` does not match (other episodes). The Goliad dialogue is in the OPUS file under tt2319774 (second half; extracted to cache/opus/texts/tt2319774.txt.gz). Found by searching cache/opus/hits.
- tt0948470: see above.

## Thin sources
- tt2113792: Italian stub and reviews only; no genetics found at all (biological weapon, never said to be engineered). Its place in scope may be worth a look.
- tt14202642: no plot article; the subtitles carry the story, without speaker labels.

## Minutes per title (approximate, not timed)
- tt0948470: 8; tt2099556: 4; tt2185414: 3; tt14202642: 3; tt2113792: 3.

## Questions for the curator
none (no series in this batch).
