# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            investment = stock_prices[stock_name] * quantity
            total_investment += investment

            print("Stock:", stock_name)
            print("Price:", stock_prices[stock_name])
            print("Quantity:", quantity)
            print("Investment:", investment)
        else:
            print("Please enter a valid quantity.")
    else:
        print("Stock not found!")

print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment: $", total_investment)
print("Thank you!")