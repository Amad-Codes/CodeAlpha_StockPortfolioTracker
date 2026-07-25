# CodeAlpha_StockPortfolioTracker

A simple console-based **Stock Portfolio Tracker** built in Python, created as part of the **CodeAlpha Python Programming Internship (Task 2)**.

## 📌 About

This program lets a user build a stock portfolio by entering stock symbols and quantities. It calculates the total investment value using hardcoded stock prices, displays a clean summary table, and optionally saves the results to a `.txt` or `.csv` file.

## ✨ Features

- Predefined dictionary of stock prices (AAPL, TSLA, GOOGL, AMZN, MSFT)
- Interactive input loop with input validation (handles invalid symbols and non-numeric quantities gracefully)
- Automatic calculation of investment value per stock and total portfolio value
- Formatted console summary table
- Optional export to `.txt` or `.csv`

## 🧠 Concepts Used

- Dictionaries
- Loops (`while`, `for`)
- Functions
- Conditional statements (`if`/`elif`/`else`)
- Exception handling (`try`/`except`)
- File handling (`with open(...)`)
- f-strings for formatted output

## 🛠 Requirements

- Python 3.7 or higher (no external libraries needed)

## ▶️ How to Run

1. Clone this repository:
```bash
   git clone https://github.com/<your-username>/CodeAlpha_StockPortfolioTracker.git
   cd CodeAlpha_StockPortfolioTracker
```
2. Run the script:
```bash
   python stock_portfolio_tracker.py
```
3. Follow the on-screen prompts:
   - Enter a stock symbol (e.g. `AAPL`) and a quantity
   - Type `done` when finished adding stocks
   - Choose whether to save the summary to a file, and pick `txt` or `csv`

## 📄 Example Output