Num = int(input("Enter a Number : "))

if Num > 1:
    for i in range(2, Num):
        if (Num % i) == 0:
            print(Num, "is not a Prime Number")
            break
    else: #for loop else block executes when the loop is not terminated by a break statement
        print(Num, "is a Prime Number")