expenses = []

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        category = input("Enter expense category: ")
        amount = float(input("Enter amount: "))

        expense = {
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        print("Expense added successfully!")

    elif choice == "2":

        if len(expenses) == 0:
            print("No expenses recorded.")

        else:
            print("\nYour Expenses:")

            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. {expense['category']} - ₹{expense['amount']}")

    elif choice == "3":

        total = 0

        for expense in expenses:
            total += expense["amount"]

        print(f"\nTotal Expense: ₹{total}")

    elif choice == "4":

        print("Exiting Expense Tracker...")
        break


    else:
        print("Invalid choice! Please try again.")
