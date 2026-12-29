"""The fields of a story (genetics, assisted reproduction, medicine, the mind, animals, the study of nature and its
applied knowledge) and which of
them drive it. Their definitions are in `runs/shared/sheets/facts.md` §2.1 and `scope_check.md` §2-3;
the validator, the deriver, the warnings check and the driver read them here."""

import enum
from collections.abc import Iterable, Mapping, Sequence
from typing import Any


class Field(enum.StrEnum):
    """In the order in which they are listed everywhere."""

    GENETIC = "genetic"
    REPRODUCTIVE = "reproductive"
    MEDICAL = "medical"  # treating people
    MEDICAL_RESEARCH = "medical_research"  # judged apart from treating (the curator, 2026-12-26)
    PSYCHIATRIC = "psychiatric"
    PSYCHOLOGICAL = "psychological"
    MIND_NOT_STATED = "mind_not_stated"
    VETERINARY = "veterinary"
    NATURE_STUDY = "nature_study"  # the naturalists (the curator, 2026-12-25)
    NATURE_PRACTICE = "nature_practice"  # applied knowledge of nature (the curator, 2026-12-28)


class Relevance(enum.StrEnum):
    """How relevant a field is to the plot. It drives the story when it is central or relevant."""

    CENTRAL = "central"
    RELEVANT = "relevant"
    MENTION = "mention"


FIELDS = tuple(str(field) for field in Field)
NO_FIELD = "none"
RECORD_KEYS = ("field", "relevance", "identification")


def check_field_record(record: object, where: str) -> tuple[str, ...]:
    """Every error in one record of a `fields` list (its unit apart)."""
    if not isinstance(record, dict):
        return (f"{where}: not an object",)
    missing = [key for key in RECORD_KEYS if key not in record]
    if missing:
        return (f"{where}: missing {', '.join(missing)}",)
    field, relevance, identification = (record[key] for key in RECORD_KEYS)
    errors = []
    if field not in FIELDS:
        errors.append(f"{where}: field {field!r} is not a field")
    if relevance not in tuple(Relevance):
        errors.append(f"{where}: relevance {relevance!r} is not central, relevant or mention")
    if identification not in ("yes", "no"):
        errors.append(f"{where}: identification {identification!r} is not yes or no")
    if identification == "yes" and field != Field.GENETIC:
        errors.append(f"{where}: identification yes is only for genetic")
    return tuple(errors)


def sort_fields(fields: Iterable[str]) -> tuple[str, ...]:
    """Each field once, in the order of `Field`."""
    given = set(fields)
    return tuple(field for field in FIELDS if field in given)


def check_field_names(names: Sequence[str]) -> tuple[str, ...]:
    """What is wrong with a list of fields written in one slot, apart from names that are no field: a field
    written twice would be counted twice."""
    errors = []
    if len(names) != len(set(names)):
        errors.append("a field written twice")
    if NO_FIELD in names and len(set(names)) > 1:
        errors.append("field none stands alone")
    return tuple(errors)


def get_facet_items(value: object) -> tuple[tuple[str, str, object], ...]:
    """A context facet as (field, society, value); an empty text where the item does not say which."""
    if not isinstance(value, list):
        return (("", "", value),)
    return tuple(
        (str(item.get("field", "")), str(item.get("society", "")), item.get("value"))
        for item in value
        if isinstance(item, dict)
    )


def pair_facets(first: object, second: object) -> tuple[tuple[str, str, object, object], ...]:
    """The values of two context facets that speak of the same field and society, as (field, society, first,
    second). One given for no field or no society in particular speaks of all of them."""
    return tuple(
        (field or other_field, society or other_society, value, other_value)
        for field, society, value in get_facet_items(first)
        for other_field, other_society, other_value in get_facet_items(second)
        if (not field or not other_field or field == other_field)
        and (not society or not other_society or society == other_society)
    )


def is_driving(record: Mapping[str, Any]) -> bool:
    return record["relevance"] in (Relevance.CENTRAL, Relevance.RELEVANT)


def list_driving_fields(facts: Mapping[str, Any], unit: str) -> tuple[str, ...]:
    """The fields that drive the story of a unit of a fact coding (`not_applicable`: the whole work)."""
    return sort_fields(
        record["field"] for record in facts["fields"] if record["unit"] == unit and is_driving(record)
    )


def format_fields(records: Iterable[Mapping[str, str]]) -> str:
    """The fields as the prompts list them; `none` when there are none."""
    by_field = {record["field"]: record for record in records}
    texts = []
    for field in sort_fields(by_field):
        record = by_field[field]
        identification = "; identification: yes" if record["identification"] == "yes" else ""
        texts.append(f"{field} ({record['relevance']}{identification})")
    return ", ".join(texts) or NO_FIELD
