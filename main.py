"""Write the robots-moved-in one-liner to /output/entry.txt.

Candidates considered, all under the 240-character gate:

1. The fridge texts me grocery lists with better handwriting than
   my life choices.
2. My smart kettle boils at 6 a.m. and judges me in steam.
3. The robots did not take over; they started a group chat about
   me and the thermostat is admin.
4. My doorbell recognises everyone except me, so I knock on my
   own house like a polite burglar.
5. The washing machine folds nothing, judges everything, and
   somehow knows about the red sock.
6. My car drives itself to work; I am cargo with a calendar.
7. The robot vacuum named the cat Obstacle 1 and negotiates.
8. My robot vacuum leaves piles of dust like evidence.

The winner is the quietest takeover imaginable: no rebellion, no
speeches, just a small machine building a case against its owner
one dust pile at a time. The trial image is the fresh twist, and
the bedroom door makes it feel uncomfortably personal.
"""

import os

LINE = (
    "Every morning my robot vacuum leaves a little pile of dust "
    "by my bedroom door, like it's presenting evidence at my trial."
)


def main():
    assert 1 <= len(LINE) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
