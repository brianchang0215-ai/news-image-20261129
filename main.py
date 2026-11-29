#!/usr/bin/env python3
"""29 November 2026 news image: decode the bundled picture and save it."""

import base64
import os

# No network, no fonts and no Pillow at run time.


def _picture_bytes():
    folder = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(folder, "entry.png.b64"), "r", encoding="ascii") as handle:
        return base64.b64decode("".join(handle.read().split()))


def main():
    picture = _picture_bytes()
    destinations = ["/output/entry.png", os.path.join(os.getcwd(), "output", "entry.png")]
    written = None
    for candidate in destinations:
        try:
            os.makedirs(os.path.dirname(candidate), exist_ok=True)
            with open(candidate, "wb") as handle:
                handle.write(picture)
            written = candidate
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.png")
    print("entry.png:", len(picture), "bytes ->", written)


if __name__ == "__main__":
    main()
