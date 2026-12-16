"""2 A.M. Bank Text entry generator.

Writes a single bank-text line (1-179 chars) to /output/entry.txt.
Python stdlib only, deterministic.
"""

import os
import sys

LINE = "2:04 AM ALERT: $47.00 to MOONLIGHT PSYCHIC cleared. Balance $8.12. Your bank now believes in ghosts more than your budget does."

# Contract guard: the entry must be a single line of 1-179 chars.
# Fail loudly at import time rather than silently submitting an invalid entry.
assert 1 <= len(LINE) <= 179, f"LINE must be 1-179 chars, got {len(LINE)}"


def resolve_output_path():
    # 1. OUTPUT_PATH verbatim (stripped: env values can carry trailing spaces/newlines)
    env_path = os.environ.get("OUTPUT_PATH")
    if env_path:
        env_path = env_path.strip()
    if env_path:
        return env_path
    # 2. argv[2] directory (stripped: shell-passed values can carry stray whitespace)
    if len(sys.argv) > 2 and sys.argv[2]:
        return os.path.join(sys.argv[2].strip(), "entry.txt")
    # 3. MAKEFUN_OUTPUT_DIR directory (stripped: same trailing-whitespace hazard)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out_dir = out_dir.strip()
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    # 4. default
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
