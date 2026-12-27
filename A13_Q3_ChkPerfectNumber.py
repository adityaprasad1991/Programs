Num = int(input("Enter a number :"))
sum = 0

for i in range(1, Num):
    if Num % i == 0:
        sum = sum + i

if sum == Num:
    print(Num, "is a perfect number.")
else:
    print(Num, "is not a perfect number.")