"""Is the "same aims" row of panel.svg the work of one aim? The shares inside each aim, and without the small one."""

from adjust import compare
from cross import count_shares, read_cases

cases = read_cases()
print(count_shares(cases[cases["deed"].isin(["create", "alter"])], ["aim", "deed"]).to_string(index=False))
print(compare(cases[cases["aim"] != "child_or_copy"], "alter", [], "framing"))
print(compare(cases[cases["aim"] != "child_or_copy"], "alter", ["aim"], "framing"))
