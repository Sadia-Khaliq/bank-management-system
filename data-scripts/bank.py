from person import Person
from account import Account,SavingAccount,CurrentAccount

class Bank:
    bank_name = "Al-Habib Bank"

    def __init__(self):
        self.accounts = []
        self.load_data()
    def __len__(self):
        return len(self.accounts)
    
    # FILE I/O WORK
    
    def save_data(self):
        file=open ("accounts.txt","w")
        for account in self.accounts:
            if isinstance(account, SavingAccount):
                account_type = "Saving"
            elif isinstance(account, CurrentAccount):
                account_type = "Current"
            else:
                account_type = "Normal"
            print(account_type)


            file.write(f"{account_type},{account.owner.name},{account.owner.cnic},{account.owner.phone_no},{account.account_no},{account.get_balance()}\n")
        file.close()
    
    def load_data(self):
        file = open("accounts.txt", "r")

        for line in file:
            data = line.strip().split(",")

            account_type = data[0]
            name = data[1]
            cnic= int(data[2])
            phone_no = data[3]
            account_no = int(data[4])
            balance = int(data[5])

            owner = Person(name, cnic, phone_no)

            if account_type == "Saving":
                account = SavingAccount(account_no, owner, balance)

            elif account_type == "Current":
                account = CurrentAccount(account_no, owner, balance)

            else:
                account = Account(account_no, owner, balance)

            self.accounts.append(account)

        file.close()
    
    
    def add_account(self,account):
     
    #  USING __eq__ METHOD
        found=False
        for i in range(len(self.accounts)):
            if account==self.accounts[i]:
                print("Account already exist")
                found=True
                break
        if not found:    
            self.accounts.append(account)
            print("Account Created Successfully!")
            self.save_data()
    
    # showing details
    
    def show_account(self):
        if len(self.accounts) == 0:
            print("No Accounts Found!")
            return

        for i in range(len(self.accounts)):
            print(self.accounts[i])
            print("------------------------")
    
#    deleting accounts
    
    def del_account(self):
        while True:
            a=int(input("Enter Account Number : "))
            if len(self.accounts) == 0:
                print("No Accounts Found!")
                return    
        
            found=False 
            for i in range(len(self.accounts)):
                if (self.accounts[i].account_no==a):
                    found=True
                    self.accounts.remove(self.accounts[i])
                    print("removed succesfulyy")
                    print("----------------------")
                    break
            if found:    
                    self.save_data()   
                    break
            else:
                    print("not found")
                    
    # search account
    def search_account(self):
        while True:
            a=int(input("Enter Account Number : "))
            if len(self.accounts) == 0:
                print("No Accounts Found!")
                return    
        
            found=False
            for i in range(len(self.accounts)):
                if (self.accounts[i].account_no==a):
                    print(self.accounts[i])
                    found=True
                    break
            if found:    
                
                break
            else:
                print("not found")