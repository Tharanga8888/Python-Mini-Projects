def show_balance(balance):
    print(f"Your balance is ${balance:.2f}")

def deposite():
    amount = float(input("Enter the deposite amount: "))

    if amount < 0:
        print("That's is not valid amount!!")
        return 0
    else:
        return amount

def withdraw(balance):
    amount = float(input("Enter the withdraw amount: "))

    if amount > balance:
        print("Insufficient funds")
        return 0
    elif amount < 0:
        print("That's is not valid amount!!")
        return 0
    else:
        return amount


def main():
    balance = 0
    is_running = True

    while is_running:
        print("*********************")
        print("   Banking Program   ")
        print("*********************")
        print("1.Show Balance")
        print("2.Deposite")
        print("3.Withdraw")
        print("4.Exit")
        print("*********************")

        choice = input("Enter Your Action Choice: ")

        if choice == '1':
            show_balance(balance)
        elif choice == '2':
            balance += deposite()
        elif choice == '3':
            balance -= withdraw(balance)
        elif choice == '4':
            print("Thanks for banking with us!!")
            is_running = False
        else:
            print("That is not a valid choice!")

if __name__ == '__main__':
    main()