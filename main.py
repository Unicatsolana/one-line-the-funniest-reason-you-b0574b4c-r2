#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes the entry line to <output_dir>/entry.txt and validates the gate:
1-200 characters, exactly one line.
"""
import sys
from pathlib import Path

LINE = "A goose worked my driveway like a bouncer this morning, and apparently I wasn't on the list."


def main() -> int:
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output")
    assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} outside 1-200"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target}: {len(LINE)} chars, 1 line")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
