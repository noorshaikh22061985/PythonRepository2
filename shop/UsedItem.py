from Item import Item


class UsedItem(Item):

    def __init__(self, c, p, d):
        super().__init__(c, p)
        self.discount_value = d

    def discount(self):
        return self.discount_value

    def set_discount(self, value):
        self.discount_value = value

    def selling_price(self):
        price = super().selling_price()
        return price * (1 - self.discount_value / 100)