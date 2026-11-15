class Account():
    def __init__(self,name,balance,id,date):
        self.name = name
        self.balance = balance
        self.__id = id
        self.date = date

    def greet(self): # welcoming the client
        print(f"Hello {self.name}, Welcome to your bank account ! ")
    
    def deposit(self,amount,date): # method to add an amount of your account
        history = {"Montant " : +amount, "Date" : date}
        self.balance += amount
        print(f"Amount added successfully, the {self.date}")
        for key,montant in history.items():
            print(f"{key} : {montant}")
        

    def withdraw(self,amount,date): # method to withdraw an amount of money
        history = {"Montant " : -amount, "Date" : date}
        self.balance -= amount
        print("Amount withdrawed successfully !")
        for key,montant in history.items():
                    print(f"{key} : {montant}")

    

    @property # allows to access the method like an attribut (show and modify) 
    def get_balance(self):
        return self.balance # only use to have the balance of the bank account

    @property
    def get_id(self): 
        return self.__id

    
    