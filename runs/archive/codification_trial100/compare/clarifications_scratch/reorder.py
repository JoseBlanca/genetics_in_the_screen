"""Fix work counts in clarification headings, sort part 1 by works touched, renumber, remap references."""
import re, sys
path = sys.argv[1]
text = open(path).read()
fix = {2: 13, 3: 12, 4: 12, 9: 8, 11: 6, 20: 5}
head, rest = text.split("## Part 1.", 1)
part1, tail = rest.split("---\n\n## Part 2.", 1)
intro, *blocks = re.split(r"(?m)^(?=### \d+\. )", part1)
items = []
for b in blocks:
    n = int(re.match(r"### (\d+)\.", b).group(1))
    if n in fix:
        b = re.sub(r"\((\d+) works?\)", f"({fix[n]} works)", b, count=1)
    m = re.search(r"\((\d+) works?", b.splitlines()[0])
    items.append((n, int(m.group(1)), b))
items_sorted = sorted(items, key=lambda t: -t[1])
mapping = {old: new for new, (old, _, _) in enumerate(items_sorted, 1)}
out = []
for new, (old, k, b) in enumerate(items_sorted, 1):
    out.append(re.sub(r"^### \d+\.", f"### {new}.", b, count=1))
part1_new = intro + "".join(out)
full = head + "## Part 1." + part1_new + "---\n\n## Part 2." + tail
full = re.sub(r"clarification (\d+)", lambda m: f"clarification {mapping[int(m.group(1))]}", full)
open(path, "w").write(full)
for old, new in sorted(mapping.items()):
    print(old, "->", new)
