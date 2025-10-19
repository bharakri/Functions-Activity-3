def add(P,Q):
    return P+Q
def subtract(P,Q):
    return P-Q
def multiply(P,Q):
    return P*Q
def divide(P,Q):
    return P/Q

print("Please selcte the operation")
print("A = Add")
print("B = Subtract")
print("C = Multiply")
print("D = Divide")

user_input = input("Enter which operation you want to perform by with correlation to its letter: ")
number1 = input("Enter the first number you want to perform your operation with: ")
number2 = input("Enter the second number you want to perform your operation with: ")
if user_input == "A":
    print(add(number1,number2))
elif user_input == "B":
    print(subtract(number1,number2))
elif user_input == "C":
    print(multiply(number1,number2))
elif user_input == "D":
    print(divide(number1,number2))
else:
    print("Make sure to input a verifiable letter!")