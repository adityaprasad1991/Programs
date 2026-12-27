Num = int(input("Enter a Number : "))
Reverse = 0

while Num > 0:
    digit = Num % 10 # % - modulus operator is used to get the last digit of the number
    Reverse = Reverse * 10 + digit # * - multiplication operator is used to shift the digits of the reversed number to the left
    Num = Num // 10 # // - floor division operator is used to remove the last digit from the number

print("The Reversed Number is:", Reverse)