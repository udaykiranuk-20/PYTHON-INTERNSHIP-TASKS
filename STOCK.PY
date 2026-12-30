"""Stock Portfolio Tracker: totals an investment using fixed stock prices."""

import csv

# Hardcoded prices in USD (sample values, not live market data)
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 410,
    "AMZN": 175,
}


def get_portfolio():
    """Ask for stock symbols and quantities until the user types 'done'."""
    portfolio = {}
    print("Available stocks:", ", ".join(STOCK_PRICES))

    while True:
        symbol = input("\nStock symbol (or 'done' to finish): ").strip().upper()
        if symbol == "DONE":
            return portfolio
        if symbol not in STOCK_PRICES:
            print("Unknown stock. Choose from the list above.")
            continue

        try:
            quantity = int(input(f"Quantity of {symbol}: "))
        except ValueError:
            print("Quantity must be a whole number.")
            continue
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        # Adding the same stock again increases its quantity
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity


def build_rows(portfolio):
    """Return one (symbol, quantity, price, value) row per stock."""
    return [
        (symbol, qty, STOCK_PRICES[symbol], qty * STOCK_PRICES[symbol])
        for symbol, qty in portfolio.items()
    ]


def display(rows, total):
    print(f"\n{'Stock':<8}{'Qty':>6}{'Price':>10}{'Value':>12}")
    print("-" * 36)
    for symbol, qty, price, value in rows:
        print(f"{symbol:<8}{qty:>6}{price:>10}{value:>12}")
    print("-" * 36)
    print(f"Total investment: ${total}")


def save_csv(rows, total, filename="portfolio.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Value"])
        writer.writerows(rows)
        writer.writerow(["TOTAL", "", "", total])
    print(f"Saved to {filename}")


def save_txt(rows, total, filename="portfolio.txt"):
    with open(filename, "w") as file:
        for symbol, qty, price, value in rows:
            file.write(f"{symbol}: {qty} x ${price} = ${value}\n")
        file.write(f"Total investment: ${total}\n")
    print(f"Saved to {filename}")


def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No stocks entered.")
        return

    rows = build_rows(portfolio)
    total = sum(row[3] for row in rows)
    display(rows, total)

    choice = input("\nSave result? (csv / txt / no): ").strip().lower()
    if choice == "csv":
        save_csv(rows, total)
    elif choice == "txt":
        save_txt(rows, total)
    else:
        print("Not saved.")


if __name__ == "__main__":
    main()
