firstnumber = input("Enter a number")
print("\n")
secondnumber = input("Enter another number")
print("\n")
option = input("Would you like to add, subtract, multiply or divide?")
if option.lower() == "add":
    print("\n")
    print("The answer is",float(firstnumber) + float(secondnumber))
if option.lower() == "subtract":
    print("\n")
    print("The answer is",float(firstnumber) - float(secondnumber))
if option.lower() == "multiply":
    print("\n")
    print("The answer is",float(firstnumber) * float(secondnumber))
if option.lower() == "divide":
    print("\n")
    print("The answer is",float(firstnumber) / float(secondnumber))