#!/usr/bin/env python3
"""Gate check: run main.py and verify /output/entry.txt passes the gate.

Gate: UTF-8 text, 1 to 200 characters, not only whitespace, one line.
"""

import subprocess
import sys

sys.path.insert(0, ".")
import os

os.makedirs("/output", exist_ok=True)
r = subprocess.run([sys.executable, "main.py"], capture_output=True, text=True)
print(r.stdout, end="")
print(r.stderr, end="", file=sys.stderr)
assert r.returncode == 0, f"main.py exited {r.returncode}"

with open("/output/entry.txt", "rb") as f:
    raw = f.read()
text = raw.decode("utf-8")
assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
assert text.strip(), "entry is only whitespace"
assert "\n" not in text and "\r" not in text, "entry is not one line"
assert text.isascii(), "entry is not pure ASCII"
print(f"GATE PASS: {len(text)} chars, {len(raw)} bytes, one line, ASCII")
print(f"ENTRY: {text}")
