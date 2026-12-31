# Feedback: timing-b07-c1

- **`which`, several acts.** "The act the story gives most weight" decided nearly everything else. Hard for tt20565150 `AL` (rooftop hostage-taking or final escape), tt0390708 `MR` (flight to kill Sneak or final return to the crew), tt10483250 `CH` (giving up the mission or the suicide attempt), tt1659343 `JD` (freed from the government or deserting Deveraux) and tt0158772 `PI` (Ritsu's vow or the last three pilots' disobedience). A rule for ties (first, or last?) would help.
- **`which`, two controllers.** Some beings leave one controller for another: tt1659343 `JD`, tt0390708 `AM` and `MR`. The sheet does not say which break counts.
- **`which`, small acts.** tt0390708 `MI` only refuses one order. I coded it, but the threshold for `none` is not given.
- **`harm_innocents`, harm in the act.** The field asks about "after". When innocents are hurt during the act itself (tt20565150 `AL`), the wound shows only in `danger_at`.
- **`harm_responsible`, legal arrest.** I counted arrest on the being's evidence as capture or ruin (tt10483250, all three beings).
- **`harm_responsible`, who is responsible.** Unclear for a dead maker who lives on in the being (tt0158772 `MA`), for the one who exiled it (tt0084726), and for a guard (tt12809988).
- **`harm_responsible_when`, when the harm is `not_shown`.** The sheet gives `not_applicable` for "no such harm", so I first wrote `not_shown` where the harm itself was `not_shown` (tt0158772 `YU`, tt1659343 `JD`). The format check wants `not_applicable` there too; I changed both. `harm_responsible` stays `not_shown`. The sheet could say this.
- **Groups.** "Answered as a whole" is hard when only some members act (tt12809988 `HY`, tt0158772 `PI`) or when the files tell only of the leader (tt0084726 `FO`).
- **Views.** The files seldom say how a moment is framed. When the act comes at the end of the story, the two views rest on the same evidence (tt20565150 `BE` and `TA`, tt0390708 `MR`). The line between `not_shown` and an approval inferred from who is hero and who is villain was the most frequent forced choice (tt0466391, tt0102800, tt1659343).
- **`view_changes_with`.** It must be `none` when one view is `not_shown`, so a likely change is lost (tt20565150 `AL`); I put it in `doubts`.
