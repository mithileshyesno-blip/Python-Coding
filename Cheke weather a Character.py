character = input ("enter a character   ")

if character.islower():
    print("the character is lowercase")
elif character.isupper():
    print("the character is uppercase")
elif character.isdigit():
    print("the character is a digit")
else:
    print("the character is a space")