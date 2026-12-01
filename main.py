#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line: the phone's own last words as its battery hits 1%.
Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

# The phone's last words: a confession. Phones famously linger at 1%
# far longer than they should — here the phone admits it only stayed
# alive to watch its owner panic. Fresh angle: no begging the charger,
# no promise to be good next time — a spiteful little goodbye from a
# device that knew exactly what it was doing.
LINE = "Confession: I've been at 1% for an hour. I only stayed to watch you panic."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Empty only the directory's contents, never the directory itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
