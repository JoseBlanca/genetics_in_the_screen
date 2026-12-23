# Topics of genetics in Google Books (Ngram)

- `words.csv`: the words that stand for each topic in each corpus (`en-US`: US English books; `en-fiction`:
  English fiction). Written by hand: a change here changes the chart.
- `shares.csv`: their yearly shares per million words, 1900-2022, no smoothing, any capitals. Written by
  `uv run code/collect_ngram.py`; do not edit.

Words left out on purpose: artificial insemination (mostly cattle), transgenic and "cloned human" (laboratory
vocabulary), GMO alone in US books. Single years can hold glitches ("genetic damage" is 15 times its usual
level in 2003).

Taken on 2026-12-23 from the corpora Google then served under the names `en-US` and `en-fiction`; the answer does
not say their edition.
