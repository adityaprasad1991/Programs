Min = lambda a, b: a if a < b else b

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print("The minimum of", a, "and", b, "is :", Min(a, b))