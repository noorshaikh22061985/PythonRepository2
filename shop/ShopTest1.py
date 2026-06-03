from Item import Item
from UsedItem import UsedItem
from AntiqueItem import AntiqueItem


class ShopTest1:

    @staticmethod
    def emi(i):
        total = 1.15 * i.selling_price()
        return total / 12


def main():
    pc = Item()
    pc.set_cost(15000)
    pc.set_profit(50)

    ac = UsedItem(15000, 50, 20)
    ai = AntiqueItem(15000, 50, 20, 50)

    print("Selling Price Of Pc is", pc.selling_price(),
          "and EMI is", ShopTest1.emi(pc))

    print("Selling Price Of Ac is", ac.selling_price(),
          "and EMI is", ShopTest1.emi(ac))

    print("Selling Price Of Antique Item is", ai.selling_price(),
          "and EMI is", ShopTest1.emi(ai))


if __name__ == "__main__":
    main()