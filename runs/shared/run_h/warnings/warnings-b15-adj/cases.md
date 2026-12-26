# tt2592614 Resident Evil: The Final Chapter

Entries both coders made:
- not_applicable: A3 (The head of a corporation has its virus, first made as a cure, released on purpose to empty the Earth for a chosen few, and almost all of humanity dies.)
- not_applicable: A5 (A virus injected to repair the cells of the sick turns a treated child into the first of the undead, and once it is released it turns people everywhere into zombies.)
- not_applicable: E2 (The corporation holds an antivirus that would end the plague but keeps it back until the last people outside its shelter are dead.)
- not_applicable: B4 (The corporation clones people to serve it as tools, among them Alice, made from the owner's daughter, whom its head means to dispose of once they are in the way.)
- not_applicable: A7 (Isaacs has clones made of himself to do his work, and one that believes itself the original kills him.)
- not_applicable: C2 (Isaacs tells the clones Alice and his own double that a copy is worthless and no real person, but Alice proves more human than those who made the copies.)
- not_applicable: B3 (The corporation keeps mutated dogs and a creature that was once human as living weapons, and the dogs set on the intruders kill two of them.)

## tt2592614-1: unit not_applicable, A3
Differ in: **framing**: not_genetic | genetic
- coder 1:
  - sentence: The head of a corporation has its virus, first made as a cure, released on purpose to empty the Earth for a chosen few, and almost all of humanity dies.
  - sufferers: humanity, weight: central, how: shown, stance: endorsed, framing: not_genetic, field: genetic
  - acts [1, 8, 10], agents ['IS', 'UM']
  - evidence: Isaacs proposes and carries out an "orchestrated apocalypse" with the virus; the chosen few wait frozen [dialogue] / Red Queen: "They released it deliberately." [dialogue]
- coder 2:
  - sentence: A corporation's head has the company's laboratory virus released on purpose to empty the Earth, so that a chosen few can wait frozen and inherit it, and almost all of humanity dies.
  - sufferers: humanity, weight: central, how: shown, stance: endorsed, framing: genetic, field: genetic
  - acts [8, 10, 11, 17], agents ['IS', 'UM']
  - evidence: Isaacs proposes and carries out an "orchestrated apocalypse" with the virus; the chosen few wait frozen [dialogue] / Virus as weapon, Red Queen: "They released it deliberately." [dialogue]

## tt2592614-2: unit not_applicable, A5
Differ in: **framing**: not_genetic | genetic; **field**: genetic+medical | genetic
- coder 1:
  - sentence: A virus injected to repair the cells of the sick turns a treated child into the first of the undead, and once it is released it turns people everywhere into zombies.
  - sufferers: made_beings, weight: central, how: shown, stance: endorsed, framing: not_genetic, field: genetic+medical
  - acts [1, 3, 10, 11], agents ['MA', 'IS', 'UM']
  - evidence: Injected to repair damaged cells; it treats "1,000 different diseases", then produces the first of the undead [dialogue] / It infects humans, turning them into zombies [wikipedia_en]
- coder 2:
  - sentence: The virus made by the corporation changes the bodies of those it infects, and people all over the world become mindless undead who attack the living.
  - sufferers: made_beings, weight: central, how: shown, stance: endorsed, framing: genetic, field: genetic
  - acts [10, 11, 17, 25], agents ['IS', 'UM']
  - evidence: It spreads via air and infects humans, turning them into zombies [wikipedia_en] / Creature, unlabelled: "Bioweapon. It was once human." [dialogue]

## tt2592614-6: unit not_applicable, C2
Differ in: **weight**: passing | central; **how**: voiced | both
- coder 1:
  - sentence: Isaacs tells the clones Alice and his own double that a copy is worthless and no real person, but Alice proves more human than those who made the copies.
  - sufferers: made_beings, weight: passing, how: voiced, stance: rejected, framing: genetic, field: genetic
  - acts [6, 7, 20, 21], agents ['IS']
  - evidence: Isaacs on clones: "who wants to know they're just a poor imitation, a worthless copy?" [dialogue] / Red Queen to Alice: "The clone became more human than they ever could be." [dialogue]
- coder 2:
  - sentence: Clones are made who do not know they are copies; Alice is told a clone is only a worthless imitation, and Isaacs's clone cannot bear to be one, but Alice proves more human than the originals.
  - sufferers: made_beings, weight: central, how: both, stance: rejected, framing: genetic, field: genetic
  - acts [6, 7, 20, 21, 24, 28], agents ['IS', 'UM']
  - evidence: Isaacs on clones: "who wants to know they're just a poor imitation, a worthless copy?" [dialogue] / Red Queen to Alice: "The clone became more human than they ever could be." [dialogue]

## tt2592614-7: unit not_applicable, B3
Differ in: **framing**: not_genetic | genetic
- coder 1:
  - sentence: The corporation keeps mutated dogs and a creature that was once human as living weapons, and the dogs set on the intruders kill two of them.
  - sufferers: individuals, weight: passing, how: shown, stance: endorsed, framing: not_genetic, field: genetic
  - acts [18], agents ['WE', 'UM']
  - evidence: Wesker releases mutated guard dogs, killing Christian and a freed captive [wikipedia_en] / "Bioweapon. It was once human." [dialogue]
- coder 2:
  - sentence: The corporation keeps mutated dogs and a creature that was once human in its laboratory as living weapons, and they are set on the survivors who break in, killing some of them.
  - sufferers: individuals, weight: passing, how: shown, stance: endorsed, framing: genetic, field: genetic
  - acts [18], agents ['WE', 'UM']
  - evidence: Wesker releases mutated guard dogs, killing Christian and a freed captive [wikipedia_en] / Creature, unlabelled: "Bioweapon. It was once human." [dialogue]

## tt2592614-8: unit not_applicable, A6
Entered by coder 2 only.
- coder 2:
  - sentence: A scientist's new virus treatment, made to save a dying daughter, is given to patients with many diseases, and its unforeseen effects turn a treated child into the first of the undead.
  - sufferers: subjects, weight: passing, how: shown, stance: endorsed, framing: not_applicable, field: medical+medical_research
  - acts [1, 2, 3, 4], agents ['MA', 'UM']
  - evidence: Injected to repair damaged cells; Alicia is saved and it treats "1,000 different diseases", then produces the first of the undead [dialogue] / "the T-virus had certain unforeseen side effects." [dialogue]

Doubts of coder 1: ['A3 and A5, framing: not_genetic, because the dialogue has Marcus "discover" the virus and never speaks of genes; genetic is close, since it is the corporation\'s own laboratory product.', 'A5 or A6: the patients harmed by the untested treatment become the undead, so the one harm is entered under A5 (with the medical field) and not also under A6.', "B4, weight: central because Alice's arc of identity rests on it; passing is close, since it is revealed late.", "C2, stance: rejected for Alice, the main case; the clone of Isaacs, who takes the original's place by killing him, points to open.", 'B3, framing: not_genetic; only the plot summary calls the dogs mutated, and the dialogue says "bioweapon".', 'B1 and B2 not entered: the cleansed world for "the righteous and the pure" is the aim of the release already under A3, with no breeding, test or selection by genes.', 'B8 not entered: Marcus is killed for wanting to close the programme, which is a seizure of the company more than the hiding of a danger.']

Doubts of coder 2: ['A3 and A5, framing: genetic chosen over not_genetic; the virus is the corporation\'s own laboratory product, but the dialogue says Marcus "discovered" it and explains it without genes.', 'A3 or B2: the plan to leave the world to "the righteous and the pure" is also a choice of who may live; coded once as A3, the harm being the release, and the chosen are the rich, not the genetically fit.', 'A5 and A6 both kept: A5 is the plague let loose on the world, A6 the earlier harm to patients of the new treatment.', 'A6, weight: passing (told in the opening flashback) over central (it is the origin of the plague).', "C2, stance: rejected because of Alice, the main clone; Isaacs's clone, who takes himself for the original and kills him, would point to endorsed or open.", 'A7, weight: passing, for the clone of Isaacs only; Alice, also made by Umbrella, destroys it, which would make it central, but that is told as the rescue.', 'B3: whether the dogs were engineered or only infected is not stated; coded for "mutated" and "Bioweapon".', 'B8 left out: Marcus is killed after insisting on closing the programme, but the files give the aim as taking over the company, not hiding the danger.']

