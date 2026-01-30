
# Valid Transaction Analyzer 🧾

A Python CLI tool for filtering, analyzing, and reporting financial transactions.  
Designed with **engineering discipline**: modular, reusable, and production-ready.

---

## Features

- Accepts user input via CLI (comma-separated transaction values)
- Filters out invalid transactions (zero or negative)
- Computes:
  - **Total transactions**
  - **Average transaction** (rounded to 2 decimals)
  - **Largest transaction**
- Interactive session: multiple entries until user types `exit`
- Modular functions, easy to extend for CSV, categories, or batch processing

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/nathademola/valid-transaction-analyzer.git
```

2. Navigate into the project folder:

```bash
cd valid-transaction-analyzer
```

3. Run the program:

```bash
python transaction_analyzer.py
```
## Usage (CLI)

```bash
> Enter transactions separated by commas (or type 'exit'): 100, 200, -50, 0, 500
Transaction Report:
Total   : 800
Average : 266.67
Largest : 500

> Enter transactions separated by commas (or type 'exit'): exit
Goodbye!
```
## Functions Overview
| Function | Responsibility |
|----------|----------|
| filter_valid_transactions() | Remove zero or negative transactions |
| compute_total() | Calculate sum of valid transactions |
| compute_average() | Calculate average (rounded to 2 decimals) |
| get_max_transaction() | Determine largest valid transaction |
| generate_report() | Assemble report dictionary for CLI or programmatic use |

## Engineering Principles
- Single Responsibility Principle: Each function owns one clear job
- Data Validation: Guard clauses prevent errors on empty or invalid lists
- Pythonic & Efficient: List comprehensions and built-in functions for clean, fast operations
- Scalable & Reusable: Easy to extend with CSV input, transaction categories, fees, or taxes
## Future Enhancements
- Import transactions from CSV or Excel
- Add transaction categories (income, expense)
- Integrate with web dashboards for real-time reporting
- Add unit tests for automation coverage
## Author
Ademola Jonathan Ogunrinde | University of Ibadan, Civil Engineering | Portfolio project in Python CLI & function design
