# CLI Expense Tracker

A small command-line tool to track daily expenses. Data is saved to a local `expenses.json` file, so it persists between runs.

## Features
- Add an expense with amount, category and today's date
- List all expenses, numbered
- Show the total spent
- Delete an expense by its number
- Handles bad input without crashing (missing values, non-numbers, invalid numbers, unknown commands)

## Usage
```
python main.py add 250 food      # add an expense
python main.py list              # list all expenses
python main.py total             # total spent
python main.py delete 2          # delete expense #2
```

## Built with
Python 3 (standard library only: `sys`, `json`, `datetime`)

## What I learned
-