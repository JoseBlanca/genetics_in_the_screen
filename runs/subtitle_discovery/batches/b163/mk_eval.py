import json
E={
"tt0568031":{
 "practitioners":[{"name":"Dr. Jing-Mei Chen","role":"deployer","research_purpose":["benevolent"],"purpose_valence":"positive","framing":"hero","affiliation":["medical"],
   "rationale":"Chen identifies Kenny's MCAD deficiency, arranges the genetics consult and campaigns for newborn genetic testing so other children are caught in time; the episode stages her as the patient's advocate against Romano's cost-cutting and has the mother endorse her petition."}],
 "intervention_outcome":{"value":"positive","rationale":"The genetic diagnosis explains Kenny's seizure, leads to his baby sister being tested and to a petition for expanded newborn screening; the harm in the story comes from the test not having been done at birth."},
 "overall_portrayal":{"value":"positive","rationale":"Genetic screening is presented as cheap, preventive medicine whose absence cost a child dearly; the only opposition is Romano's budget argument, which the storyline overrides."},
 "themes":["genetic_disease","genetic_testing"],"confidence":"medium",
 "sources":["https://en.wikipedia.org/wiki/ER_(season_6)","https://nl.wikipedia.org/wiki/Loose_Ends_%28ER%29"],"amendments":[]},
"tt0568151":{
 "practitioners":[{"name":"Dr. Jing-Mei Chen (with the ER doctors and the referred geneticist)","role":"creator","research_purpose":["benevolent"],"purpose_valence":"positive","framing":"ambivalent","affiliation":["medical"],
   "rationale":"The doctors diagnose Terry's Huntington's disease, explain its inheritance and refer him to a geneticist; Chen then wants to tell his daughter of her 50% risk against his wishes, and Greene stops her because Jo is not her patient, so her well-meant push is shown as going too far."}],
 "intervention_outcome":{"value":"mixed","rationale":"The diagnosis explains Terry's behaviour and his father's suicide, but the predictive knowledge becomes a burden: Terry hides it and his daughter remains unaware of her risk as she prepares to marry."},
 "overall_portrayal":{"value":"mixed","rationale":"The episode weighs the value of genetic knowledge ('she can make different choices') against its cost ('might not have a life') and leaves the question open, with the doctors shown as competent and caring."},
 "themes":["genetic_disease","genetic_testing","heredity"],"confidence":"medium",
 "sources":["https://en.wikipedia.org/wiki/ER_(season_6)","https://nl.wikipedia.org/wiki/Viable_Options"],"amendments":[]},
"tt0619702":{
 "practitioners":[{"name":"The head of the Scandinavian institute and his team","role":"creator","research_purpose":["curiosity","benevolent"],"purpose_valence":"mixed","framing":"ambivalent","affiliation":["academia"],
   "rationale":"They saved embryos from a bombed IVF laboratory but made them 'test subjects', altering their genes to create humans fit for interstellar travel; he is proud of Ruri as 'superior to other human beings' and dismisses the dead children as 'failures', yet Ruri thanks him for her life, so the episode neither condemns nor endorses him."}],
 "intervention_outcome":{"value":"mixed","rationale":"Ruri, gifted and alive, is one of 'the few successes', but most of the engineered children failed, the method was banned and the institute is in ruins."},
 "overall_portrayal":{"value":"mixed","rationale":"Genetic enhancement is shown as an unethical, banned experiment with many failures and a cold, isolated upbringing, while its one success is the series' beloved Ruri, who owes it her existence; the tone is melancholic rather than condemning."},
 "themes":["genetic_engineering","human_enhancement","human_experimentation"],"confidence":"low",
 "sources":["https://en.wikipedia.org/wiki/List_of_Martian_Successor_Nadesico_episodes","https://www.themoviedb.org/tv/35544-martian-successor-nadesico/season/1","https://en.wikipedia.org/wiki/Martian_Successor_Nadesico"],"amendments":[]}
}
json.dump(E,open("evaluation.json","w"),ensure_ascii=False,indent=1)
