class Account:
    def __init__(self, name, bal, acc):
        self.name = name
        self.balance = bal
        self.account_no = acc

    #debit method
    def debit(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Rs.", amount, "was debited")
            print("total balance = ", self.get_balance())

    #credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credited")
        print("total balance = ", self.get_balance())

    def get_balance(self):
        return self.balance
    
acc1 = Account("Anushka", 10000, 1234)
print("Account holder: ", acc1.name)
    
while True:
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amount = int(input("Enter amount to deposit: "))
        acc1.credit(amount)

    elif choice == 2:
        amount = int(input("Enter amount to withdraw: "))
        acc1.debit(amount)

    elif choice == 3:
        print(acc1.get_balance())

    elif choice == 4:
        print("Thank you for using the banking system!")
        break

    else:
        print("Invalid choice")