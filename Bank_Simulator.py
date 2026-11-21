from Bank_Account import Account

account_1 = Account("Antoine",250,"94234783498756","15/11/2026")
account_1.greet()
account_1.deposit(200,"15/11/2026")
account_1.deposit(25,"16/11/2026")
account_1.withdraw(1000,"16/11/2026") 
print(f"Voici l'ID du 1er compte : {account_1.get_id} et voici son solde : {account_1.get_balance} €.")




