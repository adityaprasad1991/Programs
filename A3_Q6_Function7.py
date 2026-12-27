import sys

def main():
    UserInput = input("Enter a Value :")

    print ("User Input :",UserInput)
    print("Data Type :",type(UserInput))
    print("Memory Address :",id(UserInput))
    print("Size in Bytes :",sys.getsizeof(UserInput))

if __name__ == "__main__":
    main()
