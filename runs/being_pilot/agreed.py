"""Follow-up counts, chosen after seeing the answers (not in design.md): agreement without the empty answers, and use and escape by kind of being where both coders agree.
Writes agreed.txt. Run after compare.py: uv run runs/being_pilot/agreed.py"""
import pandas as pd
from compare import HERE, kappa

u = pd.read_csv(HERE / "use_and_escape.csv", keep_default_na=False)
d = pd.read_csv(HERE / "disagreements.csv", keep_default_na=False)
a = pd.read_csv(HERE / "agreement.csv", keep_default_na=False)
u["who"] = [("animal, " + ("person's mind" if m == "person" else "no person's mind")) if k == "animal" else k for k, m in zip(u.kind_1, u.mind_coded_before, strict=True)]
out = [f"beings {len(u)} in {u.imdb_id.nunique()} works; by first coder's kind:\n{u.who.value_counts().to_string()}"]
both = u[(u.out_of_control_1 == "yes") & (u.out_of_control_2 == "yes")]
same, k = kappa(list(zip(both.shown_as_1, both.shown_as_2, strict=True)))
out.append(f"view of the escape, only beings both call out of control: {len(both)} beings, same {same:.2f}, kappa {k:.2f}")
for f in ("knows_itself",):
    x = u[(u[f + "_1"] != "not_shown") & (u[f + "_2"] != "not_shown")]
    out.append(f"{f}: both give an answer other than not_shown in {len(x)} of {len(u)}; among coded persons {len(x[x.mind_coded_before == 'person'])} of {(u.mind_coded_before == 'person').sum()}")
for f in ("made_to_be_used", "used", "by_the_work"):
    s = u[u[f + "_1"] == u[f + "_2"]]
    t = pd.crosstab(s.who, s[f + "_1"])
    out.append(f"{f}, both coders the same ({len(s)} beings)\n{t.to_string()}")
s = both[both.shown_as_1 == both.shown_as_2]
for by in ("who", "by_the_work_1", "mind_coded_before"):
    n = s.groupby(by).imdb_id.nunique().rename("works")
    out.append(f"escape shown as, both the same ({len(s)} beings), by {by}\n{pd.crosstab(s[by], s.shown_as_1).join(n).to_string()}")
use = (u.used_1.isin(["yes", "attempted"])) & (u.used_2.isin(["yes", "attempted"]))
out.append(f"used or attempted by both coders, by use in the coded facts\n{pd.crosstab(u.use_in_facts, use).to_string()}")
w = pd.read_csv(HERE / "wording_works.csv", keep_default_na=False)
q = w.wpeople + w.wbeings
out.append(f"ownership warning: settled yes {(w.in_the_settled_coding == 'True').sum() if w.in_the_settled_coding.dtype == object else w.in_the_settled_coding.sum()}, all four yes {(q == 4).sum()}, any yes {(q > 0).sum()}\n{pd.crosstab(w.in_the_settled_coding, q).to_string()}")
out.append(a.drop(columns="answers").round(2).to_string(index=False))
out.append(d.question.value_counts().to_string())
text = "\n\n".join(out)
(HERE / "agreed.txt").write_text(text + "\n", encoding="utf-8")
print(text)
