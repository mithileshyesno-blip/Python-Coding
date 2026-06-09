age = int(input("enter your age: "))
if age < 12:
    print("the ticket price is 100")
elif age > 12 and age < 60:
    print("the ticket price is 200")
else:
    print("the ticket price is 150")