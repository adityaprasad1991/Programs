def calculation(a,b):
    return a * b

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = calculation(num1, num2)
    print("Multiplication is:", result)

if __name__ == "__main__":
    main()