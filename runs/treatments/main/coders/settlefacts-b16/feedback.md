# What the sheet does not settle (settlefacts-b16)

- **Tissue from a dead donor** (The Eye). `implied_donor` is for donors the files never mention. When the donor is known and died for other reasons, the sheet does not say whether her agreement matters. I coded `nobody`: she loses nothing.
- **A blood sample taken from a prisoner** (Star Trek Into Darkness). An ordinary gift of blood does not count, but the sheet does not say whether a sample used without asking is a loss. I coded `taken`.
- **Forced work on one remedy that leads to another** (The Fortress). Esther is forced to work on a vaccine that is never told to be given, so the vaccine is not entered; the medicine that works comes from a sample she sends of her own will. Her loss of liberty is then entered nowhere.
- **Kidnapping the donor herself** (Species: The Awakening). `pay_supply` and `pay_crime` both fit. I entered both; the sheet should say whether one loss may go in two slots.
- **A first session held and the rest refused** (Episode #1.1). `given` could be `yes` or `refused`, and `stance` changes with it (`agreed` or `against_will`). I coded `yes`.
- **Diagnostic operations** (One Out of Two). The sheet does not say whether a biopsy is part of a treatment. I kept it with the drugs, as one course of care.
- **Surviving the moment** (One Out of Two). A patient wakes after emergency surgery and his later fate is not told. I coded `benefit` = `yes` and `lasts` = `not_told`.
- **`genetic` with `medical`**: coders differ on whether to give both (The Fortress, Star Trek). "Any other care" seems to exclude it; an explicit line would help.
