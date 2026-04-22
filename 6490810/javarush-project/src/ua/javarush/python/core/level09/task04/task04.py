# Банкір.

# Створіть клас BankAccount з конструктором, який приймає параметри account_number та initial_balance.
# Додайте метод deposit(amount), який поповнює рахунок, і метод withdraw(amount), який знімає кошти з рахунку.
# Створіть об'єкт цього класу та виконайте кілька операцій поповнення та зняття коштів.

# Напишіть тут ваш код

class BankAccount:
    def __init__(self, account_number, initial_balance):
        self.account_number = account_number
        self.balance = initial_balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount


account = BankAccount("123456", 1000)
account.deposit(500)
account.withdraw(300)
print(account.balance)