# casting
x = 3
y = str(3)
z = float(3)
print('1. Cast Types: x, y, z')
print(type(x))
print(type(y))
print(type(z))

# Unpacking a collection
beenie = ["Aiah", "Mikha", "Colet"]
x, y, z = beenie
print("\n2. Unpacking collection: from the type above")
print(x, y, z)

global name
name = "Lanoira"
def myname():
    print("My name is " + name)
print("\n3. Usage of global variables: with usage of functions")
myname()

a = """\n4. This is a multiline string.
Do not believe me?
Edi do not."""
print(a)

print("\n5. Looping to a string: using name")
for x in name:
    print(x)

print("\n6. Getting length of string (name)")
print(len(name))

print("\n7. Checking a string(a) returns a boolean")
print("Do" in a)

print("\n8. Slicing string: name")
print(name[3:6])
print(name[:5])
print(name[3:])

print("\n9. Lower Case")
print(name.lower())

print("\n10. Upper Case")
print(name.upper())

print("\n11. Replacing a String")
print(name.replace('a', 'e'))

print("\n12. Splitting a String")
print(name.split("o"))

print("\n13. Concatenating a String")
x, y, z = beenie
con = x + " and " + y
print(con)

x = [1, 23, 45, 67]
if 1 in x:
    print('\nblyad')