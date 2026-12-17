def add_expenses():
    while True:
        name=input('Enter expense name:')
        try:
            amount=input('Enter amount:')
            if not amount.isdigit():
                raise ValueError("Please enter a valid number.")
        except ValueError as e:
            print(e)
            continue
        else:
            break
    with open('expenses.txt','a')as file:
        file.write(name + ',' + amount + '\n')
    print('Expense is added successfully!')
  
def view_expenses():
    try:
        with open('expenses.txt','r')as file:
            items=file.readlines()
        if not items:
            print('No expense record found')
            choice=input('Do you want to add an expenses(y/n)')
            if choice.lower()=='y':
                add_expenses()
            else:
                print('Exit')
        else:
            print('\n Your Expenses:')
            total=0
            for line in items:
                name, amount=line.strip().split(',')
                amount=int(amount)
                print(name,amount)
                total=total+amount
            print('Total Expenses:',total)
    except FileNotFoundError:
        print('No Expense record found.')
        choice=input('Do you want to add an expense(y/n)')
        if choice.lower()=='y':
            add_expenses()
        else:
            print('Exit')
                  
while True:
    print('\n=====Expense Tracker=====')
    print('1. Add Expense.')
    print('2. View Expenses.')
    print('3. Exit.')
    choice=input('Enter your choice:').strip()
    if choice=='1':
        add_expenses()
    elif choice=='2':
        view_expenses()
    elif choice=='3':
        print('Exit.')
        break
    else:
        print('Invalid choice.')
        again=input('Do you want to try again(y/n)?').strip()
        if again.lower()=="y":
            continue
        else:
            print('Exit')
            break