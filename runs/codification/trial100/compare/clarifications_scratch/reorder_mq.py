"""Move MQ12 (3 works) before MQ10 and MQ11 (2 works each); renumber and remap references."""
import re, sys
path = sys.argv[1]
t = open(path).read()
head, rest = t.split("### MQ1. ", 1)
rest = "### MQ1. " + rest
body, tail = rest.split("---\n\n## Part 3.", 1)
blocks = re.split(r"(?m)^(?=### MQ\d+\. )", body)
blocks = [b for b in blocks if b]
num = lambda b: int(re.match(r"### MQ(\d+)\.", b).group(1))
order = [1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 10, 11, 13, 14, 15, 16]
byn = {num(b): b for b in blocks}
mapping = {old: new for new, old in enumerate(order, 1)}
newbody = "".join(re.sub(r"^### MQ\d+\.", f"### MQ{mapping[o]}.", byn[o], count=1) for o in order)
full = head + newbody + "---\n\n## Part 3." + tail
full = re.sub(r"method question (\d+)", lambda m: f"method question {mapping[int(m.group(1))]}", full)
open(path, "w").write(full)
