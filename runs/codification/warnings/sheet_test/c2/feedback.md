# Warnings coder c2: feedback on the sheet (draft 1)

## Where the sheet was unclear or forced a choice

1. **D1 vs B for hostility from authorities that is not a programme** (Children of the Damned; V, Hybrid). §3 says "a law, test or programme run by an organisation goes under B". But some state hostility is not a law, test or programme: the government and army besiege and bombard the mutant children, and the Visitor queen orders a hybrid baby destroyed and its mother killed. No B code fits "kill them because they are different", so I used D1. The sheet could say that D1 includes violence by rulers and armies, and that B is only for systematic use of genetics.

2. **C1 vs D2 for a parent who turns on a child because of a genetic label** (Mouse: mothers who try to kill their sons after a "psychopath gene" test). §3 puts "the fear a genetic warning puts in a family" under C1, while D2 is "reject a child ... for what they carry". Both fit. I chose C1. A rule is needed: label or test drives it → C1; the child's made or different nature drives it → D2?

3. **B4 vs B5 vs B9 for one chain** (V, Breeding programme). Boys' DNA altered in the womb to make breeding stock (B4), done secretly to the mothers' pregnancies (B5 or B9), then the boys sicken and die (A6). W7 says chains of different warnings are separate entries, so one chain split into four entries. Coders may split such a chain in different ways, which will hurt agreement. A rule like "give each act to one warning only, unless it really carries two" would help.

4. **A8 vs B1** (V, Breeding programme). The aliens breed a new generation from stolen human DNA to "fast-track their own evolution" into a "master species" that will rule. §3 says A8 when a new kind displaces people and B1 when the powerful remake people to rule. Here the powerful remake *themselves* using humans. I chose A8.

5. **C2 vs C5 for cloning a dead child to "bring her back"** (No Ordinary Baby). Both fit. The sheet does not tell them apart. I chose C2.

6. **D3 vs D1 when hostility to a clone falls on its makers and parents before birth** (No Ordinary Baby). Protesters threaten the doctor and the pregnant parents. I chose D3.

7. **Stance when the gene belief is borne out** (The Cat o' Nine Tails, Mouse). The XYY carrier and the psychopath-gene carrier really are killers. The sheet says to judge the warning and not the belief, so C1 is `endorsed` because the label or fear did harm (murders to hide a test result; mothers attacking their children). That works, but it reads oddly when the work in effect endorses the belief too. Mouse's B2 (abortion law) I left `open`.

8. **B8 scope** (Mouse, The Killer Shrews). B8 says "hide the dangers of genetics". In Mouse the secret unit hides an *experiment*, not a danger. In Killer Shrews the scientists hide escaped creatures, which is a danger but not one they silence anyone about. I entered both as `passing`. The sheet could say whether hiding a genetic wrongdoing counts, and whether "silence" means harm to those who know.

9. **Agents for a voiced warning with no one behind it** (No Ordinary Baby, C3). Critics voice it in general terms. I left `agents` empty as §2 allows. `acts` then has to use the "argue" acts of the critics.

10. **sufferers for beings of a new kind that nobody made** (Children of the Damned). These are mutant or parthenogenetic children. `made_beings` is the nearest value. The sheet could widen it to "made, altered or new beings".

11. **sufferers when a programme targets a class but only one family is shown** (Tomorrow's Children). This is between `family` and `population` (the poor). I chose family.

12. **Agents in V that belong to the other unit.** No rule says the agents of a unit entry must be participants of that unit. I kept them to the unit.

## Warnings put under `other`

None. Everything I entered fitted a code. Two harms I left out because no code fit and they were thin:
- V, Hybrid: the hybrid child kills her own father. It is not A7, because her father is not her maker and nobody made her.
- Save Sandra: the grandmother suggests "starting over" with a mutation-free child (a near C3).

## None-answers

- Save Sandra (tt10367074): inherited disease (W3) and a fight over access to a drug (W4).
- Brilliant (tt0396514): the gene sequence is only a prize (W4).

## Minutes per work (approximate)

| Work | Minutes |
|---|---|
| tt1307824 V (two units, 15 episode dossiers) | 25 |
| tt8589698 TMNT: Mutant Mayhem | 6 |
| tt13634792 Mouse | 9 |
| tt10367074 Save Sandra | 3 |
| tt0396514 Brilliant | 3 |
| tt0289658 No Ordinary Baby | 7 |
| tt0110093 I Love Trouble | 5 |
| tt0080768 Virus | 4 |
| tt0065761 The Cat o' Nine Tails | 4 |
| tt0056931 Children of the Damned | 4 |
| tt0052969 The Killer Shrews | 3 |
| tt0220107 Tomorrow's Children | 3 |

Check: `scratch/check.py` parses every file and checks that every field is present with an allowed value, that there are no nulls and no duplicate warning per unit, and that every act order, agent id and unit exists in the fact coding. In V it also checks that each act belongs to the entry's unit. Result: all OK.
