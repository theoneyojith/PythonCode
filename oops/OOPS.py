class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def getAge(self):
        return self.age

p1 = person("Yojith", 20)
p_name = p1.name
print("Name: ",p_name)
print("Age: ", p1.getAge())