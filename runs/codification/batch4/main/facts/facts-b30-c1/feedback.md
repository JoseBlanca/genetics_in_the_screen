# Feedback, facts-b30-c1

One work: tt4276624, *Krypton* (five arcs, 73 actions: Genesis Chamber 16, Vara Protocol 13,
Doomsday 21, Codex weapon 11, Lyta's clone 12). All storylines ran as settled; none contradicted.

## (a) Rules that were unclear
- **Origin when a whole society is made (§4.1).** "Kryptonians are no longer born from their mothers
  but gestated by machine in the Genesis Chamber" (enrichment). Read literally, every character is
  `assisted`, and so a made being for S1 (b) and §5.3. I coded `assisted` for the named people of
  rank and `not_stated` for the others.
- **`kind` of aliens who are human in all but planet (§4.1).** I used `alien`.
- **Forced adaptation (§5.4).** Dax-Baron is killed and revived until "his cells learned to resist
  every threat". The dialogue says "genetically engineered" and "the evolution of our species" but
  shows no editing. I coded `engineering` and `evolution`.
- **A machine that foretells (§5.3).** The Oracle is a computer that reads genetic patterns and
  speaks. "Programmed creatures" sent it to `instinctive`, which loses the purpose of the forecast.
- **Vault opened by blood (S1E6).** A test of descent with no word of genes: genetic or not?
- **Use of embryos as energy (S1E8).** The patients are genetic products, but the harm is not
  genetic. S1 (b) let it in; the technique (`none` or `not_applicable`) was not clear.
- **A weapon that is a device but is called a "genetic bio-weapon" (S2E4).** §5.4 speaks of germs
  and drugs. I made the weapon a `create`, and its use a `damage` with technique `biologic`.

## (b) Values needed that the lists did not have
- Act `maintain`: Jax-Ur "had restored the Codex"; Val-El's failsafe in it. Coded as `care`.
- Act `transfer`: Nyssa trades the Codex to Zod for her son. Not coded as its own action.

## (c) Where the sheet did not decide, most important first
1. Whether being gestated by the Genesis Chamber makes every Kryptonian `assisted`.
2. A mind moved into a clone (S1E10): `create` of a new being, or `care` of the old one. I coded a
   `create`, with the first Nyssa as source and dead by the accident.
3. Which Lyta-Zod shoots Daron-Vex in S2E1: the date of the exchange is not stated. I took the clone.
4. Zod puts the clone in his mother's place: a `substitute` whose agent is not the one who occupies
   the identity.
5. Whether the ideas tested by the Chamber and clone stories are borne out: `open`, since the series
   was cancelled.
6. Doomsday's ending: something that seems to be him is found frozen. I left `story_end` empty.

## (d) Units too thin to code
None.

## (e) Minutes per work
tt4276624: about 6 minutes (19:44 to 19:50 by the clock, after the sheet and the series files had
been read).
