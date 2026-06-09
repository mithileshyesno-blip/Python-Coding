try:
    age = int(input("Enter your age: ").strip())
except ValueError:
    print("Please enter a valid integer.")
else:
    if age >= 18:
        print("older")
    else:
        print("younger")
