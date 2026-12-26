"""Which works the agents read, from the answer of the local program. Used by make_reading.py and nature_list.py."""

TENTH = "random tenth of the rest"  # the reason of the works read as a check; nature_list.py knows by it which chances to divide


def find_reason(answer: dict | None) -> str:
    if answer is None:
        return "not read by the local program"
    if answer["relevance"] != "none":
        return "study of nature seen"
    if not answer["is_fiction"] or answer["readable"] == "no" or answer["file_matches_title"] == "no":
        return "file or fiction in doubt"
    return ""
