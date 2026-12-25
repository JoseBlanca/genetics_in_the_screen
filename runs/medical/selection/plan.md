# Plan for the comparison samples: medicine, DNA identification, psychiatry, psychology and vets

24 December 2026. Nothing has been drawn. This is a proposal for your review; the decisions I need are in section 9.

## 1. In short

| Sample | Size | Can it be reached? | Works to read to get there |
|---|---|---|---|
| Medicine | 200 | Yes, easily | about 860 to 2,080 |
| DNA identification only | 100 | Yes | about 270 to 390 |
| Psychiatry | 150 | Yes, but it uses a good part of what there is | about 1,270 to 2,450 |
| Psychology | 150 | Probably, if counsellors are included; doubtful with psychologists only | about 1,330 to 2,240 |
| Vets | 150 | Probably not with clear cases | about 1,800: all the likely ones |

The first figure counts borderline works as good; the second counts only clear cases. Psychiatry and psychology share
one reading, so the total is about 4,300 to 6,800 works. A local program makes the first reading, at about 10 seconds
a work (12 to 19 hours on this machine). An agent then reads a little over half of them.

These figures come from a pilot of 314 works. They tell us the order of magnitude, not more: each share below rests on
3 to 10 works.

## 2. Where the works come from

The source is the collection of English subtitles we already have on disk: 444,501 files, one per work. I removed
68,779:

| Removed because | Files |
|---|---|
| Documentary | 32,752 |
| Reality show | 18,014 |
| Fewer than 100 lines of dialogue | 4,556 |
| Not found in IMDb | 3,606 |
| File for a whole series that also has its episodes | 3,415 |
| Game show | 3,399 |
| No genre in IMDb, so we cannot tell if it is fiction | 934 |
| Talk show | 836 |
| News | 786 |
| Pornography | 373 |
| Video game | 108 |

That leaves **375,722 works: 103,740 films and 271,982 episodes of 13,679 series.**

Limits of this source:

- **Only works with English subtitles.** Foreign works that nobody translated are missing.
- **Old works are few.** There are 597 films from before 1930, 8,913 from 1930 to 1959 and 20,643 from 1960 to 1989,
  against 46,653 from 2010 on. There is almost no television before 1950.
- **Some non-fiction remains**, mostly stand-up comedy and documentaries that IMDb does not label. It is removed on
  reading.
- **Some files are wrong**: another film's dialogue, a director's commentary, or an unreadable translation. When that
  happens in the draw, the next subtitle file of the same work is used. If there is none, the work is skipped and counted.
- Of our 389 coded genetics works, 362 are in this collection, so the comparison is reasonably like with like. The
  27 missing include the three from before 1930.

## 3. How a work is found

**The word filter.** A program read all the dialogue and counted the lines that use the words of each subject: doctor,
surgery, patient; psychiatrist, asylum, therapy; vet; DNA test, paternity test. Very common words count less, and the
count is relative to the length of the work. The filter **does not decide** whether a work qualifies. It only sorts
the works into groups, from very likely to unlikely.

**The reading.** Every work that comes up in the draw is read, and it qualifies only if the act drives the story:
without it, the story would be different.

**No group is left out.** Even the works with the lowest score have some chance of being drawn. This matters because
a film can turn on a medical act and say little about it: *Love Story* gets a low score. (In the DNA sample the
lowest group has no word about DNA identification at all, and there I do leave it out.)

## 4. How the draw works

1. Every work gets a random number. The likely groups are read more often than the unlikely ones, by a fixed and
   known proportion. That order is the reading order.
2. We read in that order and keep the works that qualify, until the sample is complete.
3. At the end, the probability of selection of every work is known. The analyses use it to correct for the groups that
   were read more often, so the results describe all the qualifying works and not only the talkative ones.
4. **The first 100 are a valid random sample by themselves**, so coding can start with them.
5. Genre is recorded and never used to choose.

**Series.** Long series would swamp the sample: ten series hold 30% of all the files with the highest medical score
(*Grey's Anatomy* has 364 episodes there, *ER* 320). So a series is one ticket, like a film, whatever its length. If it
comes up, one episode is taken at random, more often from the likely groups. Our genetics batches also take each
series once.

I tested the method on made-up works where the truth is known: over 4,000 simulated draws it gave back the right totals
(155 films against 154.8; 700 episodes against 700.9).

The draw will use the fixed seed 20270101, written here before anything is drawn, so that it can be repeated and nobody
can choose a convenient result.

## 5. Medicine (200)

**Pilot.** 108 works from the six groups, 18 from each. "All" includes borderline works.

| Medical words | Films in the group | Films that qualify, all (clear) | Series in the group | Episodes that qualify, all (clear) |
|---|---|---|---|---|
| Very many | 482 | 9 of 9 (6) | 755 | 8 of 9 (7) |
| Many | 2,130 | 4 of 9 (2) | 2,423 | 4 of 9 (4) |
| Quite a few | 6,353 | 2 of 9 (1) | 5,116 | 2 of 9 (2) |
| Some | 16,528 | 3 of 9 (0) | 8,230 | 2 of 9 (1) |
| Few | 38,455 | 0 of 9 | 10,893 | 0 of 9 |
| Almost none | 39,792 | 0 of 9 | 11,104 | 0 of 9 |

A series can have episodes in several groups.

**How many exist.** About 1,500 films if only clear cases count (500 to 2,800), about 8,300 with the borderline ones
(4,000 to 13,000). For series, at least one qualifying episode in about 4,500 to 5,400; this is an upper limit. There
are plenty for a sample of 200.

**What the filter may miss.** None of the 36 works with few or no medical words qualified. That does not prove there are
none: with 36 works, up to 8% could qualify and we would not have seen it. This is why these groups keep a small
chance.

**What we would get.** Of 200 works, roughly 110 to 155 films and 45 to 90 series. By period, if the shares are the same in
all of them: 1 before 1930, 10 from 1930 to 1959, 32 from 1960 to 1989, 53 from 1990 to 2009 and 104 from 2010 on.

**Left out and counted.** In the pilot: two films whose driving act is genetic (one of them also with assisted
reproduction) and one film with only dead bodies. No work turned on assisted reproduction alone, though the pilot is too
small to say they are rare. For your study of test-tube babies, the list of works with reproduction words is ready
(8,210 fiction works with at least one clear term).

## 6. DNA identification only (100)

**What qualifies.** The only genetics is a DNA identification or a paternity test, and it is a plot point.

**Pilot.** 66 works. This table accepts a passing remark about other genetics.

| Lines about DNA identification | Films that qualify | Episodes that qualify |
|---|---|---|
| 8 or more | 3 of 8 | 6 of 8 |
| 4 to 7 | 6 of 8 | 6 of 8 |
| 2 or 3 | 3 of 7 | 4 of 7 |
| 1 | 1 of 7 | 1 of 7 |
| None | 0 of 3 | 0 of 3 |

**How many exist.** About 1,300 films (700 to 2,100) and at most about 2,200 series. If not even a remark about other
genetics is allowed, about 900 films and 1,700 series.

**Reading needed.** About 270 works; about 390 with the strictest reading of the rule.

**Draw.** As in section 4, among the works with at least one line about DNA identification. Six empty works are too few
to show that nothing is missed there, but without the words the test would have to be shown and never named. The rule of one
ticket per series matters most here: *Law & Order: SVU* alone has 287 episodes with two or more such lines and *CSI*
224.

**Periods.** There is almost nothing before 1990. Expect about 3 works from before 1990, 22 from 1990 to 2009 and 74
from 2010 on.

**Works already in our database** are left out, because they are there for other genetics: 833 films and episodes with
DNA words. The same goes for the 1,676 episodes of series that are in it as a whole.

## 7. Psychiatry (150) and psychology (150)

**Pilot.** 80 works from five groups. All cases, with clear ones in brackets.

| Words about the mind | Psychiatry, films | Psychiatry, episodes | Psychology, films | Psychology, episodes |
|---|---|---|---|---|
| Very many | 5 of 9 (2) | 4 of 9 (3) | 2 of 9 (2) | 3 of 9 (1) |
| Many | 0 of 9 | 0 of 9 | 2 of 9 (0) | 1 of 9 (1) |
| Quite a few | 0 of 8 | 0 of 8 | 1 of 8 (1) | 0 of 8 |
| Some | 0 of 7 | 0 of 7 | 0 of 7 | 0 of 7 |
| Few or none | 0 of 7 | 0 of 7 | 0 of 7 | 0 of 7 |

**How many exist.** Psychiatry: about 200 to 500 films and up to 600 to 700 series. Psychology: about 1,000 to 1,400
films and up to 700 to 1,000 series, but this rests on a handful of works and could be off by a factor of three.

**Does the dialogue say who the therapist is?** Usually, but not always. In the 33 pilot works (medicine and mind
samples together) where an act on the mind drives the story:

| | Works |
|---|---|
| A psychiatrist or a psychiatric institution | 15 |
| A psychologist | 7 |
| A counsellor | 5 |
| Not stated | 6 |

In two of the 15 the dialogue never uses a word like "psychiatrist" or "asylum"; the story shows it. So about one work in five
cannot be assigned. The local program confuses psychiatrists and psychologists often, and sometimes answers from what
it knows of the film. An agent must check the profession in the dialogue every time.

**Can we reach 150 of each?** Psychiatry, yes. Psychology, yes if counsellors count. With psychologists only, about
half of the works would be lost and 150 may not be reached.

**Criminal profilers.** None came up in the 80 works, and two did in the vets pilot (*Criminal Minds* and the Korean
series *Tunnel*). By words, 713 films and episodes have two or more
lines about profiling, 2 in 1,000, so they hardly affect the samples. They are marked and counted apart.

## 8. Vets (150)

**Pilot.** 60 works from four groups. One work was a clear case (*All Creatures Great and Small*). Six more were
borderline: a calf delivered by the doctors of *M\*A\*S\*H*, a dog put down in *Grey's Anatomy*, a farm vet under
suspicion.

| Words about vets | Films | Series | Films that qualify, all (clear) | Episodes that qualify, all (clear) |
|---|---|---|---|---|
| Very many | 207 | 531 | 1 of 10 (0) | 3 of 10 (0) |
| Many | 420 | 867 | 0 of 8 | 1 of 8 (1) |
| Some | 1,813 | 2,792 | 0 of 7 | 1 of 7 (0) |
| Few or none | 101,300 | 13,624 | 0 of 5 | 0 of 5 |

**How many exist.** Many films have a vet, but usually as a love interest, a neighbour or a joke. My estimate of clear
cases is about 50 to 150 works, counting each series once; with one clear case in 60, this is little more than an
informed guess. **I do not expect 150 clear cases.**

**What I propose.** A census instead of a sample: read all the films in the two top groups and one episode of each
series, about 1,800 works, and keep all that qualify.

**Animal experiments that are not genetic**, as a possible extra group. Only one borderline work in the pilot (an
orangutan that learns sign language), so I cannot estimate how many exist. By words, 269 films and 385 episodes of 249 series
speak of them repeatedly, so a group is possible, but it needs its own small pilot.

## 9. Decisions for you

1. **Series as one ticket.** The alternatives are to treat every episode as a work (a few hospital series would fill the
   sample) or to judge whole series (much more to read, and we often lack episodes).
   *Recommendation: one ticket per series, one random episode.*
2. **Borderline works**, where the act matters but the story is mainly about something else. This is the decision that
   changes most: it multiplies the number of medical films by five.
   *Recommendation: only clear cases enter. Borderline ones are recorded in order, so you can add them later without a new
   draw.*
3. **Older works.** Our coded genetics works are 27% from 1960 to 1989; the medical sample would have about 16%.
   *Recommendation: read works from before 1990 twice as often. The probabilities stay known, and there are enough works
   around the first test-tube baby.*
4. **Medical works already in our database.**
   *Recommendation: they can be drawn like any other, and are marked. Leaving them out would remove the works that
   have both genetics and medicine. If the driving medical act is genetic, they are left out, as you decided.*
5. **Works with a genetic act and a separate medical act, both driving the story.** The pilot has one, *Body Melt*,
   and it is borderline.
   *Recommendation: they qualify through the medical act, and are marked so they can be set aside.*
6. **DNA: a remark about other genetics.** For example, one line on hair colour in a paternity story.
   *Recommendation: allow a remark, but not other genetics that matters to the story.*
7. **Counsellors and therapists.**
   *Recommendation: counsellors go with psychology, marked apart. Therapists whose profession is not stated enter
   neither sample and are kept in a list of their own.*
8. **Criminal profilers.**
   *Recommendation: out, unless they treat someone or experiment on them. Marked and counted.*
9. **A work that qualifies for two samples**, such as a film with a surgeon and a psychiatrist.
   *Recommendation: it may enter both, is coded once with both parts, and counts in each. Each work keeps the same random
   number in all the draws, so the probabilities stay known.*
10. **Vets.**
    *Recommendation: take all the clear cases we find, even if they are fewer than 150, rather than fill up with weak ones.*
11. **Animal experiments that are not genetic.**
    *Recommendation: a small pilot of about 60 works before deciding on a size.*

## 10. Who reads, and how good the reading is

The local program reads first. It is generous: it calls many things medical that are not (stolen medicines, a wounded
man, a werewolf).

- **Against judgements I made before seeing its answers** (41 works for the acts, 15 for DNA): for medicine it found the
  4 I had found and added 9 that I had not. For DNA it agreed on 14 of 15.
- **After I reviewed its answers**: in the medicine sample, 12 of its 44 yeses were wrong and it missed 2 of 34 works
  that qualify. It is worse at telling psychiatry from psychology.
- **Works it mentions at all.** Every work that qualified was one where the program had at least mentioned an act of that
  kind, even if it called it secondary or doubtful. This held for medicine (34 works), the mind (21) and vets (6).

So the rule for the draw is: **an agent reads every work where the program mentions the act at all, and a random tenth of
the rest** to measure what is lost. In the pilot that first part was about 60% of the medical works. If the random tenth
shows misses, we read more.

Before the real draw, a second reader should judge about 40 pilot works without seeing any answer. I was the only
reader, and I judged most works from the program's summary and from selected passages, not from the full dialogue.

## 11. Next steps once you decide

1. Write the draw with the rules chosen and test it.
2. Second reader on 40 pilot works.
3. Draw and read the first 100 of medicine, then report the real shares before going on.
4. The other 100, then DNA, the two samples on the mind together, and vets.

The pilot works stay in the pool: they can be drawn like any other.
