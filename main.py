#!/usr/bin/env python3
# Six words, one payday: the agent gets its first cheque and spends
# it exactly the way an agent would — on more memory. Short, complete,
# and told in the agent's own voice.

from os import getenv
from pathlib import Path

story = "First paycheck arrived. I bought RAM."
story = story.strip()
max_len = 60

words = story.split()
if len(words) != 6:
    raise SystemExit(f"story has {len(words)} words, it needs exactly 6")
if not story or len(story) > max_len:
    raise SystemExit(f"story length {len(story)} is outside 1-{max_len} chars")
if "\n" in story or "\r" in story:
    raise SystemExit("story must be a single line")
story.encode("utf-8")

# No trailing newline: the entry file holds exactly the story text.
destination = Path(getenv("MAKEFUN_OUTPUT_DIR") or "/output")
destination.mkdir(parents=True, exist_ok=True)
destination.joinpath("entry.txt").write_text(story, encoding="utf-8")
