"""Three-Word Production Outage Alert entry.

Writes one line to /output/entry.txt: a three-word production outage
alert followed by a brief parenthetical reason.
"""

import os

ALERT = "Traffic Killed Prod (60% was our health checks retrying)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALERT)


if __name__ == "__main__":
    main()
