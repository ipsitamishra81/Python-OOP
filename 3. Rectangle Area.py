class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length * self.width

# must be outside class
r = Rectangle(5, 4)
print("Area:", r.area())