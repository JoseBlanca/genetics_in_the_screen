# Feedback: fact-p1-b03-c1

## (a) Rules that were unclear

1. **S1(b) "another genetic_status ... named as a reason", and `by_heredity` with a believed lineage** (*Mommy's Little Princess*). The dossier: "Lizzy concludes she is a royal princess, and the delusion drives her escalating misbehaviour". The reason is a *belief* about her lineage that came from a test, not an inherited nature. I coded her acts (the threat to her rival, the struggle with Ms. Mila, and the two acts whose agent is contested) as on the thread with `by_heredity: yes`. That makes four ordinary misdeeds count as genetic acts (technique `none`, trait `ancestry`). The sheet does not say whether a believed or claimed status counts like a real one.
2. **The act for falsifying genetic data** (*The Twilight Zone "8"*). "The octopus breaks into her research and 'changed the sequence'". I coded it as `conceal` (falsified), but the act really sabotages a genetic project for the octopus's benefit. `halt` does not fit because the project is not ended. Something like a "sabotage" act, or a note under A4 or A7, would help.
3. **Release of a pathogen whose mechanism is not stated** (*Another World*): "a biological warfare program goes wrong". §5.2 "an accident" assumes we know the intentional act that went wrong. Here we only know that the experiment "got out of hand". I coded `free` by the programme, intentional, with unforeseen outcomes.
4. **Two unlabelled speakers that may be the same person** (*Another World*). The enrichment splits the dossier's single confessor into two moments and says the speaker "is not named". S6 ("one participant per will") does not say what to do when identity is unknown. I made two participants and wrote a doubt.
5. **An instigator who urges but does not order** (*Deep Blue Sea 2*): "Misty insists they cannot let the sharks roam the ocean; Trent ... activates a self-destruct mechanism". I coded Misty both as the agent of an `argue` and as the instigator of Trent's act. The instigator rule is about ordering or paying.

## (b) Values I needed that the lists do not have

- `coding_basis`: a value for "no genetic content at all", e.g. `no_genetics` (proposed in tt1242460). *We Need to Talk About Kevin* has no genetic act, status or claim (enrichment: "The sources show no character speaking about genetics, heredity or 'bad seed'"). Neither `minor` nor `thin` says this, and the curator's ruling on Kevin depends on it.
- `act`: `sabotage` (or a technique-free "corrupt a genetic record or project"), for the octopus changing the sequence.
- `realism` for a work with no genetic act: I used `not_applicable` (allowed as a sentinel, but not listed).

## (c) Where the sheet did not decide, ranked

1. Whether acts driven by a *believed* lineage are on the thread and `by_heredity` (MLP). This changes how many genetic acts the work has, from about 4 to about 8.
2. Kevin: no actions, `minor` or `thin`, and no idea participant. Whether the work is in scope at all should come from this coding.
3. The octopus's sabotage: `conceal` vs `modify` (the sources differ: data altered or its own makeup altered) vs `halt`.
4. Rudd and Carp's secret deal to sell the octopus for pain medicine (TZ "8"). It is not genetic and not one step from a genetic act, so S1 leaves it out, although it is half the plot. Another coder may well code it.
5. The engineered sharks' agency (`instinctive` vs `intentional`). Their intelligence is raised "a thousand-fold" and they "coordinate attacks", but the sheet's key puts animals under `instinctive`. The same question arises for the octopus, which I coded `intentional` with a `person` mind.
6. *Another World*: the pathogen's technique and trait. The film "never mentions genes or engineering", so I chose `biologic` with trait `not_stated`.

## (d) Units of series too thin to code

None. All five works are films or a single episode, coded as whole works.

## (e) Minutes per work

The wall-clock time was short. These are approximate, reading included:
- tt1242460 *We Need to Talk About Kevin*: 4
- tt1920846 *Another World*: 8
- tt7086706 *Deep Blue Sea 2*: 10
- tt8782974 *Mommy's Little Princess*: 7
- tt11839578 *The Twilight Zone "8"*: 7
