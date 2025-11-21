def calculator():
    print("----------- Calculator -----------")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exponent")
    print("6. Floor Division")

    # Take operation choice
    try:
        choice = int(input("Enter Your Choice (1-6): "))
    except ValueError:
        print("Invalid input! Please enter a number.")
        return

    # Take numbers
    try:
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))
    except ValueError:
        print("Please enter valid numeric values!")
        return

    print("----------------------------------")

    # Perform selected operation
    if choice == 1:
        print("Addition Result:", a + b)

    elif choice == 2:
        print("Subtraction Result:", a - b)

    elif choice == 3:
        print("Multiplication Result:", a * b)

    elif choice == 4:
        if b == 0:
            print("Division by zero is not allowed.")
        else:
            print("Division Result:", a / b)

    elif choice == 5:
        print("Exponent")
        exp_choice = input("Enter 'a^b' or 'b^a': ").strip()

        if exp_choice == "a^b":
            print("Result:", a ** b)
        elif exp_choice == "b^a":
            print("Result:", b ** a)
        else:
            print("Invalid format! Please enter 'a^b' or 'b^a'.")

    elif choice == 6:
        if b == 0:
            print("Floor division by zero is not allowed.")
        else:
            print("Floor Division Result:", a // b)

    else:
        print("Invalid choice! Please pick a number between 1 and 6.")


def main():
    while True:
        calculator()
        again = input("Do you want to perform another calculation? (yes/no): ").lower()

        if again not in ("yes", "y"):
            print("Thank you for using the calculator!")
            break


if __name__ == "__main__":
    main()
