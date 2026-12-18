# Laboratory 6 - Installment 6
# Author: Lauren Mark F. Dela Torre
# Every job a function


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\t     EXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Say goodbye to the user, then print the footer."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Lauren Mark F. Dela Torre | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on a subtotal."""
    return subtotal * tax_percent / 100


def size_message(amount):
    """Return a message describing how big an expense is."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for a new expense, add it to the list and save the file."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print("  " + size_message(amount))


def show_expenses(expenses):
    """Print every expense, numbered."""
    if len(expenses) == 0:
        print("  No expenses yet.")
        return
    number = 1
    for expense in expenses:
        print(f"  {number}. {expense['item']} ({expense['category']}):\t${expense['amount']}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Print the count, totals and budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal += expense["amount"]
    tax = calculate_tax(subtotal, tax_percent)
    grand_total = subtotal + tax
    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal}")
    print(f"  Tax ({tax_percent}%):\t${tax}")
    print(f"  Grand total:\t${grand_total}")
    if grand_total > budget:
        print(f"  Over budget by ${grand_total - budget}!")
    elif grand_total > budget * 0.9:
        print(f"  Careful: only ${budget - grand_total} left.")
    else:
        print(f"  Within budget. ${budget - grand_total} left.")


def main():
    """Run the whole expense tracker."""
    print_banner()
    expenses = []
    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")
    while True:
        print_menu()
        choice = input("Choose 1-4: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()
