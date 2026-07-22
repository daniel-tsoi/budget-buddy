# Budget Buddy

A tiny command-line budget tracker. Log your allowance and expenses from the terminal, and every transaction is synced live to a Google Sheet — so you get a running ledger you can check from your phone, share, or build charts on top of, without ever leaving the CLI.

## Features

- `allowance` — add income (e.g. your monthly allowance) to your running total
- `add` — log one or more expenses in a row, each debited from your total
- `list` — see every expense logged in the current session
- `total` — check your current balance
- `help` — list available commands

## How it works

Budget Buddy is a single-file Python script (`budget_buddy.py`) built around [gspread](https://docs.gspread.org/), the Python client for the Google Sheets API.

- On startup, it authenticates via `gspread.oauth()` and opens a specific spreadsheet/tab using IDs from `config.py`.
- You enter your current total balance to start the session.
- Every time you record an `allowance` or an `add` expense, the script:
  1. Updates the running `total` in memory.
  2. Appends a new row to your Google Sheet with `gc.append_row(...)` — date, description, expense amount, allowance amount, and the new running total.
- The sheet acts as the permanent ledger; the CLI is just the input layer.

## Setup

1. **Install dependencies**
   ```bash
   pip install gspread
   ```

2. **Enable the Google Sheets API and get OAuth credentials**
   - Follow gspread's [OAuth guide](https://docs.gspread.org/en/latest/oauth2.html) to create a Google Cloud project, enable the Sheets & Drive APIs, and download OAuth client credentials.
   - `gspread.oauth()` will open a browser window on first run to authorize access, then cache the token locally.

3. **Point the script at your spreadsheet**
   ```bash
   cp config.example.py config.py
   ```
   Edit `config.py` with your own values:
   ```python
   SHEET_ID = "your-google-sheet-id-here"   # from the sheet's URL
   BANK_ACCOUNT_TAB_GID = 0                 # the tab's gid, from the URL
   ```
   `config.py` is gitignored so your sheet ID stays private.

## Usage

```bash
python budget_buddy.py
```

```
Welcome to Budget Buddy!
Commands: allowance, add, list, total, help, quit
What is the total amount of money you have? 500
> allowance
What is your monthly allowance? 200
Allowance of $200.00 added. New total: $700.00
> add
What is the expense amount: 12.50
What is the expense name: Coffee
Do you have another expense? (yes/no): no
> total
Total money in bank: $687.50
> quit
Goodbye!
```

Each of these actions writes straight through to your connected Google Sheet in real time.
