# Feedback: fact-p2-b18-c1

Work coded: tt0374455 *Stargate Atlantis*. It has 8 units (4 arcs and 4 stand-alone episodes, from the enrichment's table), 121 actions, 76 concrete and 18 abstract participants, and 38 relations. The validator's final result is 0 errors and 3 warnings. The warnings are left as they are: the clone's degradation and Michael's control over his creations, and the Asgard's genetic decline, are harms the dossiers show being suffered.

Process note: I first wrote helper text to the session's shared scratchpad. When I read it back, it held another agent's file, a different work. I disregarded it, did not use it for coding, and moved all my helpers into my own `scratch/` folder. Agents running in parallel should not share a scratchpad path.

## (a) Rules that were unclear

1. **What counts as a genetic product when the being was changed after birth** (S1 b). Michael, the Wraith converted by the retrovirus, later becomes the villain. His campaign is revenge for the experiment ("You drove me to this"; "Had you not made me the subject of your vicious experiment"). I put it on the thread under S1(b), "how its status leads others to treat it". Under that reading, his non-genetic acts are coded too: the Hoffan drug plague, killing Cole, killing the chamber subjects. S1 also warns that "a thriller that follows from one genetic act is not coded whole". It is not clear where the line falls for a being whose whole later story follows from what was done to him.
2. **Alternate timelines.** *The Last Man* narrates an erased future in which Michael perfects the hybrids, selects "the strongest and the healthiest of the survivors" and exterminates the rest. The sheet does not say whether erased-timeline events are story-world facts. I left them out and recorded a doubt.
3. **Wraith origin.** Beckett says the insects "somehow incorporated our DNA into theirs. The Wraith are an evolution of that combination". If the Wraith count as genetic products (a create by evolution, agent none), every Wraith feeding falls on the thread. I coded them as natural, with hybrid yes and genetic_status none.
4. **Expression for a transmit with nonvolitional agents.** In *The Gift*, the Wraith scientist predicted that interbreeding would dilute the effect, but he is not the agent of the transmit. I followed the Bad Seed example and used as_predicted.
5. **changes on list-valued traits** (`kind`). I wrote the value as a string ("human, animal"). The validator accepts it, but the format does not say how to do this.

## (b) Values the lists did not have

- `trait`: the Wraith's need to feed on humans, which is the target of Keller's gene therapy. I used behaviour and ability and proposed "nutrition".
- `purpose` for urging respect for a being's own nature (Michael: "What I am is not a disease you can cure"). I used protect.
- `expertise` for a royal genealogist who runs a breeding programme from records (Otho). I used authority; he is neither a scientist nor lay.

## (c) Places where the sheet did not decide, most important first

1. The reach of S1(b) over the later acts of a converted being (Michael), as in (a1). This decides about a fifth of the coding.
2. The S8 targets for long arcs. One series arc spans 6 to 9 episodes, and each episode has its own genetic act and its own ending. A target of 15 per arc would have forced me to drop maker-product acts and story ends that the sheet says never to drop. I ended at 24 to 28 per arc and recorded a doubt.
3. Context for a series with many interventions. The ATA gene therapy fits access unequal; the retrovirus and Michael's conversions fit imposed. I chose imposed.
4. The borne_out value of the idea "engineering the Wraith's heredity cannot be controlled". Most attempts backfire, but Sheppard's cure and the reversal of the hybrids succeed. I chose mixed, and could not find a fitting decided_by.
5. Fan-wiki labels for the portrayal traits: Beckett "warm", Michael "deranged". They carry a source tag, but they are fan characterisations, partly quoting characters. I used them and recorded a doubt.

## (d) Units too thin to code

None of the eight. Two units are thin and rest on a single scene: *The Lost Tribe* (one reveal and argument scene, plus backstory) and *Spoils of War*. Both are coded completely. In *Search and Rescue*, *The Last Man* and *Enemy at the Gate*, the series arcs contribute only one action each.

## (e) Minutes per work

- tt0374455 *Stargate Atlantis*: about 95 minutes. Reading the series dossier, the enrichment and the 31 episode dossiers took about 40 minutes; coding and validating took about 55.
