Day = int(input("enter the day number(1-7)"))
if Day == 1 or Day == 7:
    print("the day of the wekend")
elif Day > 1 and Day <7:
    print("the day of the weekday")
else:
    print("invalid day number")

