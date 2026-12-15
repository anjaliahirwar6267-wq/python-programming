# Stock Portfolio Tracker
# Hardcoded stock prices

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 190,
    "MSFT": 420
}
total_investment = 0
portfolio = []

print("------STOCK PORTFOLIO TRACKER -------")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break
    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        price = stock_prices[stock_name]
        investment = price * quantity

        total_investment += investment

        portfolio.append({
            "Stock": stock_name,
            "Quantity": quantity,
            "Price": price,
            "Investment": investment
        })
        print("Stock added successfully!")
    else:
        print("Stock not available!")

# Display portfolio
print("\n------- YOUR PORTFOLIO -------")

for stock in portfolio:
    print(stock["Stock"],
          "Quantity:", stock["Quantity"],
          "Price:", stock["Price"],
          "Investment:", stock["Investment"])

print("\nTotal Investment: $", total_investment)

# Save result in a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")

    for stock in portfolio:
        file.write(str(stock) + "\n")

    file.write("\nTotal Investment: $" + str(total_investment))

print("\nPortfolio saved successfully!")