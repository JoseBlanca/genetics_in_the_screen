from pathlib import Path

p = Path("runs/shared/run_w/dossiers/tt2125859.enrichment.md")
section = """## The series
Context, not evidence: only the episode is coded.
- *Fringe* (Fox, 2008-2013, 100 episodes): an FBI team in Boston uses fringe science to investigate unexplained, often ghastly occurrences related to a parallel universe [series wikipedia_en].
- Recurring: agent Olivia Dunham, the scientist Walter Bishop, his son Peter, the director Phillip Broyles, agent Astrid Farnsworth, who helps in the laboratory, and Nina Sharp of the company Massive Dynamic [series wikipedia_en].
- The cases range from transhumanist experiments gone wrong to a possible collision of parallel universes; it began with a case per episode and became more serialised in later seasons [series wikipedia_en].
- This episode is in keeping with that: a case of human genetic experiment runs beside a continuing story, Olivia's memories from another timeline and the Cortexiphan [wikipedia_en] [series wikipedia_en].

"""
text = p.read_text()
head = "## Corrections to the dossier"
assert text.count(head) == 1 and "## The series" not in text
p.write_text(text.replace(head, section + head))
