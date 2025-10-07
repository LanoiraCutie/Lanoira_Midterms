class Person:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname

    def printname(self):
        print(self.firstname, self.lastname)

#(Parent Class)
x = Person("Lanoira", "Cutie")
x.printname()

class Student(Person):
    def __init__(self, fname, lname, year):
        super().__init__(fname, lname)
        #or Person.__init__(fname, lname)
        self.graduationyear = year
    def welcome(self):
        print("Welcome", self.firstname, self.lastname, "to the class of", self.graduationyear)

x = Student("Lanoira", "Cutie", 2027)
x.welcome()

mytuple = ("Cartethyia", "Rover", "Ciacconaiah")
myit = iter(mytuple)
print("\nnext()")
print(next(myit))
print(next(myit))
print(next(myit))
print("\nbut simply do this")
for x in mytuple:
    print(x)

class Nummers:
    def __iter__(self):
        self.i = 1
        return self

    def __next__(self):
        if self.i <= 20:
            x = self.i
            self.i += 1
            return x
        else:
            raise StopIteration

myclass = Nummers()
myiter = iter(myclass)

print("\n Iteration and StopIteration")
for x in myiter:
    print(x)

