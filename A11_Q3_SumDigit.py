Num = int(input("Enter a Number  :"))

sum = 0
while Num > 0:
    digit = Num % 10 # % - modulus operator is used to get the last digit of the number
    sum = sum + digit # add the last digit to the sum variable
    Num = Num // 10 # // - floor division operator is used to remove the last digit from the number

print("The Sum of Digits in the Number is:", sum)