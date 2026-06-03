from entelens.BankAccount import BankAccount
from entelens.Profitable import Profitable
from entelens.InsufficientFundsException import (
    InsufficientFundsException
)


class SavingsAccount(BankAccount, Profitable):

    MIN_BALANCE = 500

    def __init__(self):
        super().__init__()
        self.id = "S/A"
        self.balance = self.MIN_BALANCE

    def withdraw(self, amount):
        if self.balance - amount < self.MIN_BALANCE:
            raise InsufficientFundsException()

        self.balance -= amount

    def add_interest(self, period):
        rate = 0 if self.balance < 1000 else 6.0

        interest = (
            self.balance * period * rate
        ) / 100

        self.balance += interest

        return interest