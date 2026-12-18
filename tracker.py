
# Laboratory 6 - Installment 6: Every Job a Function
# Author: JUSTINE JOREL JAYAG CARMEN

def print_banner():
    """Print the expense tracker banner."""
    print("=" * 40)
    print(f"{'EXPENSE TRACKER':>27}")
    print(f"{'Know where your money goes.':>35}")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print("\nMAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Display the program footer."""
    print("=" * 40)
    print(f"Made by: JUSTINE JOREL JAYAG CARMEN | Installment 6")


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message based on the expense amount."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for an expense and add it to the list."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))


def show_expenses(expenses):
    """Display all expenses."""
    if len(expenses) == 0:
        print("  No expenses yet.")
    else:
        for i in range(len(expenses)):
            expense = expenses[i]
            print(f"  {i + 1}. {expense['item']} ({expense['category']}):\t${expense['amount']:.1f}")


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    subtotal = 0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print("\nSUMMARY")
    print(f"{'Expenses':<18}{count}")
    print(f"{'Subtotal':<18}${subtotal:.1f}")
    print(f"{'Tax (' + str(tax_percent) + '%)':<18}${tax:.1f}")
    print(f"{'Grand total':<18}${total:.1f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.1f}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left:.1f} left.")
    else:
        print(f"Within budget. ${left:.1f} left.")


def main():
    """Run the expense tracker."""
    expenses = []

    print_banner()

    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"\nWelcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")

        else:
            print("Please choose 1, 2, 3 or 4.")

    print_footer(name)


main()
