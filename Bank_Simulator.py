from Bank_Account import CompteBancaire, CompteCourant,CompteEpargne

account_1 = CompteBancaire("Antoine",250,"94234783498756","15/11/2026","1234")
account_1.greet()
account_1.deposit(200,"15/11/2026")
account_1.deposit(25,"16/11/2026")
account_1.withdraw(1000,"16/11/2026") 
print(f"Voici l'ID du 1er compte : {account_1.get_id} et voici son solde : {account_1.get_balance} €.")

account_2 = CompteCourant("Kimuili",550,"942347834398756","15/11/2026","4567")
account_2.greet()
account_2.deposit(200,"15/11/2026")
account_2.deposit(25,"16/11/2026")
account_2.withdraw(45,"16/11/2026") 
print(f"Voici l'ID du 2nd compte : {account_2.get_id} et voici son solde : {account_2.get_balance} €.")


account_3 = CompteEpargne("Daniel",1500,"09876548765","12/12/12","8901")
account_3.pea()
print(f"Voici l'ID du 3ème compte : {account_3.get_id} et voici son solde : {account_3.get_balance} €.")

account_1.transfert_to(account_2,45,"19/12/2026")
account_1.transfert_to(account_3,675,"19/12/2026")
account_2.transfert_to(account_1,67,"19/12/2026")
# account_2.transfert_to(account_2,85,"19/12/2026")  Un virement à soi-même ne fonctionne pas ! 
