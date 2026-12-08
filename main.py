"""Write the Hundred-Play Pitch Jam entry to /output/entry.txt.

Pure stdlib. The pitch is exactly 4 lines, 401 characters, 72 words.
"""

import os

PITCH = """Echo Cartographer
You map a dungeon that only exists while you make noise \u2014 silence erases the floor beneath you.
In the first 30 seconds you clap once, a corridor blooms from the echo, and you sprint down it to grab the tuning fork before the sound fades.
Every shout, stomp, and dropped coin remixes the map's geometry, so no two runs share a single room and your noisiest mistakes become shortcuts.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
