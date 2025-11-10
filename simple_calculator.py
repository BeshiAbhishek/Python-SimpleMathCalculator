# Simple Math Calculator
# Performs basic arithmetic operations

Select_Operator = input("Select one operator (+, -, *, /): ")
number_1 = float(input("Enter the first number: "))
number_2 = float(input("Enter the second number: "))

if Select_Operator == "+":
    Output = number_1 + number_2
elif Select_Operator == "-":
    Output = number_1 - number_2
elif Select_Operator == "*":
    Output = number_1 * number_2
elif Select_Operator == "/":
    if number_2 != 0:
        Output = number_1 / number_2
    else:
        Output = "Error! Division by zero is not allowed."
else:
    Output = "Invalid operator!"

print("Result:", Output)