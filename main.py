"""Write one short letter to a friend after a first crypto mistake."""

import os

LETTER = (
    "Dear friend,\n\n"
    "I know that silence after you press send, when your stomach drops "
    "before your brain catches up.\n\n"
    "My first time, I sent $86 on the wrong network at 1:47 a.m. and "
    "refreshed the explorer thirty times, like the page might change its "
    "mind. It never did. I sat on the kitchen floor feeling like the "
    "dumbest person alive.\n\n"
    "You are not. You just learned the rule nobody says kindly: there is "
    "no undo button here, so being slow is not fear. It is the whole "
    "skill. Address, network, a small test first. Boring, every time.\n\n"
    "Everyone good at this has a kitchen floor story. Yours just arrived. "
    "Keep going, smaller and slower. Text me before the next send; we "
    "will be bored together."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LETTER)


if __name__ == "__main__":
    main()
