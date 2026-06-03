import sys
from entelens.Banker import Banker
from entelens.InsufficientFundsException import (
    InsufficientFundsException
)


class BankingTest2:

    @staticmethod
    def main(args):

        # Creating banker object
        b = Banker.get_banker()

        # Create accounts
        cust = b.open_account(4500)
        vend = b.open_account(0, False)

        try:
            # Convert string argument to float
            if len(args) == 0:
                amt = 1000  # default amount
            else:
                amt = float(args[0])

            # Transfer amount
            cust.transfer(amt, vend)

        finally:
            # Always executes
            print(
                f"Customer's Account ID is "
                f"{cust.get_id()} and "
                f"Balance is {cust.get_balance()}"
            )

        # Print vendor details
        print(
            f"Vendor's Account ID is "
            f"{vend.get_id()} and "
            f"Balance is {vend.get_balance()}"
        )


# Program execution
if __name__ == "__main__":
    try:
        BankingTest2.main(sys.argv[1:])

    except InsufficientFundsException:
        print(
            "Transfer aborted due to lack of funds"
        )

    except Exception as e:
        print("Error:", e)