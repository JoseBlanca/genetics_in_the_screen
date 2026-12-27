"""The table of the harms each story shows: genetics, treating patients and medical research (the curator, 2026-12-27).

The stories and the acts of their field are those of `code/research_storylines.py` (its heading says which): every rated
storyline of genetics, and the medical works judged by the activity they were listed for, treating (the field
`medical`) or research (`medical_research`). The acts of the field that were stopped are not among its own; in a series
coded in units, each unit has only its own acts and what they caused in it.

A story shows a harm (a domain of the sheets' outcomes, valence `harm`) when somebody has it, once however many have it:

- `by_own_acts`: in the acts of the field themselves;
- `in_all`: in them or in what they caused, however far down the chain (`caused_by`). In treating, without what nobody
  does or orders among what followed (the illness treated, a complication, an accident): what comes from a natural
  cause that the doctor tries to fix is no harm of the doctor's (the curator, 2026-12-27; accidents and complications
  by the session, as nobody does them either). What somebody does after them still counts, and an act whose doer the
  story does not tell counts as somebody's. A germ coded as the doer counts too: on 2026-12-27 the only one is a virus
  made as a cure. In genetics and medical research what nobody does counts: it comes from what was made or tried (a
  clone that dies early, a laboratory that burns), but for a brother's cancer in ReGenesis (Mick), which changes no bar;
- `without_made_beings`: the same, without the beings these acts made and do not use;
- `by_research`: in the acts that are themselves research and what they caused; `not_applicable` where there are none;
- `without_stopped_acts`: as `in_all`, without the outcomes of the acts that were stopped. They count in `in_all` when
  the field's acts caused them: some are real (care refused, and the death), some only threatened;
- `without_nobodys_acts`: as `in_all`, without the outcomes of the acts nobody does or orders in any field;
- `with_nobodys_acts`: as `in_all`, with them in every field, treating too.

`not_stated` lists the kinds of harm that some outcome in these acts leaves open and the story does not show otherwise;
they are read as no harm.

Each lists the harms joined with `|`, or `none`; `not_applicable` in all where nobody practises the field (`practised`).

Reads what `code/research_storylines.py` reads. Writes one CSV, a row per story of each field: genetics, treating and
medical research, each sorted by work and storyline.

Run: uv run code/story_harms.py --tables DIR --medicine FILE --out FILE [--codings DIR] [--medical-codings DIR]
"""

import argparse
import csv
from collections import Counter
from collections.abc import Callable, Iterable, Sequence
from collections.abc import Set as AbstractSet
from dataclasses import astuple, dataclass, fields
from pathlib import Path

import research_storylines as R

# How the table names each field of the storylines: treating is `medical` in the codings.
_NAMES = frozendict(
    {R.GENETICS: "genetics", R.FIELD_OF["treating"]: "treating", R.MEDICAL: "medical_research"}
)


@dataclass(frozen=True, slots=True, kw_only=True)
class Row:
    field: str
    imdb_id: str
    unit: str
    title: str
    portrayal: str
    practised: str
    research: str
    by_own_acts: str
    in_all: str
    without_made_beings: str
    by_research: str
    without_stopped_acts: str
    without_nobodys_acts: str
    with_nobodys_acts: str
    not_stated: str


def _find_domains(acts: Iterable[R.Act], valence: str, left_out: AbstractSet[str]) -> frozenset[str]:
    """The domains with an outcome of this valence in these acts, but for the participants left out."""
    return frozenset(
        domain
        for act in acts
        for patient in act.patients
        if patient.participant not in left_out
        for domain, found in patient.outcomes
        if found == valence
    )


def _format_domains(domains: AbstractSet[str]) -> str:
    return "|".join(sorted(domains)) or "none"


def make_row(storyline: R.Storyline) -> Row:
    acts, own, research = storyline.acts, storyline.own, storyline.research
    no_participants: frozenset[str] = frozenset()
    linked = own | R.find_effects(acts, own)
    without_doer = frozenset(act.order for act in acts if not act.doers)
    in_all = linked - (without_doer - own) if storyline.field == R.FIELD_OF["treating"] else linked
    by_research = research | R.find_effects(acts, research)

    def format_harms(is_kept: Callable[[R.Act], bool], left_out: AbstractSet[str] = no_participants) -> str:
        kept = [act for act in acts if is_kept(act)]
        return _format_domains(_find_domains(kept, "harm", left_out)) if own else R.NA

    of_story = [act for act in acts if act.order in in_all]
    open_domains = _find_domains(of_story, "not_stated", no_participants) - _find_domains(
        of_story, "harm", no_participants
    )
    return Row(
        field=_NAMES[storyline.field],
        imdb_id=storyline.imdb_id,
        unit=storyline.unit,
        title=storyline.title,
        portrayal=storyline.portrayal,
        practised=R.YES if own else R.NO,
        research=R.YES if research else R.NO,
        by_own_acts=format_harms(lambda act: act.order in own),
        in_all=format_harms(lambda act: act.order in in_all),
        without_made_beings=format_harms(lambda act: act.order in in_all, R.find_made(acts, own)),
        by_research=format_harms(lambda act: act.order in by_research) if research else R.NA,
        without_stopped_acts=format_harms(lambda act: act.order in in_all and act.happened),
        without_nobodys_acts=format_harms(lambda act: act.order in in_all - without_doer),
        with_nobodys_acts=format_harms(lambda act: act.order in linked),
        not_stated=_format_domains(open_domains) if own else R.NA,
    )


def write_rows(rows: Sequence[Row], path: Path) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow([field.name for field in fields(Row)])
        writer.writerows(astuple(row) for row in rows)


def run(tables: Path, medicine: Path, codings: Path, medical_codings: Path, out: Path) -> None:
    storylines = (
        *R.read_genetics_storylines(tables, codings),
        *R.read_medical_storylines(medicine, medical_codings, "treating"),
        *R.read_medical_storylines(medicine, medical_codings, "research"),
    )
    rows = tuple(make_row(storyline) for storyline in storylines)
    write_rows(rows, out)
    print(f"{len(rows)} rows: {dict(sorted(Counter((row.field, row.practised) for row in rows).items()))}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--tables", type=Path, required=True)
    parser.add_argument("--medicine", type=Path, required=True)
    parser.add_argument("--codings", type=Path, default=R.CODINGS)
    parser.add_argument("--medical-codings", type=Path, default=R.MEDICAL_CODINGS)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.tables, args.medicine, args.codings, args.medical_codings, args.out)


if __name__ == "__main__":
    main()
