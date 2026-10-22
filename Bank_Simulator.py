from Bank_Account import Account

account_1 = Account("Antoine",250,"94234783498756")
account_1.greet()
account_1.deposit(200)
account_1.withdraw(30) 
print(account_1.balance)
print(account_1.get_id())




