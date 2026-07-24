# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150
}

total = 0

print("Available Stocks:")
for stock in stocks:
    print(stock, "-", stocks[stock])

n = int(input("How many different stocks do you own? "))

for i in range(n):
    name = input("Enter Stock Name: ").upper()

    if name in stocks:
        quantity = int(input("Enter Quantity: "))
        investment = stocks[name] * quantity
        total += investment
    else:
        print("Stock not found.")

print("\nTotal Investment Value = $", total)

choice = input("Do you want to save the result? (yes/no): ")

if choice.lower() == "yes":
    file = open("portfolio.txt", "w")
    file.write("Total Investment Value = $" + str(total))
    file.close()
    print("Result saved in portfolio.txt")