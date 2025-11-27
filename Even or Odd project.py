while True:
    try:
        num = int(input("\nEnter a number (or 0 to exit): "))

        if num == 0:
            print("Program ended. Goodbye!")
            break
        if num % 2 == 0:
            print(f"{num} is an Even number")
        else:
            print(f"{num} is and Odd number.") 

    except ValueError:
        print ("X Please enter a valid integer.")           