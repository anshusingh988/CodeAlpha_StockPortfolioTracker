# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320
}

total_investment = 0
portfolio = []

print("Available Stocks:", ", ".join(stock_prices.keys()))

while True:
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()
    
    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))
    price = stock_prices[stock_name]
    investment = price * quantity

    total_investment += investment
    portfolio.append((stock_name, quantity, investment))

    print(f"Added {stock_name} | Quantity: {quantity} | Value: ₹{investment}")

print("\n------ Portfolio Summary ------")
for item in portfolio:
    print(f"Stock: {item[0]}, Quantity: {item[1]}, Investment: ₹{item[2]}")

print(f"\nTotal Investment Value: ₹{total_investment}")

# Optional: Save to file
save = input("\nDo you want to save this to a file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for item in portfolio:
            file.write(f"{item[0]} | Qty: {item[1]} | Value: ₹{item[2]}\n")
        file.write(f"\nTotal Investment: ₹{total_investment}")

    print("Portfolio saved to portfolio.txt")