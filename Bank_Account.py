class CompteBancaire():
    def __init__(self,name,balance,id,date):
        self.name = name
        self._balance = balance
        self._id = id
        self.date = date

    def greet(self): # welcoming the client
        print(f"Hello {self.name}, Welcome to your bank account ! ")
    
    def deposit(self,amount,date): # method to add an amount of your account
        history = {"Montant " : +amount, "Date" : date}
        self._balance += amount
        print(f"Amount added successfully, the {self.date}")
        for key,montant in history.items():
            print(f"{key} : {montant}")
        

    def withdraw(self,amount,date): # method to withdraw an amount of money
        history = {"Montant " : -amount, "Date" : date}
        self._balance -= amount
        if (self._balance < 0):
             print("Vous êtes à découvert ! Vous ne pouvez pas retirer d'argent !")
        else : 
            print("Amount withdrawed successfully !")
            for key,montant in history.items():
                    print(f"{key} : {montant}")

    

    @property # allows to access the method like an attribut (show and modify) 
    def get_balance(self):
        return self._balance # only use to have the balance of the bank account

    @property
    def get_id(self): 
        return self._id

class CompteCourant(CompteBancaire):

    def greet(self):
        print(f"Hello {self.name}, Welcome to your Current Account ! ") #herits and also permitts to do all operations 

    def withdraw(self,amount,date):
         shopping = input("Veuillez rentrer le nom de la boutique : ")
         history = {"Montant " : -amount, "Date" : date, "Place " : shopping}
         self._balance -= amount
         if (self._balance < 0):
            print("Vous êtes à découvert ! Vous ne pouvez pas retirer d'argent !")
         else : 
            print("Amount withdrawed successfully !")
            for key,montant in history.items():
                print(f"{key} : {montant}")






class CompteEpargne(CompteBancaire):
    pass #herits and also allowed to invest money 

class ComptePro(CompteBancaire):
    pass #herits and also deals with firms 