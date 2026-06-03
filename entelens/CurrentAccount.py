from entelens.BankAccount import BankAccount


class CurrentAccount(BankAccount):

    def __init__(self):
        super().__init__()
        self.id = "C/A"
        self.balance = 0

    def withdraw(self, amount):
        self.balance -= amount