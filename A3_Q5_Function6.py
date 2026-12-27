def add_print(a,b):
    c = a + b
    print("Addition :",c)

def add_return(a,b):
    c = a + b
    return c

def main():
    num1 = int(input("Enter First Number :"))
    num2 = int(input("Enter Second Number :"))

    Ans=add_print(num1,num2)
    print("Show Answer :",Ans)# its retunr none we can not reused it
    
    num3=add_return(num1,num2)# its return a value we can reused it
    print("Addition + 5 :",num3+5)

if __name__ == "__main__":
    main()