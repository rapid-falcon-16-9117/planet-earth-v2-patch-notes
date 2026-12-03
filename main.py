"""Planet Earth v2.0 patch note entry.

Writes a single changelog-style patch note to entry.txt in the
output directory given by $MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

ENTRY = (
    "Fixed: rain no longer targets the one person without an umbrella. "
    "Clouds will now soak everyone equally, as originally intended "
    "in the v1.0 weather spec."
)


def main() -> None:
    # Gate: entry must be 1-180 chars; playbook target is 120-180.
    length = len(ENTRY)
    if not 1 <= length <= 180:
        raise SystemExit(f"entry length {length} outside gate 1-180")
    if length < 120:
        raise SystemExit(f"entry length {length} below playbook floor 120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
