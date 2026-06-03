from entelens.Banker import Banker
from entelens.Profitable import Profitable


class BankingTest3:

    @staticmethod
    def get_total_balance(accounts):
        """
        Calculate total balance of all accounts
        """
        total = 0

        for account in accounts:
            total += account.get_balance()

        return total

    @staticmethod
    def pay_annual_interest(accounts):
        """
        Add annual interest to profitable accounts
        """
        for account in accounts:

            # Check if account implements Profitable
            if isinstance(account, Profitable):
                account.add_interest(1)

    @staticmethod
    def main():

        # Create banker object
        b = Banker.get_banker()

        # Create account list
        bank = [None] * 4

        bank[0] = b.open_account(9500, True)
        bank[1] = b.open_account(10000, False)
        bank[2] = b.open_account(10000, False)
        bank[3] = b.open_account(9500, True)

        # Add annual interest
        BankingTest3.pay_annual_interest(bank)

        # Print account details
        for account in bank:
            print(
                f"{account.get_id()}\t"
                f"{account.get_balance()}"
            )

        # Print total balance
        print(
            f"Total balance : "
            f"{BankingTest3.get_total_balance(bank)}"
        )


# Program execution
if __name__ == "__main__":
    BankingTest3.main()