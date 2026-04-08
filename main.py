#Expense Tracker Project

expenses = [] #list of expenses in form of dictionary
print(" Welcome to the Expense Tracker!")

while True:
    print("=======Menu=======")
    print("1. Add an expense")
    print("2. View All expenses")
    print("3. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == '1':
        description = input("Enter the expense description: ")
        amount = float(input("Enter the expense amount: "))
        date = input("Enter the expense date (YYYY-MM-DD): ")
        expenses.append({'description': description, 'amount': amount, 'date': date})
        print("Expense added successfully!")
 
    elif choice == '2':
        if not expenses:
            print("No expenses recorded.")
        else:
            print("\nExpenses:")
            for idx, expense in enumerate(expenses, start=1):
                print(f"{idx}. {expense['description']} - ${expense['amount']} on {expense['date']}")

    elif choice == '3':
        print("Exiting the Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.")