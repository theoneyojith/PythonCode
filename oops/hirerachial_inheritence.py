class Vehicle:
    def info(self):
        print("This is vehicle")

class Car(Vehicle):
    def car_info(self, name):
        print("This is car")
        print(f"This is {name}")
class Truck(Vehicle):
    def truck_info(self, name):
        print("This is truck")
        print(f"This is {name}")

obj1 = Car()
obj1.info()
obj1.car_info("Ferrari")

obj2 = Truck()
obj2.info()
obj2.truck_info("Tata")