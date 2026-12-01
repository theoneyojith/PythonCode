class dog:
    def __init__(self, breed, name):
        self.breed = breed
        self.name = name
    def breeding(self):
        return self.breed
    def naming(self):
        return self.name
d1 = dog("German Shepherd", "Rex")
d2 = dog("Labrador", "Buddy")
d3 = dog("Beagle", "Charlie")
d4 = dog("Poodle", "Max")
d5 = dog("Bulldog", "Rocky")
print(f"Dog 1: Breed = {d1.breeding()}, Name = {d1.naming()}")
print(f"Dog 2: Breed = {d2.breeding()}, Name = {d2.naming()}")
print(f"Dog 3: Breed = {d3.breeding()}, Name = {d3.naming()}")
print(f"Dog 4: Breed = {d4.breeding()}, Name = {d4.naming()}")
print(f"Dog 5: Breed = {d5.breeding()}, Name = {d5.naming()}")