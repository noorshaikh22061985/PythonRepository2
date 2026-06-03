import sys
from entelens.Banker import Banker
from entelens.InsufficientFundsException import (
    InsufficientFundsException
)


class BankingTest1:

    @staticmethod
    def main(args):

        b = Banker.get_banker()

        cust = b.open_account(4500)
        vend = b.open_account(0, False)

        try:
            # Default amount if no argument passed
            if len(args) == 0:
                amt = 1000
            else:
                amt = float(args[0])

            cust.transfer(amt, vend)

        except InsufficientFundsException:
            print(
                "Transfer aborted due to lack of funds"
            )

        except Exception as e:
            print("Error:", e)

        print(
            f"Customer's Account ID is "
            f"{cust.get_id()} and "
            f"Balance is {cust.get_balance()}"
        )

        print(
            f"Vendor's Account ID is "
            f"{vend.get_id()} and "
            f"Balance is {vend.get_balance()}"
        )


if __name__ == "__main__":
    BankingTest1.main(sys.argv[1:])