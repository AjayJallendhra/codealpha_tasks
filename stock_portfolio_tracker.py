stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 175,
    "MSFT": 420
}

total_investment = 0

print("===== Stock Portfolio Tracker =====")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input("Enter quantity: "))

        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"{stock} price: ${stock_prices[stock]}")
        print(f"Investment in {stock}: ${investment}")
    else:
        print("Stock not found. Please choose from the available stocks.")

print("\n===== Portfolio Summary =====")
print(f"Total Investment: ${total_investment}")

with open("portfolio_result.txt", "w") as file:
    file.write("Stock Portfolio Tracker\n")
    file.write(f"Total Investment: ${total_investment}\n")

print("Result saved in portfolio_result.txt")