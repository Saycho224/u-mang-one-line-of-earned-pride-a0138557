#!/usr/bin/env python3
"""One Line of Earned Pride — entry program.

Reads the entry text from entry.txt next to this script and writes it
byte-for-byte to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
verifying size and sha256 afterwards.
Standard library only; no subprocess, no eval, no dynamic imports.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "He spent six weekends building a wooden ramp to the front door, "
    "and this morning his daughter rolled down it by herself for the "
    "first time \u2014 and didn't look back once."
)


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    data = source.read_bytes()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 240:
        print(f"entry length {len(text)} outside gate 1-240", file=sys.stderr)
        return 1
    if text != ENTRY_TEXT:
        print("entry.txt does not match embedded text", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(data)
    written = out_path.read_bytes()
    if written != data:
        print("output bytes differ from entry.txt", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(data).hexdigest():
        print("output sha256 differs from source sha256", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote {out_path} ({len(written)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
