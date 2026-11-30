#!/usr/bin/env python3
"""Write the PNG/ICO share-card and favicon files from the text encodings in tools/encoded/."""
from pathlib import Path
import base64

ROOT = Path(__file__).resolve().parent.parent
ENC = Path(__file__).resolve().parent / "encoded"
NAMES = [
    "og-card.png",
    "og-card-memoriam.png",
    "apple-touch-icon.png",
    "favicon.ico",
    "favicon-32.png",
]

def main():
    for name in NAMES:
        src = ENC / f"{name}.b64"
        dest = ROOT / name
        data = base64.b64decode(src.read_text().encode("ascii"))
        if dest.exists() and dest.read_bytes() == data:
            print("unchanged", name)
            continue
        dest.write_bytes(data)
        print("wrote", name, len(data))

if __name__ == "__main__":
    main()
