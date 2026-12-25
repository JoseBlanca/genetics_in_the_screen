import re
from pathlib import Path
R=Path("/Users/jose/analyses/film_and_genetics"); O=R/"docs/agent_docs/prompts"; D=R/"runs/medical/prompts"
def one(t,a,b,n=1):
    if t.count(a)!=n: raise SystemExit(f"{n}!={t.count(a)}: {a[:80]}")
    return t.replace(a,b)
FI="genetics, assisted reproduction, medicine, the mind and the care of animals"
for f in sorted(O.glob("*.md")):
    t=f.read_text(); n=f.stem
    t=one(t,"fiction films and TV about genetics","fiction films and TV about "+FI)
    t=t.replace("docs/agent_docs/sheets/A/` or any other file in `docs/agent_docs/","docs/agent_docs/")
    t=t.replace("not the sheet folders A or B, notes or any other file in `docs/agent_docs/`","nothing in `docs/agent_docs/`, no other sheet")
    t=t.replace("not any other file in `docs/agent_docs/`","nothing in `docs/agent_docs/`").replace("not `docs/agent_docs/`","nothing in `docs/agent_docs/`")
    t=t.replace("docs/agent_docs/sheets/","runs/medical/sheets/")
    t=re.sub(r"(nothing in `runs/`(?: or `results/`)? outside your own folder)( and|,|\.)",lambda m:m[1]+(" and the sheets named above." if m[2]=="." else ", the sheets named above"+m[2]),t)
    t=t.replace("(how the scientists are presented, what characters say about genetics, corrections to the dossier","(how those who do the work are presented, what characters say about it, corrections to the dossier")
    t=t.replace('its section "How each person doing genetic or scientific work is presented"','its section on how each person doing the work is presented').replace('(start with "How each person doing genetic or scientific work is presented")','(start with its section on how each person doing the work is presented)')
    t=t.replace('table "The genetic stories"','table of stories')
    if n=="facts":
        t=one(t,"The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2).","The work's settled storylines, listed with it below, are your units: use their labels and kinds, and do not split the series again (sheet §2.2). The settled fields listed with a work are its `fields` (sheet §2.1).")
        t=one(t,"`central_conflict` (sheet §2)","`central_conflict` (sheet §2.2)")
        t=one(t,"When the story ends, destroys or abandons a genetic project, its laboratory, samples or records,","When the story ends, destroys or abandons a project of a field, its laboratory, institution, samples or records,")
    if n=="conflicts": t=one(t,"for each conflict on the genetic thread","for each conflict on the thread of a field that drives the story")
    if n in("judgements","judgements_adjudicator"):
        t=one(t,"its directions toward genetics,","its directions toward each field that drives its story,")
        t=one(t,"its portrayal of genetics.","its portrayal of each of those fields.")
        t=t.replace("the portrayal of each, and","the portrayal of each field, and").replace("the portrayal settled for each work","the portrayal settled for each work and field")
    if n=="judgements_adjudicator": t=one(t,"a scientist's `expertise`, `weighs","a scientist's `expertise`, `fields`, `weighs")
    if n in("practitioners","practitioners_adjudicate"): t=one(t,"each person who does genetic work","each person who does the work of a field that drives the story")
    if n=="practitioners": t=one(t,"(id, name, expertise, units)","(id, name, expertise, fields, units)")
    if n=="warnings": t=one(t,"the dangers the work attaches to genetics,","the dangers the work attaches to the fields that drive its story,"); t=one(t,'the table marks "genetics mentioned only"','the table marks as only a mention')
    if n=="warnings_adjudicate": t=one(t,"the dangers each work attaches to genetics","the dangers each work attaches to the fields that drive its story")
    if n in("split","split_adjudicator"):
        t=t.replace("section 2 only (\"central_conflict and units\")","section 2 only (\"Fields, central_conflict and units\")")
        t=t.replace("when a genetic act or claim drives its plot","when an act of a field, or a claim about it, drives its plot")
    if n=="split":
        for a,b in [("(every arc and stand-alone episode with a genetic story,","(every arc and stand-alone episode with a story on a field,"),
         ("(the series' genetics is one continuing story)","(the series' story on its fields is one continuing story)"),
         ("(more than one genetic story)","(more than one story on a field)"),
         ("with no continuing genetic story and no stand-alone episode whose plot a genetic act or claim drives)","with no continuing story on a field and no stand-alone episode whose plot an act of a field, or a claim about it, drives)"),
         ("a stand-alone episode whose plot a genetic act or claim drives (without","a stand-alone episode whose plot an act of a field, or a claim about it, drives (without"),
         ("An episode whose genetic plot is a move","An episode whose plot on the field is a move")]: t=one(t,a,b)
        t=one(t,"**Your series ({N}):**\n{WORKS}\n","**Your series ({N}), with the fields that drive each:**\n{WORKS}\n")
    if n=="scope":
        t=one(t,"in which groups, how relevant its genetics is to the plot, and which side it takes on nature versus nurture.","which fields its story has, whether each drives the story or is only in the background, and, for genetics, in which groups, how relevant it is to the plot, and which side the work takes on nature versus nurture.")
        t=t.replace("`docs/agent_docs/scope_check.md`","`runs/medical/sheets/scope_check.md`")
    if n=="enrich": t=t.replace("`docs/agent_docs/enrich_dossiers.md`","`runs/medical/sheets/enrich_dossiers.md`")
    (D/f.name).write_text(t)
