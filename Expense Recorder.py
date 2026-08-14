# Initialize categories with default expenses of 0
expense = {
    'Transport': 0.0,
    'Groceries': 0.0
}

# Main menu loop
while True:
    print('\n--- Expense Recorder ---')
    print('1. Transport')
    print('2. Groceries')
    print('3. Display')
    print('4. Exit')

    choice = input('\nEnter choice (1-4): ').strip()

    if choice == '1':
        try:
            amount = float(input('Enter expense of transport: '))
            expense['Transport'] = amount
        except ValueError:
            print('Invalid input. Please enter a valid number.')
    elif choice == '2':
        try:
            amount = float(input('Enter expense of groceries: '))
            expense['Groceries'] = amount
        except ValueError:
            print('Invalid input. Please enter a valid number.')
    elif choice == '3':
        print('\n--- Expense Summary ---')
        total_expense = 0.0
        for category, amount in expense.items():
            formatted_amount = int(amount) if amount.is_integer() else amount
            print(f'{category} - {formatted_amount:}')
            total_expense += amount
            print(f'Total: {int(total_expense) if total_expense.is_integer() else total_expense}')

    elif choice == '4':
        print('Exiting the program. Goodbye!')
        break
    else:
        print('Invalid choice. Please select a valid option (1-4).')