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


def derive(rating: dict) -> dict:
    """Add derived fields (each shaped like a rated field: {"value", "rationale"}) to one title's rating."""
    pr = rating.get("practitioners", [])
    if isinstance(pr, dict):  # stored form {"value": [...], ...}
        pr = pr.get("value", [])
    rationale = " | ".join(f"{p['name']}: {p['rationale']}" for p in pr)
    framings = {p["framing"] for p in pr}
    valences = {p["purpose_valence"] for p in pr}
    out = dict(rating)
    out.update({
        "framing_category": {"value": framing_category(framings), "rationale": rationale},
        "has_villain": {"value": "yes" if "villain" in framings else "no", "rationale": rationale},
        "has_hero": {"value": "yes" if "hero" in framings else "no", "rationale": rationale},
        "framing_set": {"value": sorted(framings), "rationale": rationale},
        "valence_set": {"value": sorted(valences), "rationale": rationale},
        "purpose_set": {"value": sorted({x for p in pr for x in p["research_purpose"]}), "rationale": rationale},
        "affiliation_set": {"value": sorted({x for p in pr for x in p["affiliation"]}), "rationale": rationale},
    })
    return out


def derive_all(ratings: dict) -> dict:
    return {imdb_id: derive(r) for imdb_id, r in ratings.items()}
