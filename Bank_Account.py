class CompteBancaire():
    def __init__(self,name,balance,id,date,password):
        self.name = name
        self._balance = balance
        self._id = id
        self.date = date
        self._password = password

    def greet(self): # welcoming the client
        access = input("Enter the password to access to your account :")
        if (self._password == access): 
            print(f"Hello {self.name}, Welcome to your bank account ! ")
        else :
            print(f"The password is wrong you can't access to your account !")

    
    def deposit(self,amount,date): # method to add an amount of your account
        history = {"Montant " : +amount, "Date" : date}
        self._balance += amount
        print(f"Amount added successfully, the {self.date}")
        for key,montant in history.items():
            print(f"{key} : {montant}")
        

    def withdraw(self,amount,date): # method to withdraw an amount of money
        history = {"Montant " : -amount, "Date" : date}
        if (self._balance < 0):
             print("Vous êtes à découvert ! Vous ne pouvez pas retirer d'argent !")
             pass
        else : 
            self._balance -= amount
            print("Amount withdrawed successfully !")
            for key,montant in history.items():
                    print(f"{key} : {montant}")

    def transfert_to(self,target,amount,date):
        if (self._balance<0):
            print("Le transfert n'est pas possible ! ")
        elif (not isinstance(target,CompteBancaire)):
            print(f" {target} n'est pas un compte ! ")
            pass
        elif(target == self):
            print("Un virement à soi-même n'est pas possible !")
            pass
        else:
            self.withdraw(amount,date)
            target.deposit(amount,date)


    

    @property # allows to access the method like an attribut (show and modify) 
    def get_balance(self):
        return self._balance # only use to have the balance of the bank account

    @property
    def get_id(self): 
        return self._id

class CompteCourant(CompteBancaire):

    def greet(self):
        access = input("Enter the password to access to your account :")
        if (self._password == access): 
            print(f"Hello {self.name}, Welcome to your Current Account ! ") #herits and also permitts to do all operations 
        else :
            print(f"The password is wrong you can't access to your account !")

    def withdraw(self,amount,date):
         shopping = input("Veuillez rentrer le nom de la boutique : ")
         history = {"Montant " : -amount, "Date" : date, "Place " : shopping}
         if (self._balance < 0):
            print("Vous êtes à découvert ! Vous ne pouvez pas retirer d'argent !")
         else : 
            self._balance -= amount
            print("Amount withdrawed successfully !")
            for key,montant in history.items():
                print(f"{key} : {montant}")

class CompteEpargne(CompteBancaire):

    def withdraw(self,amount,date):
             action = input("Veuillez rentrer le nom de l'action : ")
             history = {"Montant " : -amount, "Date" : date, "Actions " : action}
             if (self._balance < 0):
                print("Vous êtes à découvert ! Vous ne pouvez pas effectuer un ordre !")
             else : 
                self._balance -= amount
                print("Amount withdrawed successfully !")
                for key,montant in history.items():
                    print(f"{key} : {montant}")

    
    def pea(self):
        if (self._balance > 0 ):
            print("Vous pouvez investir dans des actions, ETF, Crypto ou autres")
            action = input("Choisissez l'action dans laquelle vous voulez investir :")
            somme = int(input("Combien souhaitez-vous investir (en €) : "))
            day = input("Rentrez la date sous le format (JJ/MM/AAAA) : ")
            CompteEpargne.withdraw(self, amount = somme,date = day)
            for i in range(1,25):
                somme = somme + 0.25*somme
            print(f"Voici la somme si vous investissez pendant 2 ans : {somme} €")
        else:
            print("Votre solde ne vous permet pas d'investir dans des actions ! ")



    
    def livret_a():
        pass
     #herits and also allowed to invest money 
    
    
class ComptePro(CompteBancaire):
    pass #herits and also deals with firms 


    