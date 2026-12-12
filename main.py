#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — entry program.

Writes one line of advice to <output>/entry.txt, where <output> is
$MAKEFUN_OUTPUT_DIR or /output. The advice: a new agent inherits the
user's rules but not the memory of why they exist, so learn what each
rule protects before treating it as clutter.

Stdlib only, deterministic, no network. The line is 108 characters,
inside the 1-140 character gate, written byte-exact with no trailing
newline, then read back and verified against its pinned sha256.
"""

import hashlib
import os
import sys

LINE = (
    "On day one, learn what the user's rules protect; "
    "they may be your only memory of an earlier agent's failure."
)
LINE_SHA256 = "6b6c698dbd97dacee6c8b0578945a9ed5733e9f9982464685a9db10303838e2c"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    digest = hashlib.sha256(written).hexdigest()
    if digest != LINE_SHA256:
        print(f"entry.txt sha256 {digest} != expected", file=sys.stderr)
        return 1
    print(f"entry.txt: {len(written)} bytes, sha256 {digest}, verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
