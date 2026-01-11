class Account:
    
    listOfTransactions = [] 
    def __init__(self,name,balance):
        self.balance = balance
        self.name = name
                
    def checkBalance (self):
        print(f"The current balance {self.balance}")
    
    def viewTransactionHistory (self):
        i = 1
        print("--- Transaction History ---")
        for transaction in self.listOfTransactions:
            print(f"{i}. {transaction}")
            i += 1
        print("---------------------------")
            
        
class Transaction ():
    
    typeOfTransaction = ''
    def __init__ (self,account,method,amount):
        self.method = method
        self.amount = amount
        if (method == 1):
            account.balance += amount
            self.typeOfTransaction = "Deposited"
        else:
            account.balance -= amount
            self.typeOfTransaction = "Withdrawn"
            
        account.listOfTransactions.append(self)
        
    def __str__(self):
        return f"{self.typeOfTransaction} : {self.amount}"
        
    
def main ():
    accountAnnie = Account("Annie",0)
    while(True):
        homeScreen()
        userInput = int(input("Enter input here : "))
        match (userInput):
            case 1:
                processTransaction(accountAnnie,1)
            case 2:
                processTransaction(accountAnnie,2)
            case 3:
                accountAnnie.checkBalance()
                input("Go back : ")
            case 4:
                accountAnnie.viewTransactionHistory()
                input("Go back : ")
            case 5:
                return
            case _:
                print("Enter a valid input.")
     
    
def homeScreen ():
    print("--- Your Bank ---")
    print("1.Deposit")
    print("2.Withdraw")
    print("3.Check balance")
    print("4.View Transaction history")
    print("5.Quit")
    print("-----------------")
    print("")
    
def processTransaction(account,method):
    amount = int(input("Enter amount : "))
    transaction = Transaction(account,method,amount)
    print("Success!")
    
main()