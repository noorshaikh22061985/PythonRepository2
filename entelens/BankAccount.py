from abc import ABC
from entelens.Account import Account


class BankAccount(Account, ABC):

    def __init__(self):
        self.id = ""
        self.balance = 0.0

    def get_id(self):
        return self.id

    def get_balance(self):
        return self.balance

    def deposit(self, amount):
        self.balance += amount