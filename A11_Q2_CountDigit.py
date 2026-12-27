Num = int(input("Enter a Number : "))
count = 0

while Num > 0:
    Num = Num // 10 # // - floor division operator is used to remove the last digit from the number
    count = count + 1 # increment the count variable by 1 for each digit removed until the number becomes 0

print("The Number of Digits in the Number is:", count)