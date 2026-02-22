while True:
    print("\nSimple Calculator")
    print("1. Addition ")
    print("2. Subtraction ")
    print("3. Multiplication ")
    print("4. Division ")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == '5':
        print("Calculator closed.")
        break
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    if choice == '1':
        result = num1 + num2
        print("Addition of two numbers:", result)
    elif choice == '2':
        result = num1 - num2
        print("Subraction of two numbers:", result)
    elif choice == '3':
        result = num1 * num2
        print("Multiplication of two numbers:", result)
    elif choice == '4':
        if num2 != 0:
            result = num1 / num2
            print("Division of two numbers:", result)
        else:
            print("Error: Division by zero not allowed!")
    else:
        print("Invalid choice! Please try again.")
