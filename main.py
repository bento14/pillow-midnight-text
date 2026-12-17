"""Your Pillow Texts You at Midnight (make.fun).

Writes the single-line pillow text to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, ending with a period.

Chosen from 25 candidates (copywriter: winners hide in 15-25)
with a sliced rubric per judge criterion (midnight-pillow
premise, funny first, pillow voice, twist speed, freshness)
and a 5-pass edit. The joke: only the pillow hears the
face-down rehearsal of tomorrow's argument, and it already
knows the sleeper wins that argument in the shower.
"""

import os

# Second editing pass (thinking_revised): read aloud, cut
# "because", the repeated "argument" and "every time" (108 ->
# 78 chars). The semicolon keeps one text-message breath and
# "shower" lands as the last beat before the closing period.
LINE = (
    "Stop rehearsing tomorrow's argument into me; "
    "you already win it in the shower."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
