
class Account:
    def __init__(self,account_no,owner,balance,):
        self.account_no=account_no
        self.owner=owner
        self.__balance=balance
        self.transaction=[]
    def get_balance(self):
        return self.__balance
    def set_balance(self,new_balance):
       self.__balance=new_balance 
    def __str__(self):
       return (
            f"Account Number : {self.account_no}\n"
            f"Owner Name : {self.owner.name}\n"
            f"CNIC : {self.owner.cnic}\n"
            f"Phone : {self.owner.phone_no}\n"
            f"Balance : {self.get_balance()}"
           )
    def __eq__(self, other):
        if( self.account_no==other.account_no):
           return True
        else:
           return False
    def withdraw(self):
        amount=int(input("Enter the Amount you want to withdraw  : "))
        if (self.get_balance()==0 or self.get_balance()<amount):
            print("insufficient balance")
        else:
            remaining= self.get_balance()-amount
            self.set_balance(remaining)
            self.transaction.append(f" Withdraw amount : {amount}")
            print(f"withdrawal successfull. remaining balance is {self.get_balance()} ")
            
    def deposit(self):   
        amount=int(input("Enter the Amount you want to deposit  : "))
        
        remaining= self.get_balance()+amount
        self.set_balance(remaining)
        self.transaction.append(f" deposit amount : {amount}")
        print(f"Deposit successfull. current balance is {self.get_balance()} ")
     
class SavingAccount(Account):
    interest = 5
    def interest_rate(self):
        interest = self.get_balance() * self.interest / 100
        self.set_balance(self.get_balance() + interest)
        print(f"Interest Added Successfully and updated balance is : {self.get_balance()}")
        self.transaction.append(f"interest amount added :  {interest}" )
   
class CurrentAccount(Account):
    draft_amount=10000
    # def draft_limit(self):
    #       print(f"your current balance is : {self.get_balance()}")
    #       print(f"Total draft amount is : {self.draft_amount}")
    #       self.total_withdraw=self.get_balance() + self.draft_amount
    #       print(f"the tootal amount you can withdraw is : {self.total_withdraw}")
         
          
    def withdraw(self):
        print(f"your current balance is : {self.get_balance()}")
        print(f"Total draft amount is : {self.draft_amount}")
        total_withdraw=self.get_balance() + self.draft_amount
        print(f"the tootal amount you can withdraw is : {total_withdraw}")
        amount=int(input("Enter the Amount you want to withdraw  : "))    
          
        if (amount > total_withdraw or total_withdraw==0):
              print("insuffiicient balance")
        else:
              remaining=self.get_balance()-amount
              self.set_balance(remaining)
              self.transaction.append(f" Withdraw amount : {amount}")
              print(f"withdraw successfull. current balance is {self.get_balance()} ")