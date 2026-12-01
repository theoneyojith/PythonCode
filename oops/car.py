class car:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year
    def details(self):
        print(f"Car Name: {self.name}, Brand: {self.brand}, Color: {self.color}, Year: {self.year}")
        if self.year < 2000:
            print(self.name, "should go in scrap.")

c1 = car("Model T", "Ford", "Black", 1927)
c2 = car("Civic", "Honda", "Red", 2010)
c1.details()
c2.details()