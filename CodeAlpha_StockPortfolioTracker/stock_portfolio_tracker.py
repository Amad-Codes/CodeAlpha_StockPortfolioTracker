"""
Stock Portfolio Tracker
------------------------
CodeAlpha Python Programming Internship - Task 2

Calculates the total investment value of a user's stock portfolio
based on hardcoded stock prices. Optionally saves the summary to
a .txt or .csv file.
"""

# Hardcoded stock prices (in USD)
# Key = stock symbol, Value = price per share
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 320
}


def get_user_portfolio():
    """
    Asks the user to enter stock symbols and quantities.
    Returns a dictionary like {"AAPL": 10, "TSLA": 5}
    """
    portfolio = {}

    print("Available stocks:", ", ".join(STOCK_PRICES.keys()))
    print("Enter stock symbol and quantity. Type 'done' to finish.\n")

    while True:
        symbol = input("Enter stock symbol (or 'done'): ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"'{symbol}' not found in our stock list. Try again.\n")
            continue

        try:
            quantity = int(input(f"Enter quantity of {symbol}: "))
            if quantity <= 0:
                print("Quantity must be positive. Try again.\n")
                continue
        except ValueError:
            print("Please enter a valid whole number.\n")
            continue

        # Add to portfolio (if stock already entered, add to existing quantity)
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} shares of {symbol}.\n")

    return portfolio


def calculate_investment(portfolio):
    """
    Takes a portfolio dictionary {symbol: quantity}
    Returns total investment value and a detailed breakdown list.
    """
    total = 0
    breakdown = []

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        breakdown.append((symbol, quantity, price, value))

    return total, breakdown


def display_summary(breakdown, total):
    """Prints a formatted summary of the portfolio."""
    print("\n===== Portfolio Summary =====")
    print(f"{'Symbol':<8}{'Qty':<6}{'Price':<10}{'Value':<10}")
    for symbol, quantity, price, value in breakdown:
        print(f"{symbol:<8}{quantity:<6}${price:<9}${value:<9}")
    print("-" * 34)
    print(f"Total Investment Value: ${total}")


def save_to_file(breakdown, total):
    """Asks the user if they want to save results, then writes to .txt or .csv."""
    choice = input("\nSave results to a file? (yes/no): ").strip().lower()
    if choice != "yes":
        print("Skipping file save.")
        return

    file_format = input("Choose format - txt or csv: ").strip().lower()
    filename = "portfolio_summary." + ("csv" if file_format == "csv" else "txt")

    with open(filename, "w") as file:
        if file_format == "csv":
            file.write("Symbol,Quantity,Price,Value\n")
            for symbol, quantity, price, value in breakdown:
                file.write(f"{symbol},{quantity},{price},{value}\n")
            file.write(f"Total,,,{total}\n")
        else:
            file.write("===== Portfolio Summary =====\n")
            for symbol, quantity, price, value in breakdown:
                file.write(f"{symbol} - Qty: {quantity}, Price: ${price}, Value: ${value}\n")
            file.write(f"Total Investment Value: ${total}\n")

    print(f"Results saved to {filename}")


def main():
    print("Welcome to the Stock Portfolio Tracker!\n")
    portfolio = get_user_portfolio()

    if not portfolio:
        print("No stocks entered. Exiting program.")
        return

    total, breakdown = calculate_investment(portfolio)
    display_summary(breakdown, total)
    save_to_file(breakdown, total)


if __name__ == "__main__":
    main()