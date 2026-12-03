# Terrence Barnes Jr.
# 12/2/2026
# P5LAB
# This program simulates a self-checkout machine and calculates the change owed to a customer.

# Pseudocode:
# 1. Import the random module.
# 2. Generate a random purchase total between $0.01 and $100.00.
# 3. Display the amount owed by the customer.
# 4. Ask the customer to enter the amount of cash they will pay.
# 5. Calculate the change owed to the customer.
# 6. Call the disperse_change() function.
# 7. Calculate dollars, quarters, dimes, nickels, and pennies.
# 8. Display the change breakdown.

import random


def disperse_change(change):

    change = round(change * 100)

    dollars = change // 100
    change = change % 100

    quarters = change // 25
    change = change % 25

    dimes = change // 10
    change = change % 10

    nickels = change // 5
    change = change % 5

    pennies = change

    if dollars > 0:
        print(f"{dollars} dollar(s)")

    if quarters > 0:
        print(f"{quarters} quarter(s)")

    if dimes > 0:
        print(f"{dimes} dime(s)")

    if nickels > 0:
        print(f"{nickels} nickel(s)")

    if pennies > 0:
        print(f"{pennies} penny/pennies")


def main():

    amount_owed = round(random.uniform(0.01, 100.00), 2)

    print(f"You owe: ${amount_owed:.2f}")

    cash = float(input("How much cash will you put into the self-checkout? "))

    change = cash - amount_owed

    if change < 0:
        print("Insufficient funds.")
    else:
        print(f"Change owed: ${change:.2f}")

        disperse_change(change)


if __name__ == "__main__":
    main()
