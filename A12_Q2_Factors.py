Num = int(input("Enter a number :"))

print("The Factors of", Num, "are:")

for i in range(1, Num + 1):
    if Num % i == 0:
        print(i)