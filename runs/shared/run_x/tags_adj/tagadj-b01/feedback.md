# Feedback, tagadj-b01

| Tag | Rule kept | Tagger kept |
|---|---|---|
| `donor_conception` | 0 | 2 |

## Where the rule went wrong

- **tt0674678, rule yes.** The rule took Dana (`source` of the insemination) for a third-party donor. She is the woman inseminated and carries the pregnancy. The facts name no sperm source, so nothing in them shows a donor. A `source` who also carries the pregnancy should not count as a third party.
- **tt2209159, rule no.** The donation is coded as `use` with `technique_reproduction: donation`, `stopped`, because the plan is called off. The rule seems to look only for a completed creation with a donor. A central `use` with `donation`, even if stopped, should also trigger it.

## Definition hard to apply

`donor_conception` does not say:

- whether a donation offered or planned but never carried out counts. I took it as yes when it drives the plot (G1), since the definition names "sperm, egg or embryo donation" and not only the children born of it.
- whether an insemination with sperm of unstated origin counts. The sperm in tt0674678 must come from some man, perhaps the doctor, but the story never raises it. I took it as no: the subject is a secret act on a patient and a supposed miracle, not a donation. If the story had said that the doctor used his own sperm, the case would be closer, and the sheet has no line for it.
