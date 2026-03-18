number = input("Enter a number: ")

try:
    number = int(number)
    print("Your number is:", number)

except ValueError:
    print("You entered incorrect data, please enter a number")