from Item import Item
from UsedItem import UsedItem
from AntiqueItem import AntiqueItem


class ShopTest2:

    @staticmethod
    def total_price(items):
        total = 0
        for item in items:
            total += item.selling_price()
        return total

    @staticmethod
    def total_discount(items):
        total = 0
        for item in items:
            if isinstance(item, UsedItem):
                total += item.discount()
        return total / len(items)

    @staticmethod
    def average_sales(items):
        total = 0
        for item in items:
            if isinstance(item, AntiqueItem):
                total += item.get_sale()
        return total / len(items)


def main():

    items = [
        Item(15000, 100),
        Item(2000, 150),
        UsedItem(15000, 100, 50),
        AntiqueItem(15000, 100, 50, 10),
        Item(25000, 100),
        Item(30000, 150),
        UsedItem(15000, 100, 50),
        AntiqueItem(20000, 100, 50, 10),
        UsedItem(20000, 100, 50),
        AntiqueItem(2000, 100, 50, 10)
    ]

    print("Total Selling Price:",
          ShopTest2.total_price(items))

    print("Total Discount:",
          ShopTest2.total_discount(items))

    print("Average Sales:",
          ShopTest2.average_sales(items))


if __name__ == "__main__":
    main()