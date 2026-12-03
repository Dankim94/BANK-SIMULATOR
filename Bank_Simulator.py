from Bank_Account import CompteBancaire, CompteCourant

account_1 = CompteBancaire("Antoine",250,"94234783498756","15/11/2026")
account_1.greet()
account_1.deposit(200,"15/11/2026")
account_1.deposit(25,"16/11/2026")
account_1.withdraw(1000,"16/11/2026") 
print(f"Voici l'ID du 1er compte : {account_1.get_id} et voici son solde : {account_1.get_balance} €.")

account_2 = CompteCourant("Kimuili",550,"942347834398756","15/11/2026")
account_2.greet()
account_2.deposit(200,"15/11/2026")
account_2.deposit(25,"16/11/2026")
account_2.withdraw(45,"16/11/2026") 
print(f"Voici l'ID du 2nd compte : {account_2.get_id} et voici son solde : {account_2.get_balance} €.")



