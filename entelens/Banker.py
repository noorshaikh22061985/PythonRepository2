from entelens.SavingsAccount import SavingsAccount
from entelens.CurrentAccount import CurrentAccount


class Banker:

    singleton = None

    def __init__(self):
        self.count = 0

    @staticmethod
    def get_banker():
        if Banker.singleton is None:
            Banker.singleton = Banker()

        return Banker.singleton

    def open_account(self, amount, savings=True):

        if savings:
            acc = SavingsAccount()
        else:
            acc = CurrentAccount()

        acc.id += str(1001 + self.count)
        self.count += 1

        acc.deposit(amount)

        return acc