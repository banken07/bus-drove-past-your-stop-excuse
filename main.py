"""One-sentence excuse spoken by the bus that drove past your stop.

Writes the single sentence to /output/entry.txt for the make.fun bounty.
"""

import os

LINE = "I saw you waving at 7:42, but I was 11 minutes late with 63 people aboard and a man eating tuna by the door, so I took your wave as a good-luck send-off instead of a stop request."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
