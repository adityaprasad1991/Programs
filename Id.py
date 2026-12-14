a = 10
b = 10

c= [10]
d= [10]

print("ID of a:", id(a))
print("ID of b:", id(b))
print("ID of c:", id(c))
print("ID of d:", id(d))

print("a Value:", a)
print("b Value:", b)
print("c Value:", c)
print("d Value:", d)

print("Type of a:", type(a))
print("Type of b:", type(b))
print("Type of c:", type(c))
print("Type of d:", type(d))

print("Integer Are a and b the same object?", id(a) == id(b))  # True, because both a and b point to the same integer object
print("List Are c and d the same object?", id(c) == id(d))  # False, because c and d are different list objects