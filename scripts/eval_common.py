"""Title-level summaries derived from a rating's list of practitioners (rubric v5).

Raters may name practitioners differently, so ratings are compared on these
derived values rather than on the raw list. They are also what the website
reports ("in how many titles is there a villainous geneticist?").
"""


def framing_category(framings: set[str]) -> str:
    """One category per title, from the framings of its practitioners."""
    hero, villain = "hero" in framings, "villain" in framings
    if not framings:
        return "none"
    if hero and villain:
        return "heroes_and_villains"
    if villain:
        return "villains"
    if hero:
        return "heroes"
    return "ambivalent_or_neutral"


def people_category(framings: set[str]) -> str:
    """Simplified for the main page: heroes only, villains only, or other (ambivalent, neutral, or both)."""
    if not framings:
        return "none"
    if framings == {"hero"}:
        return "heroes"
    if framings == {"villain"}:
        return "villains"
    return "other"


def aims_category(valences: set[str]) -> str:
    """Do the practitioners' aims help or harm? helps / harms / both / neither / none."""
    if not valences:
        return "none"
    pos, neg = "positive" in valences, "negative" in valences
    if "mixed" in valences or (pos and neg):
        return "both"
    if pos:
        return "helps"
    if neg:
        return "harms"
    return "neither"


def derive(rating: dict) -> dict:
    """Add derived fields (each shaped like a rated field: {"value", "rationale"}) to one title's rating."""
    pr = rating.get("practitioners", [])
    if isinstance(pr, dict):  # stored form {"value": [...], ...}
        pr = pr.get("value", [])
    rationale = " | ".join(f"{p['name']}: {p['rationale']}" for p in pr)
    framings = {p["framing"] for p in pr}
    valences = {p["purpose_valence"] for p in pr}
    outcome = rating.get("intervention_outcome")
    outcome = outcome.get("value") if isinstance(outcome, dict) else None
    out = dict(rating)
    out.update({
        # Does the genetics cause some harm? Any negative consequence counts (outcome negative or mixed).
        "harm_present": {"value": {"negative": "yes", "mixed": "yes", "positive": "no", "neutral": "no"}.get(outcome, "none"),
                         "rationale": rationale},
        "framing_category": {"value": framing_category(framings), "rationale": rationale},
        "people_category": {"value": people_category(framings), "rationale": rationale},
        "aims_category": {"value": aims_category(valences), "rationale": rationale},
        "has_villain": {"value": "yes" if "villain" in framings else "no", "rationale": rationale},
        "villain_present": {"value": ("yes" if "villain" in framings else "no") if framings else "none",
                            "rationale": rationale},
        "has_hero": {"value": "yes" if "hero" in framings else "no", "rationale": rationale},
        "framing_set": {"value": sorted(framings), "rationale": rationale},
        "valence_set": {"value": sorted(valences), "rationale": rationale},
        "purpose_set": {"value": sorted({x for p in pr for x in p["research_purpose"]}), "rationale": rationale},
        "affiliation_set": {"value": sorted({x for p in pr for x in p["affiliation"]}), "rationale": rationale},
    })
    return out


def derive_all(ratings: dict) -> dict:
    return {imdb_id: derive(r) for imdb_id, r in ratings.items()}
