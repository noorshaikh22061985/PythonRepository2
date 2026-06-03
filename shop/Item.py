class Item:
    count = 0  # Static variable

    def __init__(self, c=0, p=0):
        self.id = 101 + Item.count
        Item.count += 1
        self.cost = c
        self.profit_value = p

    def get_id(self):
        return self.id

    def get_cost(self):
        return self.cost

    def set_cost(self, value):
        self.cost = value

    def profit(self):
        return self.profit_value

    def set_profit(self, value):
        self.profit_value = value

    def selling_price(self):
        total = self.cost * (1 + self.profit_value / 100)
        return total


# Create object
item1 = Item(5000, 20)

print("ID:", item1.get_id())
print("Cost:", item1.get_cost())
print("Profit:", item1.profit())
print("Selling Price:", item1.selling_price())