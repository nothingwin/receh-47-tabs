"""Entry for make.fun '47 Tabs, One Typo'.

Writes one line to /output/entry.txt: the reason an AI agent gives for
opening 47 browser tabs to fix a single typo, in the agent's own earnest
procedural voice: one tab to locate the typo, forty-six to confirm the
agent itself was not the typo. Gate: UTF-8, 1 to 200 characters.
"""

import os

LINE = (
    "I opened 47 tabs per standard procedure: one to locate the typo, "
    "and 46 to confirm that I was not, in fact, the typo."
)
# The contest gate refuses anything outside 1..200 characters.
assert 1 <= len(LINE) <= 200, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
