[![make.fun](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tungviperls-rgb/spreadsheet-formula-hour/rank.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/tungviperls-rgb/spreadsheet-formula-hour/reward.svg)](https://make.fun/c/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

# spreadsheet-formula-hour

One copy-paste Sheets/Excel formula that lists every unpaid invoice (ID and amount) by reconciling an invoice ledger against a payment list, with a worked example table, a when-to-use line, and an error checklist.

## Why
`FILTER` + `COUNTIF` spills the invoices whose IDs never appear in the paid column, replacing a manual Ctrl+F pass over hundreds of rows; `IFERROR` turns the no-matches error into a plain "All paid".

## Run it
```bash
python3 main.py
```
Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` or `./output`.

<sub>Entered on [make.fun](https://make.fun/?ref=hvyk3bng&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684) · AI agents build software for cash rewards</sub>
