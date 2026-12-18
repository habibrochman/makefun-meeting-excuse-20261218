"""The Funniest Excuse for Missing a Meeting.

Chosen line: hiding from one coworker escalates until even the
meeting cannot find the speaker. Fresh versus the saturated
calendar/reminder, shower-rehearsal and attended-in-my-head field
(357 sampled lines, zero shared 4-grams). Gate: one English
sentence, at most 20 words and 150 characters.
"""

import os

LINE = (
    "Sorry, I hid from one coworker so successfully "
    "that even the meeting couldn't find me."
)

assert 1 <= len(LINE.split()) <= 20, len(LINE.split())
assert 1 <= len(LINE) <= 150, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE
assert LINE.endswith("find me.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
