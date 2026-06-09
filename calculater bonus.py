salery = int(input("enter a salery:"))
if salery > 50000:
    print("20% bonus")
elif salery >30000 and salery <= 50000:
    print("10% bonus")
else:
    print("5% bonus")
