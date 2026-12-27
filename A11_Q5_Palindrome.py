Num = int(input("Enter a Number : "))
Original = Num
Reverse = 0

while Num > 0:
    digit = Num % 10
    Reverse = Reverse * 10 + digit
    Num = Num // 10

if Original == Reverse: # if statement checks if the original number is equal to the reversed number, if they are equal then it is a palindrome number otherwise it is not a palindrome number
    print(Original, "is a Palindrome Number")
else:
    print(Original, "is not a Palindrome Number")