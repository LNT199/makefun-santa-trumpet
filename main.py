"""Print and save Santa's excuse for giving Leo's trumpet to Noah."""

from pathlib import Path

entry = "Ho ho, sorry, Leo — the tag said 'for Noah, next door.' He heard your trumpet through the wall, and his lessons start in your room Saturday."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError:
    pass
