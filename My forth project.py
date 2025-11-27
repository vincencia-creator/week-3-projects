num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

operator = input("Choose an operator (+, -, *, /): ")
if operator == '+':
    result = num1 + num2
    print("The result is:",  result)
elif operator == '-':
    result = num1 - num2
    print("The result is:",  result)
elif operator== '*':
    result = num1 * num2
    print("The result is:",  result) 
elif operator == '/':
     result = num1 / num2 
     print("The result is:",  result)  
else:
   print("Invalid operator! Please choose +, -, *, or /.")