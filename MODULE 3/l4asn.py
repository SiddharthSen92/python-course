try:
    age = int(input("Enter your age: "))

    if age <= 0:
        print("Invalid age! Please enter a correct age.")
    elif age % 2 == 0:
        print("Your age is EVEN.")
    else:
        print("Your age is ODD.")

except ValueError:
    print("Error! Please enter a valid number.")