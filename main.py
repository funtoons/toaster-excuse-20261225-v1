import os

# One petty grudge, concrete numbers, reversal saved for the last beat:
# the burnt slice is reframed as joining its predecessors in the tray.
LINE = (
    "You haven't emptied my crumb tray in 19 days, so I sent today's "
    "slice to join the last 40 \u2014 it wasn't burnt, it was a family reunion."
)

assert 1 <= len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
