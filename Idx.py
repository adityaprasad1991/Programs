a= "Hello"
b= "World"

print("ID of a:", id(a))
print("ID of b:", id(b))

print("a Value:", a)
print("b Value:", b)

print("Type of a:", type(a))
print("Type of b:", type(b))

print("Are a and b the same object?", id(a) == id(b))  # True, because both a and b point to the same string object