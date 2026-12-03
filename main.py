"""The One Percent Excuse.

A laptop, down to its last one percent of battery, spends it on the
one thing that matters: a proper goodbye. The program writes that
single line to /output/entry.txt for the judge.
"""

import os

LINE = "I saved my last one percent just to say goodbye \u2014 the other ninety-nine went to your forty-seven tabs."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
