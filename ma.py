class bank:
    def __init__(self,acc_no,name,age,balance):
        self.acc_no = acc_no
        self.name = name
        self.age = age
        self.balance = balance
    def create(self):
        print("--------------Account Created------------")
        print("Account No :",self.acc_no)
        print("Name :",self.name)
        print("Age :",self.age)
        print("Balance :",self.balance)
    def display(self):
       
        print("Account No :",self.acc_no)
        print("Name :",self.name)
        print("Age :",self.age)
        print("Balance :",self.balance)
        print("--------------------------------------------")

    def withdraw(self,amt):
        self.amt=amt
        if self.balance-self.amt <= 1000:
            print("Minimum balance should be maintained!")
        else:
            print("Withdrawn successfully")
            self.balance=self.balance-self.amt
            print("Balance :",self.balance)
    def deposit(self,amt):
        self.amt=amt
        print("amount deposited")
        self.balance=self.balance+self.amt
        print("Balance :",self.balance)
accounts = []
acc_no = 1001
while True:
    print("------------Welcome to bank----------------------")
    print("1.create account")
    print("2.deposit")
    print("3.withdraw")
    print("4.view all accounts")
    print("5.search for account")
    print("6.Delete account")
    print("7.Transfer money")
    print("8.Exit")

    ch = int(input("\nEnter choice:"))
    if ch == 1:
        name=input("\nEnter name:")
        age=int(input("Enter age:"))
        balance=int(input("Enter initial balance:"))
        b=bank(acc_no,name,age,balance)
        b.create()
        accounts.append(b)
        acc_no +=1
    elif ch == 2:
        acc = int(input("\nEnter account Number:"))
        flag = False
        for account in accounts:
            if account.acc_no == acc:
                amt = int(input("Enter amount:"))
                account.deposit(amt)
                flag = True
        if not flag:
            print("account does not exist")
    elif ch == 3:
        acc = int(input("\nEnter account Number:"))
        flag = False
        for account in accounts:
            if account.acc_no == acc:
                amt = int(input("Enter amount:"))
                account.withdraw(amt)
                flag = True
        if not flag:
            print("account does not exist")
    elif ch == 4:
        print("-----------------Account Details---------------------------")
        for account in accounts:
            account.display()
    elif ch == 5:
        new = int(input("\nEnter account number :"))
        flag = False
        for account in accounts:
            if account.acc_no == new:
                account.display()
                flag = True
        if not flag:
            print("Not found!")
    elif ch == 6:
        new = int(input("\nEnter account number :"))
        flag = False
        for account in accounts:
            if account.acc_no == new:
                print(f" account no {new} Deleted successfully")
                accounts.remove(account)
                flag = True
        if not flag:
            print("Not found!")
    elif ch == 7:
        print("\nEnter account no and amount")
        new_acc = int(input("From account No :"))
        new_acc2 = int(input("To account No :"))
        amt1 = int(input("Amount :"))
        flag = False
        for account in accounts:
            if account.acc_no == new_acc:
                if account.balance-amt1>=1000:
                    account.balance -= amt1
                    flag = True
                    print("\n---------Account summary---------")
                    print("\naccount no:",account.acc_no)
                    print("Balance :",account.balance)
                if not flag :
                    print("Minimum balance should be maintained!")
                    break
            if account.acc_no == new_acc2:
                account.balance += amt1
                print("\naccount no:",account.acc_no)
                print("Balance :",account.balance)
                flag = True
            if not flag:
                print("Not found!")
    else:
        print("\nExiting bye......"
              "\nthank you for transaction")
        break

