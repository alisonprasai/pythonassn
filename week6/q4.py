class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price):
        self.items.append({"name": name, "price": price})

    def total_price(self):
        total = 0
        for item in self.items:
            total += item["price"]
        return total


cart = ShoppingCart()
cart.add_item("notebook", 120)
cart.add_item("pen", 25)
cart.add_item("backpack", 1500)
cart.add_item("water bottle", 350)
cart.add_item("headphones", 2200)

print(cart.total_price())