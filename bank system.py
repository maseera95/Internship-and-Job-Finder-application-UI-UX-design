class BankAccount:
    def __init__(self, account_holder,balance=0):
      self.account_holder = account_holder
      self.balance = balance

    def deposite(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ${amount}. Current balance: ${self.balance}") 
        else:
           print("Deposited amount must be positive")

    def withdraw(self, amount):
       if amount > 0:
          if self.balance >= amount:
             self.balance -= amount
             print(f"withdraw ${amount}. Current balance:${self.balance}")
          else:
             print(f"Insufficient funds. Current balance:${self.balance}")
       else:
          print("withdrawal amount must be  positive.")
    def check_balance(self):
       print(f"Current balance: ${self.balance}")




def main():
    account = BankAccount("maseera",1000)
    while True:
      print("\n=====WELCOME TO DEGITAL BANKING=====")
      print("1.Deposit")
      print("2.Withdraw")
      print("3.Check Balance")
      print("4.Exit")

      #If we take the input as int, when the user enters a string datatype the program will crash 
      #insted of executing the else block, so use string input
      choice = input("Enter option:")

      if choice=='1': 
         amount = float(input("Enter amount: $"))
         account.deposite(amount)
        

      elif choice=='2':
         amount = float(input("Enter amount: $"))#If the users enter text it will throw an error
         account.withdraw(amount)
         

      elif choice=='3':
          account.check_balance()

      elif choice=='4':
         print("exiting the degital banking.....")
         break

      else:
         print("INVALID OPTION!! please try again!")

if __name__=="__main__":
   main()  
    



        




        

    

    