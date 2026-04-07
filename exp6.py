# Menu-driven calculator

def calculator():
    print("\n--- Simple Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    while True:
        choice = input("\nEnter your choice (1-5): ")

        if choice == '5':
            print("Exiting calculator. Goodbye!")
            break

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == '1':
                    print("Result:", num1 + num2)

                elif choice == '2':
                    print("Result:", num1 - num2)

                elif choice == '3':
                    print("Result:", num1 * num2)

                elif choice == '4':
                    if num2 == 0:
                        print("Error: Division by zero is not allowed.")
                    else:
                        print("Result:", num1 / num2)

            except ValueError:
                print("Invalid input! Please enter numeric values.")

        else:
            print("Invalid choice! Please select from 1 to 5.")


# Run the calculator
calculator()