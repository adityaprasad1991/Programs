def ChkGreater(No1,No2):
    if No1 > No2:
        print("Number", No1," Is Greater")
    elif No2> No1:
        print("Number",No2,"Is Greater")
    else:
        print ("Both Number are Equal", No1, "==", No2)

def main():
    No1 = int(input ("Enter 1st Number : "))
    No2 = int(input("Enter 2nd Number : "))
    ChkGreater(No1, No2)

if __name__ == "__main__":
    main()
