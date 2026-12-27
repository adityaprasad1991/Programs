marks = int(input("Enter your marks: "))

if marks > 100 or marks < 0:
    print("Invalid marks. Please enter a value between 0 and 100.")
elif marks >= 90 and marks <= 100:
    print("Your Grade is A")
elif marks >= 70 and marks < 90:
    print("Your Grade is B")
elif marks >= 50 and marks < 70:
    print("Your Grade is C")
elif marks >= 35 and marks < 50:
    print("Your Grade is D")
else:
    print("Failed")