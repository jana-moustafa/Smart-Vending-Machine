from greedy import greedy_change
from dynamic_programming import dp_change
from performance import performance_analysis
from limited_stock import dp_change_limited, visualize_dp


COINS = [25, 50, 100, 500, 1000, 2000]

# How many coins of each type the machine currently holds
STOCK = {25: 10, 50: 10, 100: 10, 500: 5, 1000: 5, 2000: 5}


def display_result(name, result):

    print("\n" + name)

    if result is None:
        print("Exact change is not possible!")
        return

    print("Coins:", result)
    print("Number of coins:", len(result))


def calculate_change():

    try:
        price = int(input("Enter snack price (piasters): "))
        paid = int(input("Enter amount paid (piasters): "))

        if price < 0 or paid < 0:
            print("Amounts cannot be negative!")
            return

        if paid < price:
            print("Not enough money!")
            return

        amount = paid - price

        print("\nChange amount:", amount, "piasters")

        greedy_result = greedy_change(amount, COINS)

        dp_result = dp_change(amount, COINS)

        display_result("Greedy Solution:", greedy_result)

        display_result("Dynamic Programming Solution:", dp_result)

        if greedy_result is not None and dp_result is not None:

            if len(greedy_result) == len(dp_result):
                print("\nBoth algorithms found the same minimum number of coins.")

            else:
                print("\nGreedy did not find the optimal solution!")

    except ValueError:
        print("Please enter valid integer amounts!")


def counterexample():

    coins = [1, 3, 4]
    amount = 6

    print("\n===== GREEDY COUNTEREXAMPLE =====")

    print("Coins:", coins)
    print("Amount:", amount)

    greedy_result = greedy_change(amount, coins)

    dp_result = dp_change(amount, coins)

    display_result("Greedy:", greedy_result)

    display_result("Dynamic Programming:", dp_result)


def show_stock():

    print("\nCurrent coin stock:")

    for coin in COINS:
        print(f"  {coin:>5} piasters : {STOCK[coin]} coins")


def edit_stock():

    show_stock()
    print("\nEnter the new quantity for each coin (press Enter to keep it).")

    for coin in COINS:

        value = input(f"  {coin} piasters [{STOCK[coin]}]: ").strip()

        if value == "":
            continue

        if value.isdigit():
            STOCK[coin] = int(value)
        else:
            print("  Invalid number, keeping", STOCK[coin])


def calculate_change_limited():

    try:
        price = int(input("Enter snack price (piasters): "))
        paid = int(input("Enter amount paid (piasters): "))

        if price < 0 or paid < 0:
            print("Amounts cannot be negative!")
            return

        if paid < price:
            print("Not enough money!")
            return

        amount = paid - price

        print("\nChange amount:", amount, "piasters")

        show_stock()

        result = dp_change_limited(amount, COINS, STOCK)

        if result is None:
            print("\nExact change only!")
            print("The machine cannot give", amount,
                  "piasters change with the coins it has left.")
            return

        print("\nDynamic Programming (limited stock):")
        print("Coins:", result)
        print("Number of coins:", len(result))

        # Remove the given coins from the machine stock
        for coin in result:
            STOCK[coin] -= 1

        print("\nStock updated after giving change.")

    except ValueError:
        print("Please enter valid integer amounts!")


def visualize_dp_demo():

    # Small example so the table fits on the screen
    coins = [1, 3, 4]
    stock = {1: 2, 3: 1, 4: 2}

    print("\nDemo coins:", coins)
    print("Demo stock:", stock)
    print("(Maximum amount that can be made = 13)")

    try:
        amount = int(input("Enter a small amount (1 - 20): "))

        if amount < 0 or amount > 20:
            print("Please choose an amount between 0 and 20.")
            return

        visualize_dp(amount, coins, stock)

    except ValueError:
        print("Please enter a valid integer!")


def main():

    while True:

        print("\n==============================")
        print("     SMART VENDING MACHINE")
        print("==============================")

        print("1. Calculate Change")
        print("2. Show Counterexample")
        print("3. Performance Analysis")
        print("4. Calculate Change (Limited Stock)")
        print("5. Visualize DP Table (step by step)")
        print("6. Show / Edit Coin Stock")
        print("7. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":

            calculate_change()

        elif choice == "2":

            counterexample()

        elif choice == "3":

            performance_analysis()

        elif choice == "4":

            calculate_change_limited()

        elif choice == "5":

            visualize_dp_demo()

        elif choice == "6":

            edit_stock()

        elif choice == "7":

            print("Thank you for using Smart Vending Machine!")

            break

        else:

            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
