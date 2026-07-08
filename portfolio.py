# Simple Stock Portfolio Tracker

portfolio = {}

while True:
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Calculate Profit/Loss")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        stock = input("Enter Stock Symbol: ").upper()
        quantity = int(input("Enter Quantity: "))
        buy_price = float(input("Enter Buy Price: ₹"))

        portfolio[stock] = {
            "quantity": quantity,
            "buy_price": buy_price
        }

        print(f"{stock} added successfully!")

    elif choice == "2":

        if not portfolio:
            print("Portfolio is empty.")
        else:
            print("\nYour Portfolio")
            print("-" * 45)

            for stock, data in portfolio.items():
                print(f"Stock : {stock}")
                print(f"Quantity : {data['quantity']}")
                print(f"Buy Price : ₹{data['buy_price']}")
                print("-" * 45)

    elif choice == "3":

        if not portfolio:
            print("Portfolio is empty.")
        else:

            total_investment = 0
            total_current = 0

            for stock, data in portfolio.items():

                current_price = float(
                    input(f"Enter Current Price of {stock}: ₹")
                )

                investment = data["quantity"] * data["buy_price"]
                current_value = data["quantity"] * current_price

                profit = current_value - investment

                total_investment += investment
                total_current += current_value

                print("\n----------------------")
                print("Stock:", stock)
                print("Investment: ₹", investment)
                print("Current Value: ₹", current_value)
                print("Profit/Loss: ₹", round(profit, 2))

            print("\n========================")
            print("Total Investment : ₹", total_investment)
            print("Current Value    : ₹", total_current)
            print("Overall P/L      : ₹", round(total_current-total_investment,2))

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")