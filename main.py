#!/usr/bin/env python3
"""Write the make.fun entry text to the output directory and print it."""

import os
import stat
from pathlib import Path

ENTRY = """UNPAID INVOICES, ONE PASTE (Sheets + Excel 365)
Paste in E2, clear E:F below:
=IFERROR(FILTER(A2:B500,(A2:A500<>"")*ISNA(MATCH(A2:A500,C2:C500,0))),"All paid")
Total owed, in G2: =SUM(E2:E500)

INPUT
A Invoice | B $ | C Paid ID
INV-1042 | 380 | INV-1041
INV-1043 | 125 | INV-1044
INV-1044 | 260 | INV-1042
INV-1045 | 90 |
RESULT (spills E:F; G2)
INV-1043 | 125
INV-1045 | 90
Total: 215

When: month-end, 500 invoices vs payments: one paste replaces Ctrl+F-ing every ID (the hour). Add a paid ID to C and its invoice vanishes. Also: stock vs shelf count, signups vs attendees.
Checklist:
- #REF!/blocked spill: stray value in E:F; clear below E2.
- Past row 500 ignored: raise every 500 together.
- INV-1043 vs 1043 or trailing space = no match, falsely unpaid: format both ID lists alike.
- Start at row 2, else header "Invoice" lists as unpaid.
- $ as text shows but SUM skips it: reformat B as number.
- Duplicate invoice spills twice: double-billing flag.
- ;-locale: commas -> ;"""


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    root_output = Path("/output")
    if root_output.is_dir() and os.access(root_output, os.W_OK):
        return root_output / "entry.txt"
    return Path("./output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(ENTRY)


if __name__ == "__main__":
    main()
