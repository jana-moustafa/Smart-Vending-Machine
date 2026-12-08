
from greedy import greedy_change
from dynamic_programming import dp_change
from performance import performance_analysis


COINS = [25, 50, 100, 500, 1000, 2000]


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


def main():

    while True:

        print("\n==============================")
        print("     SMART VENDING MACHINE")
        print("==============================")

        print("1. Calculate Change")
        print("2. Show Counterexample")
        print("3. Performance Analysis")
        print("4. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":

            calculate_change()

        elif choice == "2":

            counterexample()

        elif choice == "3":

            performance_analysis()

        elif choice == "4":

            print("Thank you for using Smart Vending Machine!")

            break

        else:

            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()

