import json

# 1. Using JSON:
x = '{ "name": "Excali", "age":20, "area": "Nod-Krai", "element": "Havoc", "sleepy" : true, "helps" : null}'

## Parse x:
y = json.loads(x)

## Result: Python dictionary
print("1. Using JSON")
print(y)


#2. json.dumps()
# dictionary:
z = { "name": "Excali", "age":20, "area": "Nod-Krai", "element": "Havoc", "sleepy" : True, "helps" : None}

#convert into JSON:
a = json.dumps(z)

#result: JSON string (notice the differences)
print("2. Using JSON using json.dumps()")
print(a)

#3. Polymorphism -> Inheritance
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start(self):
        print(f"The vehicle {self.model} has started silently.")

class Car(Vehicle):
    pass

class Motorcycle(Vehicle):
    def start(self):
        print(f"The motorcycle {self.brand} {self.model} roars to life!")

car = Car("Mitsubishi", "Lancer")
motorcycle = Motorcycle("Honda", "Click")

print("\n3. Polymorphism")
for x in (car, motorcycle):
    x.start()