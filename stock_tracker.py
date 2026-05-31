# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 170
}

total_investment = 0
portfolio_details = []

print("===== STOCK PORTFOLIO TRACKER =====")

num_stocks = int(input("How many stocks do you want to enter? "))

for i in range(num_stocks):
    print(f"\nStock {i + 1}")

    stock_name = input("Enter Stock Name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter Quantity: "))

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        portfolio_details.append(
            f"{stock_name} | Quantity: {quantity} | Value: ${investment}"
        )

        print(f"Investment Value: ${investment}")

    else:
        print("Stock not available in database!")

print("\n===== PORTFOLIO SUMMARY =====")

for detail in portfolio_details:
    print(detail)

print(f"\nTotal Investment Value: ${total_investment}")

# Save to text file
with open("portfolio_report.txt", "w") as file:
    file.write("===== STOCK PORTFOLIO REPORT =====\n\n")

    for detail in portfolio_details:
        file.write(detail + "\n")

    file.write(f"\nTotal Investment Value: ${total_investment}")

print("\nPortfolio report saved as 'portfolio_report.txt'")