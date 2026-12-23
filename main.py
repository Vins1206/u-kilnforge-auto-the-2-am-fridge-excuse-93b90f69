"""Write the 2 AM fridge excuse to /output/entry.txt."""

import os

LINE = "I'm a fridge, not a bouncer; at 2 AM, everyone knows the password."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
