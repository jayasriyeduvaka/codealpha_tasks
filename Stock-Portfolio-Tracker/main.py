
import csv
import os

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 150,
    "META": 500
}

portfolio = {}
FILE_NAME = "portfolio.csv"


def display_heading():
    print("\n" + "=" * 50)
    print("          STOCK PORTFOLIO TRACKER")
    print("=" * 50)


def save_portfolio():
    try:
        with open(FILE_NAME, "w", newline="") as file:
            fields = ["Stock", "Price", "Quantity", "Investment"]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for name, quantity in portfolio.items():
                price = stocks[name]
                writer.writerow({
                    "Stock": name,
                    "Price": price,
                    "Quantity": quantity,
                    "Investment": price * quantity
                })

        print("Portfolio saved successfully!")

    except OSError:
        print("Error: Unable to save portfolio.")


def load_portfolio():
    if not os.path.exists(FILE_NAME):
        return

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                name = row["Stock"].strip().upper()
                quantity = int(row["Quantity"])

                if name in stocks and quantity > 0:
                    portfolio[name] = quantity

        print("Previous portfolio loaded successfully!")

    except (OSError, ValueError, KeyError, AttributeError):
        print("Warning: Could not load portfolio data.")


def display_stocks():
    print("\nAVAILABLE STOCKS")
    print("-" * 35)

    for name, price in stocks.items():
        print(f"{name:<10} ${price:>10.2f}")

    print("-" * 35)


def add_stock():
    display_stocks()

    name = input("\nEnter stock symbol: ").strip().upper()

    if name not in stocks:
        print("Invalid stock symbol!")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        portfolio[name] = portfolio.get(name, 0) + quantity

        print(f"{quantity} shares of {name} added successfully!")
        save_portfolio()

    except ValueError:
        print("Please enter a valid whole number.")


def view_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    print("\nYOUR STOCK PORTFOLIO")
    print("-" * 65)
    print(f"{'STOCK':<12}{'PRICE':>12}{'QUANTITY':>12}{'INVESTMENT':>18}")
    print("-" * 65)

    total = 0

    for name, quantity in portfolio.items():
        price = stocks[name]
        investment = price * quantity
        total += investment

        print(
            f"{name:<12}${price:>11.2f}"
            f"{quantity:>12}${investment:>17.2f}"
        )

    print("-" * 65)
    print(f"{'TOTAL INVESTMENT':<36}${total:>17.2f}")
    print("-" * 65)


def update_stock():
    name = input("\nEnter stock symbol to update: ").strip().upper()

    if name not in portfolio:
        print("Stock not found in your portfolio.")
        return

    try:
        quantity = int(input("Enter new quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        portfolio[name] = quantity
        save_portfolio()
        print("Stock quantity updated successfully!")

    except ValueError:
        print("Please enter a valid whole number.")


def remove_stock():
    name = input("\nEnter stock symbol to remove: ").strip().upper()

    if name in portfolio:
        del portfolio[name]
        save_portfolio()
        print(f"{name} removed successfully!")
    else:
        print("Stock not found in your portfolio.")


def portfolio_analytics():
    if not portfolio:
        print("\nNo portfolio data available for analytics.")
        return

    total_investment = sum(
        stocks[name] * quantity
        for name, quantity in portfolio.items()
    )

    total_shares = sum(portfolio.values())
    total_stock_types = len(portfolio)

    highest_stock = max(
        portfolio,
        key=lambda name: stocks[name] * portfolio[name]
    )

    print("\n" + "=" * 50)
    print("              PORTFOLIO ANALYTICS")
    print("=" * 50)

    print(f"Different stocks       : {total_stock_types}")
    print(f"Total shares           : {total_shares}")
    print(f"Total investment       : ${total_investment:,.2f}")

    highest_value = stocks[highest_stock] * portfolio[highest_stock]

    print(
        f"Highest investment    : {highest_stock} "
        f"(${highest_value:,.2f})"
    )

    print("\nINVESTMENT ALLOCATION")
    print("-" * 40)

    for name, quantity in portfolio.items():
        investment = stocks[name] * quantity
        percentage = (investment / total_investment) * 100

        print(f"{name:<10} {percentage:>6.2f}%")

    print("=" * 50)


def main():
    load_portfolio()

    while True:
        display_heading()

        print("1. View Available Stocks")
        print("2. Add Stock")
        print("3. View Portfolio")
        print("4. Update Stock")
        print("5. Remove Stock")
        print("6. Portfolio Analytics")
        print("7. Save Portfolio")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            display_stocks()
        elif choice == "2":
            add_stock()
        elif choice == "3":
            view_portfolio()
        elif choice == "4":
            update_stock()
        elif choice == "5":
            remove_stock()
        elif choice == "6":
            portfolio_analytics()
        elif choice == "7":
            save_portfolio()
        elif choice == "8":
            save_portfolio()
            print("\nThank you for using Stock Portfolio Tracker!")
            break
        else:
            print("Invalid choice! Please select 1-8.")


if __name__ == "__main__":
    main()

