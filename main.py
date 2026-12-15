import os
from pathlib import Path

ENTRY = """UNPAID INVOICES, ONE PASTE (Sheets/Excel 365)
Paste in E2; clear E:F below:
=IFERROR(FILTER(A2:B500,(A2:A500<>"")*(COUNTIF(C2:C500,A2:A500)=0)),"All paid")
A Invoice|B $|C Paid ID -> spills E:F
INV-1042|380|INV-1041 -> INV-1043|125
INV-1043|125|INV-1044 -> INV-1045|90
INV-1044|260|INV-1042
INV-1045|90|
When: month-end, 500 invoices vs payments: one paste replaces Ctrl+F-ing every ID (the hour); add an ID to C and its invoice vanishes. Also stock vs shelf count, signups vs attendees.
Checklist:
- #REF!/spill blocked: stray value in E:F; clear them.
- Past row 500 silently skipped: raise all three 500s together.
- INV-1043 vs 1043 or trailing space = different ID, falsely unpaid: format both lists alike (TRIM helper if pasted from email).
- Start at row 2, else header "Invoice" lists as unpaid.
- $ as text (left-aligned) shows but breaks a later SUM: reformat B as number.
- Duplicate invoice spills twice: double-billing flag, not a bug.
- Blanks in C fine; ;-locale: commas -> ;
"""

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
out.mkdir(parents=True, exist_ok=True)
target = out / "entry.txt"
target.write_text(ENTRY, encoding="utf-8")
target.chmod(0o644)
print(ENTRY, end="")
