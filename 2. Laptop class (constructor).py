class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

l = Laptop("HP", 50000)
print(l.brand, l.price)