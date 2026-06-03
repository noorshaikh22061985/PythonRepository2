from abc import ABC, abstractmethod


# Custom Exceptions
class InsufficientFundsException(Exception):
    pass


class IllegalTransferException(Exception):
    pass


# Abstract Class
class Account(ABC):

    @abstractmethod
    def get_id(self):
        """Returns account ID"""
        pass

    @abstractmethod
    def get_balance(self):
        """Returns account balance"""
        pass

    @abstractmethod
    def deposit(self, amount):
        """Deposits amount into account"""
        pass

    @abstractmethod
    def withdraw(self, amount):
        """
        Withdraws amount from account.
        Raises InsufficientFundsException
        if balance is insufficient.
        """
        pass

    # Final transfer method (logic should not change)
    def transfer(self, amount, other):
        # Prevent transfer to same account
        if other == self:
            raise IllegalTransferException(
                "Cannot transfer money to the same account."
            )

        self.withdraw(amount)  # Withdraw from self account
        other.deposit(amount)  # Deposit into other account