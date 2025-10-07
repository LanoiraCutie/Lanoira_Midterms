print("1. User input")
username = input("enter username: ")
print("Hello, " + username)

print("\n2. Lists")
beenie = ["Aiah", "Mikha", "Colet"]
print(beenie)

print("\n3. Sets")
set = {"Carte", "Rover", "Ciaconnaiah"}
print(set)

print("\n4. Dictionaries")
dictionary = {
    "name": "Lanoira",
    "age": 22,
    "height": 70,
}
print(dictionary)

print("\n5. If Functions ft while and continue/break")
while True:
    x = input("enter x: ")
    y = input("enter y: ")
    try:
        x = int(x)
        y = int(y)
    except ValueError:
        print("put a number blyad")
        continue
    break
if x > y:
    print("x is greater than y")
elif x < y:
    print("x is less than y")
else:
    print("x is equal to y")

print("\n6. Short Hand If")
print("x is greater than y") if x > y else print("x is less than or equal to y")

print("\n7. F-Strings and {Placeholders}")
name = dictionary["name"]
age = dictionary["age"]
height = dictionary["height"]
txt = f"My name is {name} and my age is {age} years old and my height is {height:.2f} meters"
print(txt)

print("\n8. Lambda")
def fuction(x):
    return lambda y: y ** x
square = fuction(3)
print(square(5))

print("\n10. _init_(), _str_() Functions")
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"Hi, my name is {self.name}."

    def agefunc(self):
        print(f"I am {self.age} years old")

p1 = Person("Lanoira", 22)
print(p1)
p1.agefunc()
