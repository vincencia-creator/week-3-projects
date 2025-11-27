try:
    print("Welcome to the Division Program!")
    num1 = float(input("Enter the numerator: "))
    num2 = float(input("Enter the denominator: "))

    result = num1 / num2

except ValueError:
    print("X Error: Please enter valid numeric values.")
except ZeroDivisionError:
    print("X Erro: Division by zero is not allowed.")
else:
    print(f"Result: {num1} / {num2} = {result}") 
finally:
    print("Program execution complete.")       