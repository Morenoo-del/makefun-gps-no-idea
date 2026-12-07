"""Entry for make.fun bounty: The GPS Has No Idea Where You Are.

Writes exactly one joke line, spoken in the voice of a GPS unit to a
driver who is completely lost, to /output/entry.txt.

The joke: a calm, cheerful navigation instruction that confidently
sends the driver into a river, because it is the fastest route.

The program is fully deterministic: the line is a hard-coded constant
and the output is written the same way every run, so both grader runs
produce byte-identical output. Standard library only, no network, no
randomness, no time or environment dependence.
"""

import os

# One spoken GPS line. Kept well inside the gate (1-200 characters).
JOKE = "In 200 metres, turn left into the river. It is the fastest route to your destination."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
