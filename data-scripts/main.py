from account import Account,SavingAccount,CurrentAccount
from bank import Bank
from person import Person
# helper function 1
def get_account_number():
    while True:
        try:
            acc_no = int(input("Enter Account Number: "))
            return acc_no
        except ValueError:  
            print("Invalid Account Number")

# helper function 2
def get_balance(): 
    while True:
        try:
            balance = int(input("Enter Total Balance: "))
            if balance < 0:
                print("Invalid Balance Amount")
            else:
                return balance
        except ValueError:
            print("Invalid Balance")

bank1=Bank()
print("Welcome to Al-Habib Bank menu\n")
print("1. Want to create account ")
print("2. Already have a account ")
print("3. show count of account ")
print("4. shows all accounts ")
print("5. Delete account ")
print("6. search account ")

 
    # exception handling
    
while True:
    try:
        choose=int(input("enter 1 , 2 , 3 \n"))
        break
    except:
        print("Wrong choice ")
print("___________________________") 

# CREATING ACCOUNT
if choose==1:                          
    name=input("Enter name : ")
    while True:
        try:
            cnic=int(input("Enter CINC : "))
            break
        except:
            print("Invalid CNIC")
    while True:
        try:
            phone=int(input("Enter Phone No : "))
            break
        except:
            print("Invalid phone number")
    
    person1=Person(name,cnic,phone)
    print("--------------------")
    print("Account Type ")
    print("1. normal account")
    print("2. saving account")
    print("3. current account")

# ACCOUNT TYPES
    # exception handling 

    while True:
        try:
            choose2=int(input("Choose 1  2  3\n"))
            break
        except:
            print("Wrong choice ")
            
    print("___________________")
    
 # NORMAL ACCOUNT
    if(choose2==1):
        print("normal account ")

#  ACCOUNT NUMBER
        acc_no = get_account_number()
 #  BALANCE
        balnce = get_balance()
        account1=Account(acc_no,person1,balnce)
        bank1.add_account(account1)
        print("_____________________________")

# SAVING ACCOUNT
    elif(choose2==2):
        print("Saving Account ")

#  ACCOUNT NUMBER
        acc_no = get_account_number() 
 #  BALANCE
        balnce = get_balance()
# creating account        
        account1=SavingAccount(acc_no,person1,balnce)
        bank1.add_account(account1)
 
#  CURRENT ACCOUNT
    elif(choose2==3):
        print("Current  Account ")
           
#  ACCOUNT NUMBER
        acc_no = get_account_number() 
 #  BALANCE
        balnce = get_balance()
# creating account 
        account1=CurrentAccount(acc_no,person1,balnce)
        bank1.add_account(account1)    

# PERFORMING FUNNCTIONS ON ALREADY EXIST ACCOUNT

elif(choose==2):
    while True:
        try:
            a=int(input("enter account number\n"))
            break
        except:
            print("invalid account number ")
    found=False
    for i in range (len(bank1.accounts)):
        
        if(bank1.accounts[i].account_no==a):
            print("Operation you want to perform ")
            print("1. Withdraw ")
            print("2. deposit ")

# exception handling

            while True:
                try:
                    choose3=int(input("1. Choose 1 or 2"))
                    break
                except:
                    print("Wrong hoice")
            
            found=True
    # withdraw       
            if choose3==1:
                bank1.accounts[i].withdraw()
                bank1.save_data()
    # deposit
            elif choose3==2:
                bank1.accounts[i].deposit()
                bank1.save_data()
    if not found:
        print(" account not found ")           

# TOTAL COUNT OF ACCOUNT OPTION 3

elif(choose==3):
    print("Total accounts are") 
    print(len(bank1))         
    
# SHOW ALL ACOUNTS OPTION 4
    
elif(choose==4):
    bank1.show_account()

# DELETE ACCOUNT OPTION 5
elif(choose==5):
    bank1.del_account()
    

# SEARCH ACCOUNT 6
elif(choose==6):
    bank1.search_account()