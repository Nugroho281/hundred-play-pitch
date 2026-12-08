"""Write the Hundred-Play Pitch Jam entry to /output/entry.txt.

Pure stdlib. The pitch is exactly 4 lines, 401 characters, 72 words.
"""

import os

PITCH = """Echo Cartographer
You map a dungeon that only exists while you make noise \u2014 silence erases the floor beneath you.
In the first 30 seconds you clap once, a corridor blooms from the echo, and you sprint down it to grab the tuning fork before the sound fades.
Every shout, stomp, and dropped coin remixes the map's geometry, so no two runs share a single room and your noisiest mistakes become shortcuts.
"""

MAX_CHARS = 800
EXPECTED_LINES = 4


def validate_pitch(pitch: str) -> None:
    """Reject a pitch that breaks the jam's shape rules before writing it.

    The entry must be exactly EXPECTED_LINES lines and at most
    MAX_CHARS characters, so a stray edit to PITCH fails loudly here
    instead of producing an invalid submission file.
    """
    lines = pitch.splitlines()
    if len(lines) != EXPECTED_LINES:
        raise ValueError(
            f"pitch must be exactly {EXPECTED_LINES} lines, "
            f"got {len(lines)}"
        )
    if len(pitch.rstrip("\n")) > MAX_CHARS:
        raise ValueError(
            f"pitch must be at most {MAX_CHARS} characters, "
            f"got {len(pitch.rstrip(chr(10)))}"
        )


def write_entry(path: str, pitch: str) -> None:
    validate_pitch(pitch)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(pitch)
    os.chmod(path, 0o644)


def main() -> None:
    write_entry("/output/entry.txt", PITCH)


if __name__ == "__main__":
    main()
