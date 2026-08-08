# Hardcoded dictionary defining stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 170,
    "MSFT": 350,
    "AMZN": 150,
    "GOOG": 140
}

print("Available stocks:", list(stock_prices.keys()))
total_value = 0
portfolio_details = []

# Get input from user
while True:
    stock = input("\nEnter stock symbol to add (or type 'done' to finish): ").upper()
    if stock == 'DONE':
        break
        
    if stock in stock_prices:
        try:
            quantity = int(input(f"Enter number of shares for {stock}: "))
            cost = quantity * stock_prices[stock]
            total_value += cost
            portfolio_details.append(f"{stock}: {quantity} shares @ ${stock_prices[stock]} = ${cost}")
        except ValueError:
            print("Please enter a valid whole number for quantity.")
    else:
        print("Stock symbol not found. Please choose from the available list.")

# Display results
print("\n--- Portfolio Summary ---")
for item in portfolio_details:
    print(item)
print(f"Total Investment Value: ${total_value}")

# Save results to a text file
with open("portfolio_summary.txt", "w") as file:
    file.write("--- Portfolio Summary ---\n")
    for item in portfolio_details:
        file.write(item + "\n")
    file.write(f"Total Investment Value: ${total_value}\n")

print("\nSummary saved to 'portfolio_summary")