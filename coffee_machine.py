from simple_term_menu import TerminalMenu
password = "Jack"

brews = { "espresso": [50, 0, 18, 1.50], "cappuccino" : [250, 100, 24, 2.50], "latte": [200, 150, 24, 3.00]} #Water (ml), milk (ml), coffee (g), price
coin_dict = { "quarter": 0.25, "dime": 0.10, "nickle": 0.05, "penny": 0.01}
resources = [300, 200, 100]
payment_list = []
payment_total = 0

def inital_query():
    global payment_list, payment_total
    payment_list = []
    payment_total = 0
    print("\nWhat would you like?")
    options = ["Espresso", "Latte", "Cappucino", "Admin Access"]
    menu = TerminalMenu(options)
    index = menu.show()
    selection = options[index]
    if selection == "Espresso":
        coffee(choice="espresso")
    elif selection == "Latte":
        coffee(choice="latte")
    elif selection == "Cappucino":
        coffee(choice="cappuccino")
    elif selection == "Admin Access":
        password_guess = input("What is the password?: ")
        if password_guess == "Jack":
            admin_menu()

def admin_menu():
    print("What would like to do?")
    options = ["Get a Report", "Power Off"]
    menu = TerminalMenu(options)
    index = menu.show()
    selection = options[index]
    if selection == "Get a Report":
        print(f"\nHere is your report:\nWater: {resources[0]}\nMilk: {resources[1]}\nCoffee: {resources[2]}")
        inital_query()
    elif selection == "Power Off":
        print("Goodbye!")
        exit

def coffee(choice):
    global payment_total, payment_list
    print(f"Your choice: {choice}. That will be: ${(brews[choice][3]-payment_total):.2f}")
    print("please insert coins.")
    coins = float(input("How many quarters?: "))
    payment_append(coin="quarter",coins=coins)
    coins = float(input("How many dimes?: "))
    payment_append(coin="dime",coins=coins)
    coins = float(input("How many nickles?: "))
    payment_append(coin="nickle",coins=coins)
    coins = float(input("How many pennies?: "))
    payment_append(coin="penny", coins=coins)
    payment_total = sum(payment_list)
    change = payment_total - brews[choice][3]
    if change >= 0:
        change = payment_total - brews[choice][3]
        print(f"Thank you! Here is your change: ${change:.2f}. Enjoy!")
        payment_list = []
        payment_total = 0
        resources[0] -= brews[choice][0]
        resources[1] -= brews[choice][1]
        resources[2] -= brews[choice][2]
        for i in range(0,3):
            if resources[i] < 0:
                if i == 0:
                    empty = "water"
                elif i == 1:
                    empty = "milk"
                elif i == 2:
                    empty = "coffee"
                print(f"We're out of {empty}. Here is your money back: ${brews[choice][3]:.2f}")
        inital_query()
    elif change < 0: 
        change 
        print(f"Please pay {-change:.2f} more")
        coffee(choice)

def payment_append(coin, coins):
    global payment_list
    payment_list.append(coin_dict[coin] * coins)

inital_query()
