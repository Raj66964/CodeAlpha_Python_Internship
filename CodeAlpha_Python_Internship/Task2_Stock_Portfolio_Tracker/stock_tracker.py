"""CodeAlpha Task 2: Stock portfolio tracker using sample hardcoded prices."""

import csv

# Sample exercise prices only; these are not live market quotes.
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "MSFT": 420.00,
    "GOOGL": 150.00,
    "AMZN": 190.00,
}


def get_positive_quantity():
    while True:
        raw_quantity = input("Enter quantity: ").strip()
        try:
            quantity = int(raw_quantity)
            if quantity <= 0:
                raise ValueError
            return quantity
        except ValueError:
            print("Please enter a whole number greater than zero.")


def save_report(holdings, total):
    filename = "portfolio_report.csv"
    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["Stock", "Quantity", "Sample Price", "Investment Value"])
        for symbol, quantity in holdings:
            price = STOCK_PRICES[symbol]
            writer.writerow([symbol, quantity, f"{price:.2f}", f"{price * quantity:.2f}"])
        writer.writerow([])
        writer.writerow(["", "", "Total Investment", f"{total:.2f}"])
    print(f"Report saved as {filename}")


def main():
    print("\n=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks and sample prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:.2f}")

    holdings = []
    while True:
        symbol = input("\nEnter stock symbol (or DONE to finish): ").strip().upper()
        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("Unknown symbol. Choose one from the displayed list.")
            continue

        quantity = get_positive_quantity()
        holdings.append((symbol, quantity))

    if not holdings:
        print("No stocks were added. Nothing to calculate.")
        return

    total = sum(STOCK_PRICES[symbol] * quantity for symbol, quantity in holdings)
    print("\n--- PORTFOLIO SUMMARY ---")
    for symbol, quantity in holdings:
        value = STOCK_PRICES[symbol] * quantity
        print(f"{symbol}: {quantity} shares x ${STOCK_PRICES[symbol]:.2f} = ${value:.2f}")
    print(f"Total investment value: ${total:.2f}")

    choice = input("Save this summary to CSV? (y/n): ").strip().lower()
    if choice == "y":
        save_report(holdings, total)


if __name__ == "__main__":
    main()
