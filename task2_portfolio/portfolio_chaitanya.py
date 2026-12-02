
import csv

# Load valid ticker symbols from the S&P 500 CSV file
valid_tickers = set()

try:
    with open("constituents.csv", "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            valid_tickers.add(row["Symbol"].strip().upper())

except FileNotFoundError:
    print("Error: constituents.csv not found.")
    print("Place it in the same folder as portfolio.py.")
    raise SystemExit


# Store every purchase as a separate transaction
portfolio = []

while True:
    ticker = input(
        "\nEnter stock ticker (or 'done' to finish): "
    ).strip().upper()

    if ticker == "DONE":
        break

    if ticker not in valid_tickers:
        print("Invalid ticker. Please try again.")
        continue

    # Validate purchase price
    try:
        buy_price = float(input("Enter purchase price: "))

        if buy_price <= 0:
            print("Purchase price must be greater than zero.")
            continue

    except ValueError:
        print("Invalid price. Enter a number.")
        continue

    # Validate share quantity
    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

    except ValueError:
        print("Invalid quantity. Enter a whole number.")
        continue

    # Record the transaction
    transaction = {
        "ticker": ticker,
        "buy_price": buy_price,
        "quantity": quantity
    }

    portfolio.append(transaction)
    print("Transaction added successfully.")


# Calculate total invested capital
total_invested = 0

print("\n========== TRANSACTION HISTORY ==========")

for stock in portfolio:
    investment = stock["buy_price"] * stock["quantity"]
    total_invested += investment

    print(
        f"{stock['ticker']} | "
        f"Buy price: {stock['buy_price']:.2f} | "
        f"Quantity: {stock['quantity']} | "
        f"Investment: {investment:.2f}"
    )

print("-----------------------------------------")
print(f"Total invested capital: {total_invested:.2f}")
