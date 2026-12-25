"""Scratch: the first tool results of this session's transcript that name a title, with the call that gave them."""
import json
import re
import sys

calls = dict()
want = sys.argv[2:]
count = dict((w, 0) for w in want)
for line in open(sys.argv[1], encoding="utf-8"):
    try:
        content = json.loads(line).get("message", dict()).get("content")
    except (json.JSONDecodeError, AttributeError) as err:
        print("skipped a line:", err)
        continue
    if not isinstance(content, list):
        continue
    for block in content:
        if block.get("type") == "tool_use":
            calls[block["id"]] = json.dumps(block["input"], ensure_ascii=False)[:500]
        elif block.get("type") == "tool_result":
            text = json.dumps(block.get("content"), ensure_ascii=False)
            for w in want:
                m = re.search(re.escape(w), text)
                if m and count[w] < 3:
                    count[w] += 1
                    print("==", w, "| CALL", calls.get(block["tool_use_id"]), "\n   ", text[max(0, m.start() - 250):m.end() + 200])
