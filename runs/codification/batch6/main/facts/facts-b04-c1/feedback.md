# Feedback, facts-b04-c1

## (a) Rules that were unclear
- **Trial of a treatment: `use`, `modify` or both (§5.1 A2, §5.2).** *Only Love*: "experimental gene therapy" on one patient the FDA allowed. A2 says gene therapy is `modify`; the hard case says a trial is `use`, plus `modify` when genes change. I coded both for the first patient and `modify` alone for the later ones. The sheet does not say when an experimental treatment stops being a trial. In *Go Fish* ("experiments on the swim team ... to enhance performance") I coded both.
- **Assisted reproduction with an accidental genetic result (§5.4).** *Evolution's Child*: "accidentally impregnates Elaine Cordell with the sperm of the 3,000-year-old man". IVF alone is not genetic, but this one makes the cross the story turns on. I coded `create` {assisted_reproduction} with genetic traits, plus a `transmit` for what Adam inherits, so he is `product` twice.
- **`by_heredity` for a being used for what it was designed to be.** *Mr. Murder*: Alfie is conditioned and sent to kill. "A designed nature" suggests `yes`; I followed that.
- **An antidote that undoes a genetic change (§5.4).** *Go Fish*: the toxicology laboratory's antidote. Coded as an ordinary `care`; it could be a `modify`.
- **`knows_origin` when a being knows half.** *Mr. Murder*: Alfie says he was engineered but calls Marty "a fake".
- **A bond that ended before the first action.** *Only Love*: a relation's `changes.after` needs an action, and 0 is refused. I used action 1, whose order against the separation is not certain.

## (b) Values the lists did not have
- `affiliation`: a school (*Go Fish*); coded `academia`, proposal written.
- `consent`: conditioning or programming (*Mr. Murder*, action 7); coded `coerced`.
- `purpose`: a duplicate made to do its original's work (*The Take No Prisoners Syndrome*, action 1); coded `evade`, `replicate`.

## (c) Where the sheet did not decide, most important first
1. `use` + `modify` against `modify` alone for experimental treatments (*Only Love*, *Go Fish*).
2. Sources that contradict each other on who did it: who shoots Alfie (*Mr. Murder*, 18; I named Oslett Jr., from the German summary) and which Lupo shoots which (*The Take No Prisoners Syndrome*, 7; `contested`).
3. Deaths the characters believe in but the evidence undoes: Dodd and Cameron in *Go Fish*. The dossier says a monster killed Dodd. I put both among the transformed swimmers, partly by inference from the skins found and the four swimmers who fled; please check.
4. The accidental ancient-modern child: genetic `create`, `transmit`, or both (*Evolution's Child*, 5 and 6).
5. `complete` or `thin` when the plot is full but the last outcome is not stated (*Only Love*: Silvia's death).
6. `access` for a one-off secret act: `imposed` where people were dosed or made for use (*Mr. Murder*, *Go Fish*), `not_applicable` in the other two secret cases.

## (d) Units too thin to code
None: no work here is coded in units.

## (e) Minutes per work
From the clock, 12:34 to 12:40 in all. The works overlapped (each was read while the one before was being checked), so the split is approximate.

| Work | Minutes |
|---|---|
| tt0140751 Mr. Murder (with reading the sheet) | 2.5 |
| tt0158051 Only Love | 1 |
| tt0533431 Go Fish | 0.7 |
| tt0909690 The Take No Prisoners Syndrome | 0.7 |
| tt0214677 Evolution's Child | 1.2 |

## Notes
- Every evidence quote was checked by script against the dossier and enrichment, word for word (typographic quotes and bold marks aside): all found.
- Two validator warnings were left on purpose, both a product's outcome with valence `harm`: Alfie's lack of a family (*Mr. Murder*, 3), which he is shown to suffer, and Adam's missing resistance (*Evolution's Child*, 6), of which he dies.
