class Vehicle:
    def Vehicle_info(self):
        print("Inside Vehicle class")

class Car(Vehicle):
    def car_info(self):
        print("Inside Car class")

class RaceCar(Car):
    def racecar_info(self):
        print("Inside RaceCar class")

c1 = RaceCar()

c1.Vehicle_info()
c1.car_info()