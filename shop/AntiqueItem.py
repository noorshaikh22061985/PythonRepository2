from UsedItem import UsedItem


class AntiqueItem(UsedItem):

    def __init__(self, c, p, d, s):
        super().__init__(c, p, d)
        self.sale = s

    def get_sale(self):
        return self.sale

    def set_sale(self, value):
        self.sale = value

    def selling_price(self):
        price = super().selling_price()
        return price / self.sale