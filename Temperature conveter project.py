print("=== Temperature Converter ===")

while True:
    print("\nChoose conversion:")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")

    choice = input("Enter option (1-3): ")

    if choice == "3":
        print("Exiting program. Goodbye!")
        break

    try:
        temperature = float(input("Enter temperature value: "))

        if choice == "1":
            result = (temperature * 9/5) + 32
            print(f"{temperature}°C = {result:.2f}°F")

        elif choice == "2":
            result = (temperature - 32) * 5/9
            print(f"{temperature}°F = {result:.2f}°C")

        else:
            print("Invalid option! Please choose 1, 2, or 3.")

    except ValueError:
        print("Error: Please enter correct")
