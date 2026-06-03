from abc import ABC, abstractmethod

class Profitable(ABC):

    # Constant variable
    DEFAULT_RATE = 6.0

    @abstractmethod
    def add_interest(self, period):
        """
        Calculates and adds interest to balance of this account.

        :param period: Duration in years for which interest
                       is to be calculated.
        :return: The added interest
        """
        pass